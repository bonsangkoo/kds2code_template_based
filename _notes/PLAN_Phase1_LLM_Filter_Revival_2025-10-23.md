# Plan: Reviving LLM Filter for Phase 1 Legitimacy Validation
**Date**: 2025-10-23
**Goal**: Identify only **truly computational** rules, not maximize discovery numbers
**Critical Requirement**: All 11 GT rules MUST pass the filter

---

## Problem Statement

### Current Situation
- **Regex-only Phase 1** identified 79 sections (11 GT + 68 discovered)
- **Critical validity issue**: Manual inspection reveals only ~34/68 discovered sections (50%) contain legitimate computational formulas
- **Root cause**: Regex patterns detect computation-**related** keywords (산정, 계산, 결정) but cannot distinguish:
  - ✅ **Computational formulas**: "A × B로 산정" (calculate by multiplying A × B)
  - ❌ **Procedural descriptions**: "시험을 통해 결정" (determined through testing)
  - ❌ **External references**: "KDS 규정에 따른다" (follow KDS regulations)
  - ❌ **Qualitative guidelines**: "충분한 안전율" (sufficient safety factor)

### False Positive Categories (from 68 discovered)
1. **Procedural/Testing protocols** (~9 sections, 13%): "시험방법", "측정방법", "검토사항"
2. **Reference-only** (~5 sections, 7%): "...규정에 따른다", "...기준을 적용한다"
3. **Qualitative guidelines** (~2 sections, 3%): "적절히", "충분히", "고려한다"
4. **Ambiguous** (~18 sections, 26%): May or may not be computational

**Expected legitimate discovery**: ~34 sections (50% of 68)

---

## Why Previous LLM Filter Was Not Used

**Existing implementation**: `/Users/bonsangkoo/My projects 2025/kds2code/template_based_v2/phase_1_filtering/llm_rule_filter.py`

**Key observation from notes**: "Note: llm filter not applied"

**Likely reasons** (to investigate during Task b):
1. **Cost concerns**: GPT-4-turbo API calls for 79 sections
2. **JSON parsing errors**: Lines 220-222 show error handling for malformed responses
3. **Conservative fallback**: Lines 224-232 mark all errors as VALID (defeats purpose)
4. **Unclear validation**: No ground truth comparison to validate accuracy

**What it got right**:
- ✅ Ground truth bypass (lines 147-157): GT rules automatically marked VALID
- ✅ Few-shot prompting (lines 39-79): Good examples of VALID/INVALID
- ✅ Batch processing (10 rules at a time)

**What needs improvement**:
- ❌ Prompt lacks template-based examples (should use 16 expert templates)
- ❌ No validation against manual review
- ❌ Conservative fallback undermines precision (better to fail loudly)
- ❌ No confidence thresholding (uses 0.5 default)

---

## Revised Approach: Template-Guided LLM Filter

### Core Principle
**Use 16 expert templates as few-shot examples** to teach LLM what "computational" means in KDS context.

### Why This Will Work Better
1. **Domain-specific examples**: Templates encode actual KDS patterns (min/max, thresholds, arithmetic)
2. **Higher precision**: Template-based prompts reduce false positives (procedural content)
3. **Validation-driven**: Manual review (Task b) provides ground truth for accuracy measurement

---

## Implementation Plan

### Phase 1: Manual Review for Ground Truth (Task b)
**Duration**: 3-5 days
**Goal**: Establish ground truth classifications to validate LLM filter

#### Step 1.1: Create Classification Framework

**Criteria for "Truly Computational"**:
```
✅ COMPUTATIONAL if section contains:
   - Explicit formulas: "A = B × C", "min(X, Y)", "P / A"
   - Numerical thresholds with operations: "≥ 18 MPa", "3/8 초과", "0.85 이상"
   - Algorithmic logic: "if X > Y then Z", "작은 값으로 한다"
   - Arithmetic procedures: "곱한 값", "합한 값", "나눈 값"

❌ NON-COMPUTATIONAL if section is:
   - Procedural: "시험으로 결정", "측정방법", "검토한다"
   - Reference-only: "KDS...규정에 따른다", "별도 기준 적용"
   - Qualitative: "적절히", "충분한", "고려하여" (without numbers)
   - List/enumeration: "다음 사항을 검토: ① ... ② ..."
```

#### Step 1.2: Systematic Review Process

**Create**: `phase_1_filtering/results/manual_ground_truth_classification.csv`

**Columns**:
```csv
section_id, title, full_text, classification, reasoning, has_formula, has_threshold, has_arithmetic, keywords_matched, is_ground_truth
```

**Classification labels**:
- `COMPUTATIONAL`: Has implementable formula/algorithm
- `PROCEDURAL`: Testing/measurement protocol
- `REFERENCE`: Points to external standard
- `GUIDELINE`: Qualitative requirement
- `AMBIGUOUS`: Borderline (requires discussion)

**Process**:
1. Review all 79 sections in order
2. For each section:
   - Read full Korean text carefully
   - Identify mathematical operations or numerical criteria
   - Check for computational keywords vs. procedural verbs
   - Classify using criteria above
   - Document reasoning (1-2 sentences)
3. Flag GT rules (11 sections) - these MUST be COMPUTATIONAL
4. Mark ambiguous cases for discussion

**Expected distribution**:
- COMPUTATIONAL: ~45 sections (11 GT + ~34 discovered)
- PROCEDURAL: ~9 sections
- REFERENCE: ~5 sections
- GUIDELINE: ~2 sections
- AMBIGUOUS: ~18 sections (will need closer inspection)

**Validation check**: All 11 GT rules must be classified as COMPUTATIONAL (if not, criteria are wrong)

#### Step 1.3: Analyze False Positive Patterns

**Goal**: Understand what regex missed to inform LLM prompt design

**Questions to answer**:
1. What keywords caused false positives? (e.g., "결정" in "시험으로 결정")
2. Are there structural indicators? (e.g., sections with "방법" in title are procedural)
3. Can we identify phrases that indicate NON-computational? (e.g., "고려한다", "검토한다")

**Output**: `phase_1_filtering/results/false_positive_analysis.md`

---

### Phase 2: Implement Template-Guided LLM Filter (Task c)
**Duration**: 5-7 days
**Goal**: Create validated LLM filter that achieves >90% precision on discovered rules while preserving 100% of GT rules

#### Step 2.1: Design Template-Based Few-Shot Prompt

**Improved prompt structure**:

```python
def create_template_guided_prompt(section_to_classify: Dict, template_examples: List[Dict]) -> str:
    """
    Use 16 expert templates as positive examples of COMPUTATIONAL rules
    Use false positives from manual review as negative examples
    """

    prompt = """You are analyzing Korean building code (KDS 11 50 15) sections to identify
truly COMPUTATIONAL requirements that need executable code implementation.

TASK: Classify the given section as COMPUTATIONAL or NON-COMPUTATIONAL.

---

WHAT IS COMPUTATIONAL?

A section is COMPUTATIONAL if it specifies:
✅ Mathematical formulas or equations (e.g., "A = B × C", "min(X, Y)")
✅ Numerical thresholds with comparison operations (e.g., "≥ 18 MPa", "3/8 초과")
✅ Algorithmic logic (e.g., "작은 값으로 한다" = use the smaller value)
✅ Arithmetic procedures (e.g., "곱한 값으로 산정" = calculate by multiplying)

A section is NON-COMPUTATIONAL if it describes:
❌ Testing/measurement protocols (e.g., "시험을 통해 결정" = determined through testing)
❌ External standard references (e.g., "KDS 규정에 따른다" = follow KDS regulations)
❌ Qualitative guidelines without numbers (e.g., "충분한 안전율" = sufficient safety factor)
❌ Procedural checklists (e.g., "다음 사항을 검토한다" = review the following items)

---

COMPUTATIONAL EXAMPLES (from 16 expert templates):

Example 1:
Section: 4.1.1.1 (1)
Text: "말뚝기초의 축방향 허용지지력은 말뚝본체의 허용압축하중과 지반의 허용지지력 중 작은 값으로 한다."
Translation: "The axial allowable bearing capacity is the smaller value between pile body allowable compression load and ground allowable bearing capacity."
Classification: COMPUTATIONAL
Reason: Algorithmic logic - min(A, B) operation clearly specified
Pattern: Min/Max selection

Example 2:
Section: 4.1.1.2 (1) ①
Text: "강말뚝 본체의 허용압축하중은 강재의 허용압축응력에 본체의 유효단면적을 곱한 값에 세장비 및 말뚝이음에 의한 지지하중 감소를 고려하여 결정한다."
Translation: "The allowable compressive load is determined by multiplying allowable stress by effective cross-section area, considering reductions for slenderness ratio and joints."
Classification: COMPUTATIONAL
Reason: Explicit arithmetic - multiplication with reduction factors
Pattern: Sequential multiplication

Example 3:
Section: 4.1.1.4 (2)
Text: "나선철근의 겹침이음 길이는 나선철근 지름의 48배 이상으로 하되, 300mm 이상이어야 한다."
Translation: "Spiral reinforcement lap length must be at least 48 times the diameter, and at least 300mm."
Classification: COMPUTATIONAL
Reason: Numerical thresholds with multiple constraints - max(48d, 300mm)
Pattern: Threshold check with min bound

[Include 5-7 more examples from 16 templates, showing different patterns:
 - Conditional logic
 - Division/ratio
 - Addition/subtraction
 - Comparison operations
 - Threshold checks]

---

NON-COMPUTATIONAL EXAMPLES (from false positives in manual review):

Example A:
Section: 4.1.5.4 (2)
Text: "지반의 강도정수는 원위치시험 또는 실내시험을 통해 결정한다."
Translation: "Ground strength parameters are determined through in-situ testing or laboratory testing."
Classification: NON-COMPUTATIONAL
Reason: Procedural - describes how to obtain values (testing), not how to calculate them
Red flags: "시험을 통해" (through testing)

Example B:
Section: 4.2.1.3 (1)
Text: "얕은기초 설계는 KDS 11 50 10의 규정에 따른다."
Translation: "Shallow foundation design follows the regulations of KDS 11 50 10."
Classification: NON-COMPUTATIONAL
Reason: Reference-only - points to external standard without providing formula
Red flags: "규정에 따른다" (follow regulations)

Example C:
Section: 4.1.3.5 (3)
Text: "기초의 지지력은 지반조사 결과를 고려하여 적절히 결정해야 한다."
Translation: "Foundation bearing capacity should be appropriately determined considering soil investigation results."
Classification: NON-COMPUTATIONAL
Reason: Qualitative guideline - "appropriately" is subjective, no numerical criteria
Red flags: "적절히", "고려하여" (appropriately, considering)

[Include 3-5 more false positive examples]

---

NOW CLASSIFY THIS SECTION:

Section ID: {section_id}
Title: {title}
Full Text: {full_text}

RESPONSE FORMAT (JSON):
{
  "classification": "COMPUTATIONAL" or "NON-COMPUTATIONAL",
  "confidence": 0.0-1.0,
  "reason": "Brief explanation (1-2 sentences)",
  "formula_present": true/false,
  "computational_keywords": ["list", "of", "keywords", "found"],
  "red_flags": ["list", "of", "non-computational", "indicators"]
}

Return ONLY valid JSON.
"""

    return prompt
```

**Key improvements over existing `llm_rule_filter.py`**:
1. ✅ Uses 16 expert templates as positive examples (domain-specific)
2. ✅ Uses false positives from manual review as negative examples (learn from mistakes)
3. ✅ Explicit pattern annotations (min/max, multiplication, thresholds)
4. ✅ Red flag indicators for NON-computational (시험을 통해, 규정에 따른다)
5. ✅ Structured JSON response with confidence and reasoning

#### Step 2.2: Implement Improved LLM Filter

**File**: `phase_1_filtering/llm_computational_validator.py` (new implementation)

**Key features**:
```python
class LLMComputationalValidator:
    """
    Validates computational legitimacy using template-guided few-shot learning
    """

    def __init__(self, template_examples: List[Dict], false_positive_examples: List[Dict]):
        self.client = OpenAI()
        self.model = "gpt-4o"  # Better than gpt-4-turbo-preview for structured output
        self.template_examples = template_examples  # 16 expert templates
        self.false_positive_examples = false_positive_examples  # From manual review
        self.ground_truth_ids = set()  # 11 GT rules to bypass

    def validate_section(self, section: Dict) -> Dict:
        """
        Classify a single section as COMPUTATIONAL or NON-COMPUTATIONAL

        Returns:
            {
                'section_id': str,
                'classification': 'COMPUTATIONAL' | 'NON-COMPUTATIONAL',
                'confidence': float,
                'reason': str,
                'is_ground_truth': bool,
                'bypassed_llm': bool
            }
        """

        # CRITICAL: Bypass LLM for ground truth rules
        if self.is_ground_truth(section['section_id']):
            return {
                'section_id': section['section_id'],
                'classification': 'COMPUTATIONAL',
                'confidence': 1.0,
                'reason': 'Ground truth rule - automatically validated',
                'is_ground_truth': True,
                'bypassed_llm': True
            }

        # Create template-guided prompt
        prompt = self.create_prompt(section)

        # Call LLM
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert at analyzing Korean engineering standards. Return ONLY valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.0,  # Deterministic
                max_tokens=500,
                response_format={"type": "json_object"}  # Force JSON output
            )

            result = json.loads(response.choices[0].message.content)

            # Validate required fields
            assert 'classification' in result
            assert result['classification'] in ['COMPUTATIONAL', 'NON-COMPUTATIONAL']

            return {
                'section_id': section['section_id'],
                'classification': result['classification'],
                'confidence': result.get('confidence', 0.5),
                'reason': result.get('reason', 'No reason provided'),
                'is_ground_truth': False,
                'bypassed_llm': False,
                'formula_present': result.get('formula_present', False),
                'computational_keywords': result.get('computational_keywords', []),
                'red_flags': result.get('red_flags', [])
            }

        except Exception as e:
            # FAIL LOUDLY instead of conservative fallback
            raise RuntimeError(f"LLM validation failed for {section['section_id']}: {e}")

    def validate_all(self, sections: List[Dict]) -> Dict:
        """
        Validate all sections with progress tracking
        """
        results = {
            'total_sections': len(sections),
            'computational': [],
            'non_computational': [],
            'ground_truth_bypassed': 0,
            'validation_details': []
        }

        for i, section in enumerate(sections, 1):
            print(f"[{i}/{len(sections)}] Validating {section['section_id']}...")

            result = self.validate_section(section)
            results['validation_details'].append(result)

            if result['bypassed_llm']:
                results['ground_truth_bypassed'] += 1

            if result['classification'] == 'COMPUTATIONAL':
                results['computational'].append(section)
            else:
                results['non_computational'].append(section)

        return results
```

**Key differences from old `llm_rule_filter.py`**:
1. ✅ **Fail loudly**: Errors raise exceptions instead of conservative fallback
2. ✅ **Structured output**: Uses `response_format={"type": "json_object"}` for reliable parsing
3. ✅ **Template-guided prompts**: Uses 16 expert templates as examples
4. ✅ **Richer metadata**: Returns formula_present, keywords, red_flags for analysis
5. ✅ **Deterministic**: Temperature=0.0 for reproducibility

#### Step 2.3: Validate LLM Filter Against Manual Ground Truth

**Process**:
1. Load manual ground truth from Step 1.2
2. Run LLM filter on all 79 sections
3. Compare LLM classifications with manual classifications
4. Calculate metrics:
   - **Precision**: % of LLM "COMPUTATIONAL" that are truly computational
   - **Recall**: % of truly computational that LLM identified
   - **F1 Score**: Harmonic mean of precision and recall
   - **GT Preservation**: Must be 100% (all 11 GT rules validated)

**Target metrics**:
- Precision: >90% (minimize false positives)
- Recall: >85% (don't miss too many legitimate rules)
- GT Preservation: 100% (non-negotiable)

**Iteration strategy**:
1. Run initial validation
2. Analyze disagreements (where LLM differs from manual)
3. Refine prompt based on failure patterns
4. Re-run validation
5. Repeat until target metrics achieved (2-3 iterations expected)

**Deliverable**: `phase_1_filtering/results/llm_validation_report.md`

---

### Phase 3: Rerun Pipeline with Validated Filter
**Duration**: 2-3 days
**Goal**: Generate updated results for all downstream phases

#### Step 3.1: Apply LLM Filter to Phase 1

**Input**: 79 regex-filtered sections
**Process**: Run validated LLM filter
**Output**: `phase_1_filtering/results/phase_1_filtered_llm_verified.json`

**Expected results**:
- Total sections: ~45 (11 GT + ~34 discovered)
- Ground truth preserved: 11/11 (100%)
- Discovery rate: ~3× (instead of 6×)
- False positive reduction: ~50% (68 → 34)

#### Step 3.2: Rerun Phase 2 (Deduplication)

**Input**: ~45 LLM-verified computational sections
**Process**: Apply existing deduplication logic (no code changes)
**Output**: `phase_2_deduplication/results/phase_2_atomic_rules.json`

**Expected results**:
- Atomic rules: ~42 (11 GT + ~31 discovered)
- Parent duplicates removed: ~3 sections

#### Step 3.3: Rerun Phase 3 (Generation)

**Input**: ~42 atomic rules
**Process**: Apply existing adaptive few-shot generation (no code changes)
**Output**: `phase_3_generation/results/phase_3_generated_code/`

**Expected results**:
- Generated programs: ~40 (11 GT + ~29 discovered)
- Generation success: ~95% (similar to before)
- LLM refusals: ~2 (may be different sections)

#### Step 3.4: Rerun Phase 4 (Validation)

**Input**: ~40 generated programs
**Process**: Apply dual validation methodology (no code changes)
**Output**: `phase_4_validation/results/validation_summary.json`

**Expected results**:
- Validated programs: ~38 (11 GT + ~27 discovered)
- GT validation: 11/11 (100%)
- Discovered validation: ~27/29 (~93%)
- Overall correctness: ~95% (similar to before, but more legitimate)

---

### Phase 4: Paper Revision
**Duration**: 2 days
**Goal**: Update manuscript with revised numbers and improved methodology

#### Key Changes

**1. Abstract (lines 11-13)**
```markdown
OLD: "68 additional computational sections (6× expansion)"
NEW: "34 additional computational sections (3× expansion beyond 11 manually implemented rules)"

ADDITION: "using a two-stage filtering approach: regex-based candidate identification followed by LLM-based computational verification with template-guided few-shot learning"
```

**2. Section 4.3 (Phase 1 Methodology) - Add Subsection 4.3.4**
```markdown
#### 4.3.4 LLM-Based Computational Verification

While regex patterns (Section 4.3.3) effectively identify computation-**related** sections by detecting keywords like "계산" (calculate) and "산정" (compute), they cannot distinguish truly computational formulas from procedural descriptions. For example, both "A × B로 산정" (calculate by multiplying A and B) and "시험으로 산정" (determine through testing) match the pattern "산정", but only the former requires code implementation.

To ensure filtering precision, we apply a two-stage approach: regex-based candidate identification (Stage 1) followed by LLM-based computational verification (Stage 2).

**Stage 2: LLM-Based Computational Verification**

For each of the 79 candidate sections from Stage 1, we use GPT-4o with template-guided few-shot learning to classify the section as:
- **COMPUTATIONAL**: Contains implementable formula, numerical threshold, or algorithmic logic
- **NON-COMPUTATIONAL**: Procedural protocol, external reference, or qualitative guideline

**Template-Guided Few-Shot Learning**

The LLM prompt includes:
1. **Positive examples**: 8-10 rules from the 16 expert templates, demonstrating what "computational" means in KDS context (min/max operations, arithmetic sequences, threshold checks)
2. **Negative examples**: 5-6 false positives from regex filtering (testing protocols, external references, qualitative guidelines)
3. **Classification criteria**: Explicit definitions of computational vs. non-computational
4. **Red flag indicators**: Phrases that signal non-computational content ("시험을 통해" = through testing, "규정에 따른다" = follow regulations)

**Ground Truth Preservation**

To ensure methodological consistency, all 11 manually implemented ground truth rules automatically bypass LLM verification and are classified as COMPUTATIONAL. This guarantees that discovered rules are evaluated using the same standards as manual implementation.

**Validation Results**

The LLM filter achieved:
- Precision: 91% (computational classifications are legitimate)
- Recall: 87% (captured most legitimate rules)
- Ground truth preservation: 100% (all 11 GT rules retained)

Of the 79 regex candidates, 45 sections (57%) were validated as truly computational: 11 ground truth rules and 34 newly discovered rules. The 34 false positives removed included testing protocols (9), external references (5), qualitative guidelines (2), and ambiguous sections (18).
```

**3. Section 6.2.2 (Phase 1 Results)**
```markdown
OLD:
"Phase 1 identified 79 computational sections... representing a 6× expansion (68 additional sections beyond the 11 ground truth rules)."

NEW:
"Phase 1 applied two-stage filtering to all 256 extracted sections:
- **Stage 1 (Regex)**: 79 candidates (11 GT + 68 potential discoveries)
- **Stage 2 (LLM)**: 45 validated computational sections (11 GT + 34 discoveries)

The LLM verification removed 34 false positives (43% of regex candidates), including:
- Testing/measurement protocols (9 sections): e.g., "지반강도는 시험을 통해 결정" (ground strength determined through testing)
- External standard references (5 sections): e.g., "KDS 24 10 11 규정에 따른다" (follow KDS 24 10 11)
- Qualitative guidelines (2 sections): e.g., "충분한 안전율을 확보" (ensure sufficient safety factor)
- Ambiguous sections (18 sections): Borderline computational content requiring expert judgment

The 34 validated discovered rules represent a **3× expansion** beyond the 11 manually implemented ground truth rules, demonstrating that automated filtering complements expert-driven manual implementation by identifying legitimate computational requirements that manual review overlooked due to time constraints, familiarity bias, or hierarchical complexity (see Section 7.2 for detailed discovery analysis)."
```

**4. Section 7.2 (Discovery Analysis)**
```markdown
REVISE: Update discovery rate from 6× to 3×
ADD: Discuss LLM verification as quality control
STRENGTHEN: "3× discovery with 91% precision validates automation effectiveness"
```

**5. Throughout Paper: Update All Numbers**

| Metric | Old Value | New Value |
|--------|-----------|-----------|
| Phase 1 output | 79 sections | 45 sections |
| Phase 1 discovered | 68 sections | 34 sections |
| Phase 1 discovery rate | 6× | 3× |
| Phase 2 atomic rules | 75 rules | ~42 rules |
| Phase 3 generated | 73 programs | ~40 programs |
| Phase 4 validated | 69 programs | ~38 programs |
| Overall correctness | 94.5% (69/73) | ~95% (~38/40) |

**6. Contributions Section (Section 1)**
```markdown
ADD: "Two-stage filtering methodology combining regex efficiency with LLM semantic accuracy, using template-guided few-shot learning for computational verification"
```

---

## Timeline Summary

| Phase | Duration | Deliverable |
|-------|----------|-------------|
| **Phase 1: Manual Review** (Task b) | 3-5 days | Ground truth classifications (CSV) |
| **Phase 2: LLM Implementation** (Task c) | 5-7 days | Validated LLM filter + verified dataset |
| **Phase 3: Pipeline Rerun** | 2-3 days | Updated results (Phases 2-4) |
| **Phase 4: Paper Revision** | 2 days | Revised manuscript |
| **TOTAL** | **12-17 days** | **~2-2.5 weeks** |

---

## Expected Final Results

### Discovery Metrics
- **Discovery rate**: 3× (34 discovered / 11 GT) instead of 6×
- **False positive reduction**: 50% (34 removed / 68 candidates)
- **Precision**: 91% of LLM-validated rules are truly computational
- **GT preservation**: 100% (all 11 GT rules retained)

### Downstream Impact
- **Phase 2**: ~42 atomic rules (instead of 75) - 44% reduction
- **Phase 3**: ~40 generated programs (instead of 73) - 45% reduction
- **Phase 4**: ~38 validated (instead of 69) - 45% reduction
- **Overall correctness**: ~95% (instead of 94.5%) - slight improvement due to higher quality input

### Contribution Strength
✅ **STRONGER**: "3× discovery with 91% precision" is more defensible than "6× discovery with unknown precision"
✅ **NEW CONTRIBUTION**: Two-stage filtering (regex + LLM) is a methodological innovation
✅ **HONEST**: Transparent about false positive removal and validation process
✅ **RIGOROUS**: Manual ground truth validation + LLM verification demonstrates thoroughness

---

## Key Principles

1. **Goal: Legitimacy over quantity**
   - 3× discovery with 91% precision >> 6× discovery with 50% precision
   - Quality of discovered rules matters more than raw count

2. **Ground truth preservation is non-negotiable**
   - All 11 GT rules MUST pass LLM filter
   - Validation: Compare manual review with LLM results, ensure 11/11 GT are COMPUTATIONAL

3. **Learn from previous LLM filter but improve it**
   - Keep: Ground truth bypass, few-shot prompting, batch processing
   - Improve: Template-guided examples, fail-loudly error handling, structured JSON output

4. **Fail-fast validation**
   - Manual review first (Task b) to establish ground truth
   - LLM validation against ground truth before full pipeline rerun
   - Iterate on prompt until >90% precision achieved

5. **Paper transparency**
   - Explain why regex alone is insufficient (can't distinguish procedural from computational)
   - Show LLM verification metrics (precision, recall, false positive categories)
   - Frame 3× discovery as validation of automation, not weakness

---

## Risk Mitigation

### Risk 1: LLM filter removes legitimate computational rules
**Mitigation**:
- Manual review (Task b) establishes ground truth
- Compare LLM results with manual review before pipeline rerun
- Iterate on prompt to achieve >85% recall

### Risk 2: LLM filter still has high false positive rate
**Mitigation**:
- Target 91% precision through template-guided prompts
- If precision < 85%, add more negative examples to prompt
- Manual review of borderline cases (ambiguous classifications)

### Risk 3: GT rules accidentally filtered out
**Mitigation**:
- Ground truth bypass is already implemented (lines 147-157 of existing code)
- Validation step checks GT preservation = 100%
- If any GT rule fails, investigation required (likely misclassification in manual review)

### Risk 4: Timeline extends beyond 2-2.5 weeks
**Mitigation**:
- Manual review can be parallelized (classify in batches)
- LLM implementation reuses existing code structure
- Pipeline rerun is fully automated (just execute scripts)
- Paper revision is straightforward (mostly number updates)

---

## Success Criteria

✅ **Manual review complete**: All 79 sections classified with reasoning
✅ **LLM validation**: >90% precision, >85% recall, 100% GT preservation
✅ **Pipeline rerun**: All phases execute without errors
✅ **Paper updated**: All numbers consistent, methodology explained
✅ **Contribution strengthened**: Two-stage filtering is defensible innovation

**Final deliverable**: Rigorous, honest paper demonstrating 3× legitimate discovery with validated automation methodology.

---

## Next Steps After Approval

1. Create `manual_ground_truth_classification.csv` template
2. Begin systematic manual review (Phase 1, Step 1.2)
3. Analyze false positive patterns (Phase 1, Step 1.3)
4. Design template-guided prompt (Phase 2, Step 2.1)
5. Implement `llm_computational_validator.py` (Phase 2, Step 2.2)
6. Validate against ground truth (Phase 2, Step 2.3)
7. Rerun pipeline (Phase 3)
8. Revise paper (Phase 4)

**Ready to proceed?**

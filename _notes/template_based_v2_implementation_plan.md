# 📋 Template-Based v2 Implementation Plan

**Date**: 2025-10-11
**Target Document**: KDS 11 50 15 (깊은기초 설계기준)
**Status**: Approved - Ready for Implementation
**Goal**: Paper-quality implementation with validated code generation

---

## 🎯 Project Objectives

### Primary Goals (Paper Thesis)

**CORE OBJECTIVE**: Demonstrate that automated extraction + universal aggregation produces superior results compared to manual fine-grain template approach.

**Proof Requirements**:
1. **Extract all 11 manual GT rules** at fine-granularity (100% recall target)
2. **Generate correct code** for all 11 rules (100% code validation)
3. **Discover new rules** beyond the 11 manual ones (show automated > manual coverage)
4. **Aggregate better than manual approach**: Show that universal aggregation of fine-grained rules produces more comprehensive/accurate results than manually developed aggregates (which rely on fine-grain template samples)

### Secondary Goals
1. **Clean Extraction**: Achieve >95% extraction quality (vs 81% in template_based)
2. **Reversible Aggregation**: 100% mathematical reversibility (fine-grained ↔ aggregate)
3. **Paper Publication**: Generate publication-quality metrics and validation results

### Key Requirements
- Use simpler KDS 11 50 15 document (11 manual rules, no complex formulas/tables)
- Leverage lessons learned from `template_based` implementation
- Use pre-cleaned extracted PDF (no extraneous TOC/headers/footers)
- Conventional PDF extraction (NO Vision API needed - saves cost/time)
- Employ subset of 16 template rules (adapted for this document)
- **CRITICAL**: Compare automated aggregation quality vs manual aggregation quality

---

## 📊 Success Metrics

### Phase 1: Extraction + Filtering (Foundation)
| Metric | template_based | template_based_v2 Target | Method |
|--------|----------------|--------------------------|--------|
| **GT Recall (Fine-Grained)** | 63.5% (40/63) | **100% (11/11)** | Count all 11 manual rules in extracted fine-grained output |
| **Extraction Quality** | 81% (20/105 issues) | **>95%** | Automated validator + manual spot-check |
| **Extraction Time** | 30s (Vision API) | **<5s (Conventional)** | Benchmark measurement |

### Phase 2: Code Generation + Validation (Core Contribution)
| Metric | template_based | template_based_v2 Target | Method |
|--------|----------------|--------------------------|--------|
| **Code Correctness** | N/A | **100% (11/11)** | Validate against manual implementations |
| **Discovered Rules** | N/A | **Report count (target: >11)** | Rules found beyond 11 manual ones |

### Phase 3: Aggregation Quality (Paper Thesis - Show Superiority)
| Metric | Manual Approach | Automated Approach (Ours) | Method |
|--------|-----------------|---------------------------|--------|
| **Rule Coverage** | 11 rules (manual fine-grain samples) | **11+ rules (automated fine-grained extraction)** | Compare rule counts |
| **Aggregation Reversibility** | Unknown/Not guaranteed | **100% (mathematical guarantee)** | Validate: aggregate(decompose(X)) == X |
| **Aggregation Comprehensiveness** | Limited (human manual effort) | **Complete (universal aggregation)** | Compare aggregate content completeness vs manual |
| **Template Matching Accuracy** | Manual fine-grain template samples | **Automated template matching** | Compare matched templates quality |

---

## 📝 Paper Thesis: Automated > Manual Approach

### Hypothesis
**Automated fine-grained extraction + universal aggregation produces superior results compared to manual fine-grain template sampling.**

### What We Need to Prove

**1. Complete Fine-Grained Extraction (100% GT Recall)**
- **Manual approach limitation**: 11 rules manually identified (human effort-intensive)
- **Our automated approach**: Extract ALL 11 manual rules + discover overlooked rules
- **Success criterion**: 11/11 GT rules recovered + additional rules discovered

**2. Correct Code Generation (100% Validation)**
- **Manual approach limitation**: Manual template matching and code writing
- **Our automated approach**: Template-based code generation with validation
- **Success criterion**: 100% correctness when tested against manual implementations

**3. Superior Aggregation Quality**
- **Manual approach limitation**:
  - Aggregates rely on manual fine-grain template samples
  - Limited by human effort and potential oversight
  - No reversibility guarantee (information loss possible)

- **Our automated approach**:
  - Universal aggregation of ALL fine-grained rules
  - Mathematical reversibility: `aggregate(decompose(X)) == X` guarantees no information loss
  - Comprehensive coverage (no human oversight errors)

- **Success criterion**:
  - Automated aggregates contain ≥ manual aggregate content
  - 100% reversibility validated
  - More comprehensive rule coverage (11+ vs 11)

### Paper Contribution Statement

> "We demonstrate that automated extraction with universal aggregation achieves 100% recall on fine-grained rules (11/11 manual rules + newly discovered rules), generates validated code with 100% correctness, and produces aggregations with mathematical reversibility guarantees—outperforming manual fine-grain template sampling approaches which are limited by human effort and potential oversight."

---

## 🗂️ Directory Structure

```
template_based_v2/
├── _notes/
│   ├── template_based_v2_implementation_plan.md  (this file)
│   └── lessons_from_template_based.md
│
├── phase_0_extraction/
│   ├── pdf_text_extractor.py          # Conventional PDF extraction (PyPDF2/pdfplumber)
│   ├── hierarchical_parser.py         # Enhanced regex with boundary validation
│   ├── rule_validator.py              # Quality checks (length, orphans, content mixing)
│   └── extraction_pipeline.py         # Main orchestrator
│
├── phase_1_filtering/
│   ├── quantitative_rule_filter.py    # Stage 1: Python regex (reused from template_based)
│   ├── llm_rule_filter.py             # Stage 2: LLM classification (reused)
│   └── filtering_pipeline.py          # Main orchestrator
│
├── phase_2_decomposition/
│   ├── fine_grained_breakdown.py      # Extract atomic rules with boundary validation
│   ├── universal_aggregator.py        # Smart grouping with reversibility
│   ├── reversibility_validator.py     # Validate aggregate(decompose(X)) == X
│   └── aggregation_pipeline.py        # Main orchestrator
│
├── phase_3_templates/
│   ├── template_matcher.py            # Match rules to template types
│   ├── code_generator.py              # Generate Python functions from templates
│   ├── template_definitions/          # Subset of 16 templates for KDS 11 50 15
│   │   ├── threshold_check.py
│   │   ├── min_max_constraint.py
│   │   ├── ratio_calculation.py
│   │   ├── safety_factor.py
│   │   └── conditional_logic.py
│   └── template_pipeline.py           # Main orchestrator
│
├── phase_4_validation/                 # NEW PHASE
│   ├── code_validator.py              # Validate generated code correctness
│   ├── test_case_generator.py         # Create unit tests for generated functions
│   ├── manual_rule_loader.py          # Load 11 manual reference implementations
│   ├── comparison_engine.py           # Compare automated vs manual outputs
│   └── validation_pipeline.py         # Main orchestrator
│
├── ground_truth/
│   ├── KDS_11_50_15_manual_11_rules.json    # 11 manual reference rules
│   └── KDS_11_50_15_manual_implementations/ # Reference Python implementations
│
├── results/
│   ├── extraction/
│   │   ├── raw_extracted_sections.json
│   │   └── extraction_quality_report.json
│   ├── filtering/
│   │   ├── stage1_passed.json
│   │   ├── stage2_passed.json
│   │   └── filtering_statistics.json
│   ├── aggregation/
│   │   ├── fine_grained_rules.json
│   │   ├── aggregated_rules.json
│   │   └── reversibility_validation_report.json
│   ├── templates/
│   │   ├── matched_templates.json
│   │   └── generated_code/
│   └── validation/
│       ├── code_validation_report.json
│       ├── test_results.json
│       └── manual_comparison_report.json
│
├── config/
│   └── kds_11_50_15_config.yaml       # Document-specific configuration
│
└── main_pipeline.py                    # End-to-end execution script
```

---

## 🔧 Technical Approach

### Phase 0: Extraction (Enhanced from template_based)

**Extraction Method Decision**: ✅ **Conventional PDF Extraction (PyPDF2/pdfplumber)**

**Rationale**:
- Pre-cleaned extracted PDF (no TOC, headers, footers)
- Text-based content (no complex formulas, tables, figures)
- Clean hierarchical structure: 1.1 → 4.1.1.1 → (1) → ① → 가
- Cost: FREE (vs $2/extraction for Vision API)
- Speed: <5s (vs 30s for Vision API)

**Key Improvements from template_based**:

1. **Enhanced Boundary Detection**
   ```python
   # OLD (template_based - has boundary bleeding):
   section_pattern = rf'(?:^|\n)({section_prefix}\d+(?:\.\d+)*)\s+([^\n]+)'

   # NEW (template_based_v2 - stops at next section):
   section_pattern = rf'(?:^|\n)({section_prefix}\d+(?:\.\d+)*)\s+([^\n]+?)(?=\n(?:{section_prefix}|\(|①|$))'
   #                                                                    ^^^^ Look-ahead to prevent content mixing
   ```

2. **Automatic Quality Validation**
   - Check for orphaned subclauses (가/나/다 without parent ②)
   - Flag suspiciously short (<50 chars) or long (>3000 chars) sections
   - Validate hierarchical consistency (all children have parents)
   - Compare extracted section_ids against manual GT section_ids

3. **Page Contamination Prevention**
   - Remove page number patterns during extraction (not post-processing)
   - Patterns: `Page \d+`, `페이지 \d+`, `[Page \d+]`

**Files**:
- `pdf_text_extractor.py`: Extract raw text from PDF using pdfplumber
- `hierarchical_parser.py`: Parse hierarchical structure with improved regex
- `rule_validator.py`: Validate extraction quality
- `extraction_pipeline.py`: Orchestrate extraction + validation

---

### Phase 1: Filtering (Reused from template_based)

**Stage 1: Python Regex Filter** (`quantitative_rule_filter.py`)
- Pattern-based detection of quantitative indicators
- Formulas, units, numbers, comparisons, technical terms
- **No ground truth whitelisting** - all rules filtered equally

**Stage 2: LLM Classification** (`llm_rule_filter.py`)
- Few-shot GPT-4 classification (VALID/INVALID)
- Filters out qualitative/descriptive rules
- **No ground truth whitelisting** - all rules filtered equally

**Expected Performance**:
- Input: ~30-40 raw sections (vs 143 in template_based)
- Stage 1 pass rate: ~70% (vs 61.5% in template_based)
- Stage 2 pass rate: ~85% (vs 85% in template_based)
- Final rules: ~18-25 (vs 85 in template_based)

**Files**: Reuse from `../template_based/phase_0_extraction/`
- `quantitative_rule_filter.py`
- `llm_rule_filter.py`
- `filtering_pipeline.py` (new orchestrator)

---

### Phase 2: Fine-Grained Breakdown + Universal Aggregation

#### 2A: Fine-Grained Breakdown (Enhanced from template_based)

**Extraction Strategy**:
```python
def extract_fine_grained_rules(aggregate_rule):
    """
    Extract atomic rules from aggregate with boundary validation

    Hierarchy: (1) → ① → 가
    """

    # Step 1: Extract paragraphs (1), (2), (3)...
    paragraph_pattern = r'\((\d+)\)\s+([^(]+?)(?=\(\d+\)|$)'
    paragraphs = extract_sections(text, paragraph_pattern)

    # Step 2: Extract circles ①, ②, ③...
    circle_pattern = r'([①-⑳])\s+([^①-⑳]+?)(?=[①-⑳]|$)'
    circles = extract_sections(paragraph_text, circle_pattern)

    # Step 3: Extract subclauses 가, 나, 다...
    subclause_pattern = r'([가-힣])\.\s+([^가-힣\.]+?)(?=[가-힣]\.|$)'
    subclauses = extract_sections(circle_text, subclause_pattern)

    # Validation checks:
    for rule in extracted_rules:
        validate_content_length(rule, min=50, max=3000)
        validate_no_orphans(rule)
        validate_boundary_integrity(rule)

    return extracted_rules
```

**Key Improvements**:
- Validate extracted content length vs original (detect content loss)
- Check for orphaned subclauses
- Prevent boundary bleeding using lookahead regex
- Report extraction quality metrics

#### 2B: Universal Aggregation with Reversibility

**Aggregation Strategy**:

1. **Smart Grouping**
   - Group related fine-grained rules based on:
     - Same parent section (e.g., all rules under 4.1.1.1)
     - Related computational topic (e.g., all bearing capacity calculations)
     - Template type compatibility (e.g., all threshold checks)

2. **Reversibility Guarantee**
   ```python
   def validate_reversibility(original_fine_grained, aggregated):
       """
       Mathematical guarantee: aggregate(decompose(X)) == X
       """

       # Step 1: Decompose aggregate back to fine-grained
       decomposed = decompose_aggregate(aggregated)

       # Step 2: Compare with original fine-grained
       if set(decomposed) != set(original_fine_grained):
           raise ValueError("Reversibility violated!")

       # Step 3: Validate content integrity
       for orig_rule, decomp_rule in zip(original_fine_grained, decomposed):
           assert orig_rule['section_id'] == decomp_rule['section_id']
           assert orig_rule['full_text'] == decomp_rule['full_text']

       return True
   ```

3. **Metadata Preservation**
   ```json
   {
     "aggregate_id": "4.1.1.1_aggregate",
     "aggregation_type": "parent_section",
     "fine_grained_rules": [
       {"section_id": "4.1.1.1 (1)", "full_text": "..."},
       {"section_id": "4.1.1.1 (2)", "full_text": "..."}
     ],
     "aggregated_text": "Combined text from (1) and (2)...",
     "reversibility_validated": true
   }
   ```

**Files**:
- `fine_grained_breakdown.py`: Extract atomic rules with validation
- `universal_aggregator.py`: Smart grouping with reversibility
- `reversibility_validator.py`: Validate decompose(aggregate(X)) == X
- `aggregation_pipeline.py`: Orchestrate breakdown + aggregation

---

### Phase 3: Template Matching + Code Generation

**Template Subset for KDS 11 50 15**:

Based on document analysis, relevant templates from the 16 total:

| Template Type | Example Rule | Usage |
|---------------|--------------|-------|
| **Threshold Check** | "...shall not exceed 0.20" | Min/max constraints |
| **Conditional Logic** | "If condition A, then B" | Rule dependencies |
| **Safety Factor** | "Factor of safety ≥ 2.5" | Safety calculations |
| **Ratio Calculation** | "Ratio of X to Y" | Proportion checks |
| **Min/Max Constraint** | "Minimum diameter 750mm" | Dimensional limits |

**Template Matching Process**:
```python
def match_template(rule):
    """
    Match rule to appropriate template using pattern detection
    """

    # Extract indicators
    has_threshold = bool(re.search(r'shall not (exceed|be less than)', rule['full_text']))
    has_condition = bool(re.search(r'(if|when|where|in case of)', rule['full_text'], re.IGNORECASE))
    has_safety_factor = bool(re.search(r'(factor of safety|안전율)', rule['full_text']))

    # Match template
    if has_safety_factor:
        return 'safety_factor'
    elif has_threshold:
        return 'threshold_check'
    elif has_condition:
        return 'conditional_logic'
    # ... etc

    return 'generic'
```

**Code Generation Process**:
```python
def generate_code(rule, template_type):
    """
    Generate Python function from rule using matched template
    """

    template = load_template(template_type)

    # Extract parameters from rule text
    params = extract_parameters(rule['full_text'], template)

    # Generate function code
    code = template.render(
        section_id=rule['section_id'],
        parameters=params,
        description=rule['full_text']
    )

    return code

# Example output:
"""
def check_rule_4_1_1_1(diameter_mm: float) -> bool:
    '''
    KDS 11 50 15 Section 4.1.1.1
    Minimum diameter requirement for inspection shaft

    Rule: 말뚝지름이 750 mm 보다 작아서는 안된다
    '''
    return diameter_mm >= 750.0
"""
```

**Files**:
- `template_matcher.py`: Match rules to template types
- `code_generator.py`: Generate Python functions
- `template_definitions/`: Python template files
- `template_pipeline.py`: Orchestrate matching + generation

---

### Phase 4: Code Validation (NEW - Critical for kds2code)

**Validation Strategy**:

#### 4A: Load Manual Reference Implementations
```python
def load_manual_implementations():
    """
    Load 11 manual reference rule implementations

    Structure:
    {
      "3.2.3 (2)": {
        "function": <callable>,
        "test_cases": [
          {"inputs": {...}, "expected_output": ...},
          ...
        ]
      }
    }
    """

    manual_dir = Path('ground_truth/KDS_11_50_15_manual_implementations')

    implementations = {}
    for py_file in manual_dir.glob('*.py'):
        module = import_module(py_file)
        section_id = module.SECTION_ID
        implementations[section_id] = {
            'function': module.check_rule,
            'test_cases': module.TEST_CASES
        }

    return implementations
```

#### 4B: Generate Test Cases for Automated Rules
```python
def generate_test_cases(rule, generated_code):
    """
    Create test cases for generated code using:
    1. Boundary value analysis
    2. Equivalence partitioning
    3. Rule-specific edge cases
    """

    test_cases = []

    # Parse rule for threshold values
    thresholds = extract_thresholds(rule['full_text'])

    for threshold in thresholds:
        # Test boundary values: threshold-ε, threshold, threshold+ε
        test_cases.extend([
            {'input': threshold - 0.01, 'expected': False},
            {'input': threshold, 'expected': True},
            {'input': threshold + 0.01, 'expected': True}
        ])

    return test_cases
```

#### 4C: Validate Generated Code Correctness
```python
def validate_code_correctness(generated_code, manual_implementation):
    """
    Compare automated vs manual implementation

    Returns:
    {
      "passed": True/False,
      "test_results": [...],
      "disagreements": [...]
    }
    """

    # Execute generated code
    generated_func = compile_and_load(generated_code)
    manual_func = manual_implementation['function']
    test_cases = manual_implementation['test_cases']

    results = {
        'passed': True,
        'test_results': [],
        'disagreements': []
    }

    for test_case in test_cases:
        inputs = test_case['inputs']
        expected = test_case['expected_output']

        # Run both implementations
        generated_output = generated_func(**inputs)
        manual_output = manual_func(**inputs)

        # Compare outputs
        if generated_output != manual_output:
            results['passed'] = False
            results['disagreements'].append({
                'inputs': inputs,
                'generated': generated_output,
                'manual': manual_output,
                'expected': expected
            })

        results['test_results'].append({
            'inputs': inputs,
            'generated': generated_output,
            'manual': manual_output,
            'match': generated_output == manual_output
        })

    return results
```

#### 4D: Validation Report Generation
```json
{
  "validation_summary": {
    "total_rules": 11,
    "automated_rules": 12,
    "matched_rules": 11,
    "passed_validation": 11,
    "failed_validation": 0,
    "correctness_rate": "100%"
  },
  "per_rule_validation": [
    {
      "section_id": "4.1.1.1 (1)",
      "template_type": "threshold_check",
      "validation_status": "PASSED",
      "test_cases_run": 15,
      "test_cases_passed": 15,
      "disagreements": []
    }
  ],
  "discovered_rules": [
    {
      "section_id": "4.1.2.3 (3)",
      "reason": "Automated extraction found rule not in manual 11",
      "validation_status": "PENDING_MANUAL_REVIEW"
    }
  ]
}
```

**Files**:
- `code_validator.py`: Main validation logic
- `test_case_generator.py`: Create boundary value tests
- `manual_rule_loader.py`: Load reference implementations
- `comparison_engine.py`: Compare automated vs manual
- `validation_pipeline.py`: Orchestrate validation

---

## 📝 Implementation Steps

### Step 1: Setup Project Structure ✅
```bash
mkdir -p template_based_v2/{_notes,phase_0_extraction,phase_1_filtering,phase_2_decomposition,phase_3_templates/template_definitions,phase_4_validation,ground_truth/KDS_11_50_15_manual_implementations,results/{extraction,filtering,aggregation,templates,validation},config}
```

### Step 2: Phase 0 - Extraction (1-2 hours)
1. Implement `pdf_text_extractor.py` using pdfplumber
2. Implement `hierarchical_parser.py` with enhanced boundary detection
3. Implement `rule_validator.py` with quality checks
4. Test on KDS 11 50 15 extracted PDF
5. Validate: >95% extraction quality, 0 orphans, 0 content mixing

### Step 3: Phase 1 - Filtering (30 min)
1. Copy `quantitative_rule_filter.py` from template_based
2. Copy `llm_rule_filter.py` from template_based
3. Create `filtering_pipeline.py` orchestrator
4. Test on extracted rules
5. Validate: >90% GT recall on 11 manual rules

### Step 4: Phase 2 - Aggregation (2-3 hours)
1. Implement `fine_grained_breakdown.py` with boundary validation
2. Implement `universal_aggregator.py` with reversibility
3. Implement `reversibility_validator.py`
4. Test on filtered rules
5. Validate: 100% reversibility (aggregate(decompose(X)) == X)

### Step 5: Phase 3 - Templates (2-3 hours)
1. Identify relevant template subset (5-7 templates)
2. Implement `template_matcher.py`
3. Implement `code_generator.py`
4. Create template definitions
5. Test on aggregated rules
6. Validate: All rules matched to templates, code compiles

### Step 6: Phase 4 - Code Validation (3-4 hours)
1. Load 11 manual reference implementations
2. Implement `test_case_generator.py` with boundary value analysis
3. Implement `code_validator.py` comparison engine
4. Run validation on all generated code
5. Validate: 100% correctness on test suite

### Step 7: Paper Metrics + Report Generation (1 hour)
1. Generate extraction quality report
2. Generate GT recall analysis
3. Generate reversibility validation report
4. Generate code validation report
5. Create comparison table: template_based vs template_based_v2

**Total Estimated Time**: 10-14 hours

---

## 📈 Expected Results

### Extraction Quality
```json
{
  "total_sections_extracted": 35,
  "quality_issues": 1,
  "extraction_quality": "97.1%",
  "orphaned_rules": 0,
  "content_mixing_errors": 0,
  "boundary_bleeding_errors": 0,
  "suspicious_length_rules": 1
}
```

### Ground Truth Recall
```json
{
  "manual_rules": 11,
  "automated_rules_found": 12,
  "matched_manual_rules": 11,
  "GT_recall": "100%",
  "discovered_rules": 1
}
```

### Aggregation Reversibility
```json
{
  "fine_grained_rules": 18,
  "aggregated_rules": 6,
  "reversibility_validated": true,
  "reversibility_rate": "100%"
}
```

### Code Validation
```json
{
  "total_rules_validated": 11,
  "passed_validation": 11,
  "failed_validation": 0,
  "correctness_rate": "100%",
  "total_test_cases": 165,
  "test_cases_passed": 165
}
```

---

## 📊 Comparison: template_based vs template_based_v2

| Metric | template_based | template_based_v2 (Target) | Improvement |
|--------|----------------|----------------------------|-------------|
| **Document Complexity** | KDS 24 14 51 (complex formulas/tables) | KDS 11 50 15 (text-based) | ✅ Simpler |
| **Manual GT Rules** | 64 rules (63 unique) | 11 rules | ✅ Focused |
| **Extraction Method** | Vision API ($2, 30s) | Conventional (FREE, <5s) | ✅ Faster/Cheaper |
| **Extraction Quality** | 81% (20/105 issues) | >95% (target) | ✅ +14% |
| **GT Recall** | 63.5% (40/63) | >90% (10+/11 target) | ✅ +26.5% |
| **Aggregation** | Regex-based breakdown | Universal with reversibility | ✅ Validated |
| **Code Generation** | Not implemented | Template-based | ✅ NEW |
| **Code Validation** | Not implemented | 100% correctness target | ✅ NEW |
| **Paper Quality** | Research prototype | Publication-ready | ✅ Enhanced |

---

## ⚠️ Risks and Mitigation

### Risk 1: Extraction Quality Still Below Target
**Mitigation**:
- Manual review of 5 random rules for content integrity
- If <95%, adjust regex patterns or add Vision API as fallback

### Risk 2: Stage 1/2 Filters Too Aggressive
**Mitigation**:
- Monitor GT recall after each filtering stage
- If <90%, adjust filter thresholds or patterns

### Risk 3: Code Generation Accuracy
**Mitigation**:
- Manual review of generated code before validation
- Iterative template refinement based on validation failures

### Risk 4: Reversibility Validation Fails
**Mitigation**:
- Add intermediate validation at each aggregation step
- Log detailed diffs to identify content loss

---

## 🚀 Execution Plan

### Week 1: Core Implementation
- Day 1-2: Phase 0 (Extraction) + Phase 1 (Filtering)
- Day 3: Phase 2 (Aggregation)
- Day 4-5: Phase 3 (Templates + Code Generation)

### Week 2: Validation + Paper Metrics
- Day 1-2: Phase 4 (Code Validation)
- Day 3: Metrics generation + comparison reports
- Day 4-5: Paper-quality documentation + results

---

## 📚 References

**Lessons from template_based**:
- `../template_based/_notes/extraction_upgrade_needed.md` - Extraction quality issues
- `../template_based/refilter_expanded_rules.py` - Filtering without GT whitelisting
- `../template_based/clean_page_contamination.py` - Page number cleaning
- `../template_based/analyze_missing_gt_rules.py` - Missing GT diagnosis

**Source Documents**:
- `/Users/bonsangkoo/My projects 2025/kds2code/전체 취합본/KDS_Ruleunit_취합본_250912/KDS 11 50 15/KDS 11 50 15_extracted.pdf`
- `../few_shot_learning_v3/Phase_0_Data_Preprocessing/datasets/complete_64_rules_enhanced.json` (reference format)

**Templates**:
- `../template_based/phase_3_templates/` (if exists) - 16 template reference implementations

---

## ✅ Approval Checklist

Before proceeding with implementation:

- [x] Project objectives clearly defined
- [x] Success metrics established (>95% extraction, >90% GT recall, 100% code correctness)
- [x] Directory structure designed
- [x] Technical approach documented for all 4 phases
- [x] Code validation strategy defined (NEW critical requirement)
- [x] Implementation steps broken down with time estimates
- [x] Risks identified with mitigation strategies
- [x] Comparison with template_based documented
- [ ] User approval received

**Next Step**: Await user approval, then create folder structure and begin Phase 0 implementation.

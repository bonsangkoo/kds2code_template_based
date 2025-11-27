# Manual Review Setup Complete
**Date**: 2025-10-23
**Status**: ✅ Ready for Manual Classification

---

## Files Created

### 1. Classification Spreadsheet (PRIMARY DELIVERABLE)
**Location**: `manual_ground_truth_classification.csv`

**Purpose**: Main working document for manual review

**Structure**:
- 79 rows (one per filtered section)
- 11 columns:
  - `section_id`: KDS section identifier
  - `title`: Korean title
  - `full_text`: Complete Korean text content
  - `is_ground_truth`: YES/NO (11 GT rules marked)
  - `classification`: [To be filled] COMPUTATIONAL/PROCEDURAL/REFERENCE/GUIDELINE/AMBIGUOUS
  - `reasoning`: [To be filled] 1-2 sentence explanation
  - `has_formula`: [To be filled] YES/NO
  - `has_threshold`: [To be filled] YES/NO
  - `has_arithmetic`: [To be filled] YES/NO
  - `computational_keywords`: [To be filled] List
  - `non_computational_indicators`: [To be filled] List

**Usage**: Open in Excel/Numbers/LibreOffice and fill in columns 5-11 for each section

---

### 2. Classification Guidelines
**Location**: `MANUAL_REVIEW_GUIDELINES.md`

**Purpose**: Detailed instructions and examples for classification

**Contents**:
- Classification categories (COMPUTATIONAL vs. NON-COMPUTATIONAL types)
- Step-by-step process
- 6 worked examples from 16 expert templates
- Special considerations for borderline cases
- Quality checks

**Usage**: Reference this while filling in CSV

---

### 3. Preview Document
**Location**: `PREVIEW_First_10_Sections.md`

**Purpose**: Quick reference showing first 10 sections with classification templates

**Usage**: Practice classification on these sections before doing full review

---

## Dataset Summary

### Total Sections
- **79 filtered sections** (from Phase 1 regex filtering)

### Ground Truth Rules (11 sections)
**All 11 GT rules are present in the filtered set** ✅

1. 4.1.1.1 (1) - 말뚝기초 축방향 허용지지력
2. 4.1.1.1 (2) - 말뚝기초 축방향 허용변위
3. 4.1.1.8 (1) - [Title from filtered set]
4. 4.1.4.1 (1) - [Title from filtered set]
5. 4.1.4.2 (1) - [Title from filtered set]
6. 4.1.4.2 (2) - [Title from filtered set]
7. 4.1.4.3 (1) ① - [Title from filtered set]
8. 4.1.4.3 (1) ② - [Title from filtered set]
9. 4.1.5.2 (2) - [Title from filtered set]
10. 4.2.3.2 (1) - [Title from filtered set]
11. 4.2.3.2 (3) - [Title from filtered set]

**Critical validation**: All 11 GT rules MUST be classified as COMPUTATIONAL. If any GT rule appears non-computational, the classification criteria need revision.

### Discovered Sections
- **68 sections** (79 total - 11 GT = 68 discovered)
- **Expected breakdown** (based on initial analysis):
  - ~34 (50%): Truly COMPUTATIONAL
  - ~9 (13%): PROCEDURAL (testing protocols)
  - ~5 (7%): REFERENCE (external standards)
  - ~2 (3%): GUIDELINE (qualitative)
  - ~18 (26%): AMBIGUOUS (borderline)

---

## Manual Review Process

### Step 1: Start with Ground Truth Rules
**Purpose**: Validate classification criteria

**Process**:
1. Filter CSV to show only `is_ground_truth=YES` rows (11 sections)
2. Classify all 11 GT rules
3. **Validation**: All should be COMPUTATIONAL
4. If any GT rule seems non-computational, revise criteria in guidelines

**Expected outcome**: 11/11 COMPUTATIONAL

---

### Step 2: Review Discovered Sections in Batches
**Process**:
- Day 1: Sections 1-20 (including GT rules)
- Day 2: Sections 21-40
- Day 3: Sections 41-60
- Day 4: Sections 61-79
- Day 5: Quality check, resolve AMBIGUOUS cases

**For each section**:
1. Read Korean text carefully
2. Ask: "Does it specify HOW to calculate?"
3. Ask: "Can I write executable code for this?"
4. Classify: COMPUTATIONAL / PROCEDURAL / REFERENCE / GUIDELINE / AMBIGUOUS
5. Document reasoning (1-2 sentences)
6. Fill in indicator columns (has_formula, etc.)

---

### Step 3: Quality Check
After completing all 79 sections:

1. **GT Preservation**: All 11 GT rules should be COMPUTATIONAL
2. **Distribution check**:
   - COMPUTATIONAL: ~40-50% (expected ~45 sections)
   - NON-COMPUTATIONAL: ~40-50% (expected ~34 sections)
   - AMBIGUOUS: <10% (expected <5 sections after discussion)
3. **Consistency**: Similar sections should have similar classifications
4. **Reasoning**: Every classification should have clear logic

---

### Step 4: Resolve AMBIGUOUS Cases
**For each AMBIGUOUS classification**:
1. Review reasoning
2. Consult examples in guidelines
3. Make final decision: COMPUTATIONAL or NON-COMPUTATIONAL
4. Document why it was borderline

**Goal**: Reduce AMBIGUOUS to <5 cases (need discussion with team)

---

## Expected Deliverable

After manual review completion:

**File**: `manual_ground_truth_classification.csv` (fully filled)

**Statistics**:
- 79 sections classified
- 11 GT rules validated as COMPUTATIONAL (100%)
- ~45 sections classified as COMPUTATIONAL (57%)
- ~34 sections classified as NON-COMPUTATIONAL (43%)
- <5 sections remain AMBIGUOUS (<6%)

**Next step**: Use this ground truth to validate LLM filter

---

## Timeline

### Estimated Time
- **10-15 minutes per section** (read text, analyze, classify, document)
- **79 sections × 12 minutes avg = ~16 hours**
- **Spread over 3-5 days**: ~3-5 hours per day

### Recommended Schedule
| Day | Task | Sections | Time |
|-----|------|----------|------|
| Day 1 | GT rules + sections 1-20 | 20 | 4 hours |
| Day 2 | Sections 21-40 | 20 | 3.5 hours |
| Day 3 | Sections 41-60 | 20 | 3.5 hours |
| Day 4 | Sections 61-79 | 19 | 3 hours |
| Day 5 | Quality check + resolve AMBIGUOUS | - | 2 hours |
| **Total** | | **79** | **16 hours** |

---

## Classification Tips

### Red Flags for NON-COMPUTATIONAL

**PROCEDURAL indicators**:
- "시험을 통해" (through testing)
- "시험방법" (test method)
- "측정" (measurement)
- "검토한다" (review)
- "확인한다" (verify)

**REFERENCE indicators**:
- "KDS...규정에 따른다" (follow KDS regulations)
- "...기준을 적용한다" (apply standards)
- "...에 준한다" (comply with)

**GUIDELINE indicators**:
- "적절히" (appropriately)
- "충분히" (sufficiently)
- "고려하여" (considering)
- "판단한다" (judge)
- No numbers or formulas

### Green Flags for COMPUTATIONAL

**Formula indicators**:
- Mathematical operators: `=`, `≤`, `≥`, `<`, `>`
- Equations: "A = B × C"
- Functions: "min(X, Y)", "max(A, B)"

**Arithmetic indicators**:
- "곱한 값" (multiplied value)
- "나눈 값" (divided value)
- "합한 값" (summed value)

**Threshold indicators**:
- "이상" (at least)
- "이하" (at most)
- "초과" (exceeds)
- "미만" (less than)
- Numbers with comparisons: "18 MPa 이상"

**Algorithmic indicators**:
- "작은 값으로 한다" (use the smaller value)
- "큰 값으로 한다" (use the larger value)
- "경우에는" (in case of... conditional logic)

---

## Quality Control

### Self-Check Questions

After classifying each section, ask:

1. **Is the classification consistent with guidelines?**
   - Review examples in `MANUAL_REVIEW_GUIDELINES.md`

2. **Does the reasoning clearly explain the decision?**
   - Someone else should understand why from your reasoning

3. **Are all indicator columns filled correctly?**
   - has_formula, has_threshold, has_arithmetic should match classification

4. **If it's NON-COMPUTATIONAL, which type is it?**
   - PROCEDURAL, REFERENCE, GUIDELINE should be specified in classification

5. **If it's AMBIGUOUS, what makes it borderline?**
   - Document specific ambiguity in reasoning

---

## Next Steps After Completion

1. **Analyze false positive patterns** → `false_positive_analysis.md`
   - What keywords caused false positives?
   - Common patterns in NON-COMPUTATIONAL sections?

2. **Design LLM prompt** using classification insights
   - Use COMPUTATIONAL sections as positive examples
   - Use NON-COMPUTATIONAL sections as negative examples

3. **Validate LLM filter** against this ground truth
   - Target: >90% precision, >85% recall

4. **Iterate** until LLM achieves target metrics

---

## Contact for Questions

If you encounter:
- **Borderline cases**: Mark as AMBIGUOUS, document in reasoning
- **Unclear Korean text**: Note in reasoning, ask for clarification
- **Inconsistent guidelines**: Document issue, suggest guideline revision

---

## Files Summary

| File | Purpose | Status |
|------|---------|--------|
| `manual_ground_truth_classification.csv` | Main working document | ✅ Ready |
| `MANUAL_REVIEW_GUIDELINES.md` | Classification instructions | ✅ Ready |
| `PREVIEW_First_10_Sections.md` | Practice examples | ✅ Ready |
| `MANUAL_REVIEW_SETUP_COMPLETE.md` | This file - setup summary | ✅ Ready |

---

**✅ Manual review setup complete. Ready to begin classification!**

**Start with**: Ground Truth rules (11 sections) to validate criteria before proceeding to discovered sections.

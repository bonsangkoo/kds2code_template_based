# Manual Review Classification Guidelines
**Date**: 2025-10-23
**Purpose**: Establish ground truth for validating LLM computational filter

---

## Overview

You are classifying 79 Korean building code (KDS 11 50 15) sections to determine which are **truly computational** (requiring code implementation) vs. **non-computational** (procedural, reference-only, or qualitative).

---

## Classification Categories

### ✅ COMPUTATIONAL
**Definition**: Section contains implementable formulas, numerical thresholds, or algorithmic logic that can be translated to executable code.

**Must have at least ONE of**:
- Explicit mathematical formula (e.g., "A = B × C", "min(X, Y)", "P / A")
- Numerical threshold with comparison (e.g., "≥ 18 MPa", "3/8을 초과", "48배 이상")
- Algorithmic logic (e.g., "작은 값으로 한다" = use the smaller value)
- Arithmetic procedure (e.g., "곱한 값으로 산정" = calculate by multiplying)

**Positive indicators (Korean)**:
- Mathematical operators: `=`, `≤`, `≥`, `<`, `>`, `±`
- Arithmetic phrases: `곱한 값`, `나눈 값`, `합한 값`, `뺀 값`
- Min/max phrases: `작은 값`, `큰 값`, `min`, `max`
- Calculation verbs: `계산한다`, `산정한다`, `구한다`
- Threshold terms: `이상`, `이하`, `초과`, `미만`, `최소`, `최대`
- Conditional: `경우`, `경우에는`, `...때`, `...하면`

### ❌ NON-COMPUTATIONAL

#### Type 1: PROCEDURAL
**Definition**: Testing, measurement, or construction protocols without formulas.

**Indicators**:
- Testing methods: `시험을 통해`, `시험방법`, `측정방법`
- Procedures: `검토한다`, `확인한다`, `조사한다`
- Instructions: `실시한다`, `수행한다`

**Example**:
> "지반의 강도정수는 원위치시험 또는 실내시험을 통해 결정한다."
> (Ground strength parameters are determined through testing.)
> → **NON-COMPUTATIONAL** (tells you HOW to obtain values, not HOW to calculate them)

#### Type 2: REFERENCE
**Definition**: Points to external standards or other sections without providing formulas.

**Indicators**:
- External references: `KDS...규정에 따른다`, `...기준을 적용한다`
- Section references: `...에 준한다`, `...를 참조한다`

**Example**:
> "얕은기초 설계는 KDS 11 50 10의 규정에 따른다."
> (Shallow foundation design follows KDS 11 50 10.)
> → **NON-COMPUTATIONAL** (no formula provided, just points elsewhere)

#### Type 3: GUIDELINE
**Definition**: Qualitative requirements without numerical criteria or formulas.

**Indicators**:
- Qualitative terms: `적절히`, `충분히`, `적당히`, `알맞게`
- Subjective verbs: `고려한다`, `판단한다`, `감안한다`
- No numbers or formulas

**Example**:
> "기초의 지지력은 지반조사 결과를 고려하여 적절히 결정해야 한다."
> (Foundation bearing capacity should be appropriately determined considering soil investigation.)
> → **NON-COMPUTATIONAL** ("appropriately" is subjective, no numerical criteria)

#### Type 4: LIST/ENUMERATION
**Definition**: Lists factors or considerations without formulas or calculations.

**Indicators**:
- List markers: `다음`, `다음과 같다`, `다음 사항`
- Enumerations: `①`, `②`, `③` without associated formulas

**Example**:
> "다음 사항들을 검토한다: ① 침하량 ② 횡방향 변위량 ③ 지지력"
> (Review the following: ① settlement ② lateral displacement ③ bearing capacity)
> → **NON-COMPUTATIONAL** (lists items to review, doesn't say how to calculate them)

### ⚠️ AMBIGUOUS
**Definition**: Borderline cases requiring deeper analysis or expert judgment.

**When to use**:
- Section has some computational keywords but unclear if implementable
- Mix of qualitative guidance and numerical references
- Uncertain if it's a formula or just a constraint

**Action**: Mark as AMBIGUOUS and provide detailed reasoning for discussion.

---

## Classification Process

### Step 1: Read the Korean text carefully
- Don't rely solely on keywords
- Understand the semantic meaning

### Step 2: Ask three questions

**Q1: Does it specify HOW to calculate?**
- YES → Likely COMPUTATIONAL
- NO → Likely NON-COMPUTATIONAL

**Q2: Does it contain numbers or formulas?**
- YES → Check if they're used in calculations or just references
- NO → Likely NON-COMPUTATIONAL (unless algorithmic logic like min/max)

**Q3: Can I write executable code for this?**
- YES → COMPUTATIONAL
- NO → NON-COMPUTATIONAL
- UNSURE → AMBIGUOUS

### Step 3: Classify and document

Fill in CSV columns:
1. **classification**: COMPUTATIONAL, PROCEDURAL, REFERENCE, GUIDELINE, or AMBIGUOUS
2. **reasoning**: 1-2 sentences explaining your decision
3. **has_formula**: YES/NO - Explicit mathematical expression present
4. **has_threshold**: YES/NO - Numerical comparison (≥, ≤, etc.)
5. **has_arithmetic**: YES/NO - Arithmetic operations (multiply, divide, add, subtract)
6. **computational_keywords**: List keywords that suggest computational (e.g., "곱한 값", "산정")
7. **non_computational_indicators**: List red flags (e.g., "시험을 통해", "규정에 따른다")

---

## Examples from 16 Expert Templates

### Example 1: Min/Max Selection (COMPUTATIONAL)
```
Section: 4.1.1.1 (1)
Text: "말뚝기초의 축방향 허용지지력은 말뚝본체의 허용압축하중과 지반의 허용지지력 중 작은 값으로 한다."
Translation: "Axial allowable bearing capacity is the smaller value between pile body allowable compression and ground allowable bearing."

Classification: COMPUTATIONAL
Reasoning: Algorithmic logic - min(A, B) operation clearly specified ("작은 값으로 한다")
has_formula: YES (min function)
has_threshold: NO
has_arithmetic: NO (just selection)
computational_keywords: "작은 값으로 한다"
non_computational_indicators: (none)
```

### Example 2: Arithmetic Multiplication (COMPUTATIONAL)
```
Section: 4.1.1.2 (1) ①
Text: "강말뚝 본체의 허용압축하중은 강재의 허용압축응력에 본체의 유효단면적을 곱한 값에 세장비 및 말뚝이음에 의한 지지하중 감소를 고려하여 결정한다."
Translation: "Allowable compressive load is determined by multiplying allowable stress by effective cross-section area, considering reductions for slenderness and joints."

Classification: COMPUTATIONAL
Reasoning: Explicit arithmetic - sequential multiplication with reduction factors
has_formula: YES (multiplication)
has_threshold: NO
has_arithmetic: YES ("곱한 값")
computational_keywords: "곱한 값", "결정한다"
non_computational_indicators: (none)
```

### Example 3: Threshold Check (COMPUTATIONAL)
```
Section: 4.1.1.4 (2) [HYPOTHETICAL]
Text: "나선철근의 겹침이음 길이는 나선철근 지름의 48배 이상으로 하되, 300mm 이상이어야 한다."
Translation: "Spiral reinforcement lap length must be at least 48 times diameter, and at least 300mm."

Classification: COMPUTATIONAL
Reasoning: Multiple numerical thresholds - max(48d, 300mm)
has_formula: YES (max with multiplication)
has_threshold: YES ("48배 이상", "300mm 이상")
has_arithmetic: YES (48 × d)
computational_keywords: "이상", "48배"
non_computational_indicators: (none)
```

### Example 4: Testing Protocol (NON-COMPUTATIONAL - PROCEDURAL)
```
Section: 4.1.5.4 (2) [HYPOTHETICAL]
Text: "지반의 강도정수는 원위치시험 또는 실내시험을 통해 결정한다."
Translation: "Ground strength parameters are determined through in-situ testing or laboratory testing."

Classification: PROCEDURAL
Reasoning: Describes HOW to obtain values (testing), not HOW to calculate them
has_formula: NO
has_threshold: NO
has_arithmetic: NO
computational_keywords: "결정한다" (but in procedural context)
non_computational_indicators: "시험을 통해" (through testing)
```

### Example 5: External Reference (NON-COMPUTATIONAL - REFERENCE)
```
Section: 4.2.1.3 (1) [HYPOTHETICAL]
Text: "얕은기초 설계는 KDS 11 50 10의 규정에 따른다."
Translation: "Shallow foundation design follows the regulations of KDS 11 50 10."

Classification: REFERENCE
Reasoning: Points to external standard without providing formula
has_formula: NO
has_threshold: NO
has_arithmetic: NO
computational_keywords: (none)
non_computational_indicators: "규정에 따른다" (follow regulations)
```

### Example 6: Qualitative Guideline (NON-COMPUTATIONAL - GUIDELINE)
```
Section: 4.1.3.5 (3) [HYPOTHETICAL]
Text: "기초의 지지력은 지반조사 결과를 고려하여 적절히 결정해야 한다."
Translation: "Foundation bearing capacity should be appropriately determined considering soil investigation results."

Classification: GUIDELINE
Reasoning: Qualitative ("적절히" = appropriately) without numerical criteria
has_formula: NO
has_threshold: NO
has_arithmetic: NO
computational_keywords: "결정" (but in qualitative context)
non_computational_indicators: "적절히" (appropriately), "고려하여" (considering)
```

---

## Special Considerations

### Ground Truth Rules (11 sections)
**All 11 GT rules MUST be classified as COMPUTATIONAL** - if any GT rule appears non-computational, the classification criteria need revision.

**GT Rules**:
1. 4.1.1.1 (1)
2. 4.1.1.1 (2)
3. 4.1.1.2 (1) ①
4. 4.1.1.2 (1) ① 가
5. 4.1.1.2 (1) ① 나
6. 4.1.1.2 (1) ① 다
7. 4.1.1.2 (2)
8. 4.1.1.2 (3) ①
9. 4.1.1.2 (3) ②
10. 4.1.1.2 (3) ③
11. 4.1.1.3 (1)

### Borderline Cases

**Case 1: Calculation verb + qualitative term**
> "...를 고려하여 계산한다" (calculate considering...)

**Decision**: If "고려하여" (considering) is vague → likely GUIDELINE
If section specifies HOW to consider → likely COMPUTATIONAL

**Case 2: Numerical reference without formula**
> "18 MPa 이상이어야 한다" (must be at least 18 MPa)

**Decision**: If it's a constraint to check → COMPUTATIONAL (threshold check)
If it's just a requirement statement → depends on context

**Case 3: List with formulas**
> "다음 사항을 검토: ① A = B × C ② D ≥ 18"

**Decision**: If list items have formulas → COMPUTATIONAL (each item is a rule)
If list items are just factors → NON-COMPUTATIONAL (GUIDELINE or LIST)

---

## Quality Checks

After completing classification:

1. **GT Preservation**: All 11 GT rules should be COMPUTATIONAL
2. **Consistency**: Similar sections should have similar classifications
3. **Distribution**: Expect ~50-60% COMPUTATIONAL, ~40-50% NON-COMPUTATIONAL
4. **Reasoning**: Every classification should have clear, logical reasoning

---

## Output Format

For each section in CSV:

```csv
section_id,title,full_text,is_ground_truth,classification,reasoning,has_formula,has_threshold,has_arithmetic,computational_keywords,non_computational_indicators
4.1.1.1 (1),말뚝기초의 축방향 허용지지력,"말뚝기초의 축방향 허용지지력은...",YES,COMPUTATIONAL,"Algorithmic logic - min(A,B) operation specified",YES,NO,NO,"작은 값으로 한다",""
4.1.5.4 (2),지반 강도정수 결정,"지반의 강도정수는 원위치시험...",NO,PROCEDURAL,"Describes testing method, not calculation procedure",NO,NO,NO,"결정한다","시험을 통해"
```

---

## Timeline

**Estimated time**: 3-5 days (10-15 minutes per section × 79 sections = ~20 hours)

**Process**:
- Day 1: Review sections 1-20 + GT rules
- Day 2: Review sections 21-40
- Day 3: Review sections 41-60
- Day 4: Review sections 61-79
- Day 5: Quality check, resolve AMBIGUOUS cases

---

## Next Steps After Manual Review

1. Analyze false positive patterns → `false_positive_analysis.md`
2. Design template-guided LLM prompt using results
3. Validate LLM filter against this ground truth
4. Target: >90% precision, >85% recall, 100% GT preservation

---

**Start with GT rules first to validate classification criteria!**

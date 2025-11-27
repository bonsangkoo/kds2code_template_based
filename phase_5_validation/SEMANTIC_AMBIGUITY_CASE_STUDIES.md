# Semantic Ambiguity Case Studies: Manual vs. LLM Interpretation

## Executive Summary

This document presents **three case studies** where validation "failures" reveal **fundamental ambiguities in Korean building code text** rather than LLM errors. These cases demonstrate that:

1. **Expert human implementers** made subjective interpretation choices
2. **LLM interpretations** are often equally or MORE valid than manual implementations
3. **Natural language specifications** inherently contain semantic ambiguities that impact automated code generation

**These findings have important implications for research on natural language to code translation.**

---

# Case Study 1: Scope Ambiguity

## Rule 4.1.4.1 (1) - 나무말뚝의 허용압축응력

### Korean Text

```
나무말뚝의 허용압축응력은 소나무, 낙엽송, 미송의 경우 5 MPa,
기타 수종의 경우는 상시 습윤상태에서의 허용압축응력과 5 MPa 중 작은 값을 택하며,
허용압축하중은 나무말뚝의 최소단면에 대해 산정한다.
```

**English Translation**: "For timber piles, the allowable compressive **stress** is 5 MPa for pine/larch/fir; for other species, take the smaller of wet compression stress and 5 MPa; the allowable compressive **load** is calculated based on the minimum cross-section."

**Structure**: TWO sentences
1. **Sentence 1**: Stress calculation (응력)
2. **Sentence 2**: Load calculation (하중 = stress × section)

---

### Manual (GT) Implementation - 2 Parameters

```python
@tomok.rule_method
def allowable_compressive_stress_of_timber_pile(fIalcswc, fIalcstA):
    """나무말뚝의 허용압축응력

    Args:
        fIalcswc (float): 상시 습윤상태에서의 허용압축응력
        fIalcstA (float): 소나무, 낙엽송, 미송인 경우  # Float used as boolean!

    Returns:
        fOalcstp (float): 나무말뚝의 허용압축응력 (소나무, 낙엽송, 미송)
        fOalcsop (float): 기타수종의 허용압축응력
    """
    if fIalcstA != 0:  # Float as boolean flag
        fOalcstp = 5
        return tomok.RuleUnitResult(result_variables={"fOalcstp": fOalcstp})
    else:
        fOalcsop = min(fIalcswc, 5)
        return tomok.RuleUnitResult(result_variables={"fOalcsop": fOalcsop})
```

**Manual Interpretation**:
- ✅ Implements **Sentence 1 only** (stress calculation)
- ❌ Ignores **Sentence 2** (load calculation)
- ⚠️ Uses `float` as boolean flag (`fIalcstA != 0`) - unusual design pattern
- ⚠️ Returns different variable names based on condition - inconsistent interface

**Rationale**: Rule title is "허용압축응력" (allowable stress), so second sentence may be explanatory context

---

### LLM Generated Implementation - 3 Parameters

```python
@tomok.rule_method
def calculate_allowable_compression_stress(self, tree_type: str,
                                           wet_compression_stress: float,
                                           min_section: float):
    '''나무말뚝의 허용압축응력은 소나무, 낙엽송, 미송의 경우 5 MPa, 기타 수종의 경우는
    상시 습윤상태에서의 허용압축응력과 5 MPa 중 작은 값을 택하며,
    허용압축하중은 나무말뚝의 최소단면에 대해 산정한다.

    Args:
        tree_type (str): 나무 종류
        wet_compression_stress (float): 상시 습윤상태에서의 허용압축응력
        min_section (float): 나무말뚝의 최소단면

    Returns:
        allowable_compression_load (float): 허용압축하중
    '''
    # Determine stress based on tree type
    if tree_type in ['소나무', '낙엽송', '미송']:
        allowable_stress = 5.0
    else:
        allowable_stress = min(wet_compression_stress, 5.0)

    # Calculate load from stress × section
    allowable_compression_load = allowable_stress * min_section

    return tomok.RuleUnitResult(
        result_variables={"allowable_compression_load": allowable_compression_load}
    )
```

**LLM Interpretation**:
- ✅ Implements **BOTH sentences** (stress + load)
- ✅ Uses `str` enum for tree type - better type safety
- ✅ Consistent single output variable
- ✅ Returns more useful value (load vs. stress)

**Rationale**: Second sentence uses "산정한다" (shall calculate) - imperative verb suggesting functional requirement

---

### Ambiguity Analysis

**The Source of Ambiguity**:

Korean building codes often include **explanatory context** alongside **functional requirements** without clear syntactic markers distinguishing them.

**Question**: Is Sentence 2 a functional requirement or explanatory note?

| Evidence for Explanatory | Evidence for Functional |
|--------------------------|-------------------------|
| Rule title focuses on "응력" (stress) | Uses imperative "산정한다" (shall calculate) |
| Many rules separate explanatory text | No syntactic marker (e.g., "참고:", "주:") |
| Simpler to implement stress only | Engineers ultimately need load values |

**Linguistic Analysis**:

The Korean connective "며" (and/while) can link:
1. **Coordinate clauses** (equal functional requirements)
2. **Subordinate clauses** (main requirement + additional context)

Without discourse markers, both interpretations are **linguistically valid**.

---

### Validation Results

**Parameter Count**: Manual 2, Generated 3 → **Validation aborted**

**Impact**: This rule cannot be validated due to structural mismatch, NOT because of computational errors.

---

### Which is More Correct?

**Manual Advantages**:
- Simpler interface (2 parameters)
- Matches rule title scope
- Common in Korean code conventions to include context

**LLM Advantages**:
- Implements complete text literally
- More useful output (engineers need load for design)
- Better code quality (type safety, consistency)
- Second sentence has imperative verb

**Verdict**: **Both interpretations are defensible**. The LLM's literal interpretation may actually be MORE useful for engineering practice, even if it doesn't match the manual GT.

---

# Case Study 2: Validation vs. Calculation Ambiguity

## Rule 4.1.4.2 (1) - 기성콘크리트말뚝의 허용압축응력

### Korean Text

```
기성콘크리트말뚝의 장기 허용압축응력은 콘크리트 설계기준강도의 최대 1/4까지를 적용할 수 있으며,
단기 허용압축응력은 장기 허용압축응력의 1.5배로 한다.
```

**English Translation**: "For precast concrete piles, the long-term allowable compressive stress **can apply up to** a maximum of 1/4 of the concrete design strength; short-term allowable stress is 1.5 times the long-term allowable stress."

**Key Phrase**: "최대 1/4까지를 적용할 수 있으며"
- Literal: "can apply up to a maximum of 1/4"
- Ambiguous between: VALIDATE limit vs. CALCULATE value

---

### Manual (GT) Implementation - 2 Parameters

```python
@tomok.rule_method
def allowable_compressive_stress_of_precast_concrete_pile(fIfck, fIlacspc):
    """기성콘크리트말뚝의 허용압축응력

    Args:
        fIfck (float): 콘크리트 설계기준 압축강도
        fIlacspc (float): 기성콘크리트말뚝의 장기 허용압축응력  # Already calculated!

    Returns:
        fOlacspc (float): 기성콘크리트말뚝의 장기 허용압축응력
        fOsacspc (float): 기성콘크리트말뚝의 단기 허용압축응력
        pass_fail (bool): 판단 결과
    """
    if fIlacspc <= fIfck * 0.25:  # VALIDATION: check if given value is within limit
        fOlacspc = fIlacspc
        fOsacspc = fOlacspc * 1.5
        return tomok.RuleUnitResult(
            result_variables={
                "pass_fail": True,
                "fOlacspc": fOlacspc,
                "fOsacspc": fOsacspc,
            }
        )
    else:
        return tomok.RuleUnitResult(result_variables={"pass_fail": False})
```

**Manual Interpretation**:
- Takes **already-calculated** long-term stress as input
- **Validates** it's ≤ design_strength / 4
- If valid, returns it unchanged + calculates short-term stress
- **Function type**: VALIDATION + PASS-THROUGH

**Rationale**: "적용할 수 있으며" (can apply) suggests checking applicability of an existing value

---

### LLM Generated Implementation - 1 Parameter

```python
@tomok.rule_method
def calculate_allowable_stress(self, design_strength: float):
    '''기성콘크리트말뚝의 장기 허용압축응력과 단기 허용압축응력을 계산한다.

    Args:
        design_strength (float): 콘크리트 설계기준강도

    Returns:
        long_term_stress (float): 장기 허용압축응력
        short_term_stress (float): 단기 허용압축응력
    '''
    # CALCULATION: compute long-term stress from design strength
    long_term_stress = design_strength * 0.25

    # Calculate short-term stress
    short_term_stress = long_term_stress * 1.5

    return tomok.RuleUnitResult(
        result_variables={
            "long_term_stress": long_term_stress,
            "short_term_stress": short_term_stress
        }
    )
```

**LLM Interpretation**:
- Takes only design strength as input
- **Calculates** long-term stress = design_strength / 4
- **Function type**: CALCULATION

**Rationale**: "최대 1/4까지" (up to 1/4) provides a formula for calculation

---

### Ambiguity Analysis

**The Source of Ambiguity**:

The phrase "최대 1/4까지를 적용할 수 있으며" is genuinely ambiguous:

**Interpretation A (Manual)**: VALIDATION RULE
- "적용할 수 있으며" = "can apply" → checking if a value **can be applied**
- Assumes engineer has already calculated long-term stress
- Rule validates whether that value is acceptable

**Interpretation B (LLM)**: CALCULATION RULE
- "최대 1/4까지" = "up to 1/4" → provides the **formula**
- Assumes engineer has design strength and needs stress value
- Rule computes the maximum allowable stress

**Linguistic Evidence**:

| For Validation (Manual) | For Calculation (LLM) |
|------------------------|----------------------|
| Verb "적용하다" (apply) suggests checking applicability | "최대" (maximum) provides explicit numeric bound |
| Modal "수 있으며" (can) indicates conditional permission | Standard pattern: input → formula → output |
| Manual flowchart shows validation diamond | Simpler interface (1 param vs. 2) |

Both readings are **grammatically and semantically valid** in Korean.

---

### Workflow Implications

**Manual workflow**:
```
Engineer calculates stress → Rule validates ≤ fck/4 → Returns boolean + short-term
```

**LLM workflow**:
```
Engineer provides design strength → Rule calculates stress = fck/4 → Returns both stresses
```

**Which workflow makes more engineering sense?**

- **Manual**: Assumes engineer has flexibility in choosing long-term stress (not necessarily max)
- **LLM**: Directly provides the maximum allowable stress (most common use case)

Both workflows are **valid in practice** depending on design stage.

---

### Validation Results

**Parameter Count**: Manual 2, Generated 1 → **Validation aborted**

---

### Which is More Correct?

**Manual Advantages**:
- Allows engineer flexibility (can use less than max)
- Validation-centric approach common in code-checking tools
- Returns pass/fail flag

**LLM Advantages**:
- Simpler interface (1 parameter)
- Directly provides max allowable value (most common need)
- Cleaner computation flow

**Verdict**: **This is a fundamental workflow disagreement, not an error**. Both implementations serve different engineering use cases. The Korean text does not definitively specify which workflow is intended.

---

# Case Study 3: OR vs. AND Logic Ambiguity

## Rule 4.1.4.3 (1) ② - 현장타설 콘크리트말뚝 (건조 타설)

### Korean Text

```
말뚝본체 콘크리트 타설을 위한 굴착구멍에 물 또는 흙탕물이 없는 상태에서 콘크리트가 타설될 경우
또는 수중타설콘크리트에 대한 조치가 있는 경우는
콘크리트 설계기준강도의 25% 또는 8.5 MPa 이하
```

**English Translation**: "When concrete is cast in excavated holes without water/mud OR when measures for underwater casting are taken, [the allowable stress shall be] ≤ 25% of design strength OR ≤ 8.5 MPa"

**Key Phrase**: "25% 또는 8.5 MPa 이하"
- Literal: "25% OR 8.5 MPa or less"
- Ambiguous: Does "또는" (OR) mean EITHER condition or BOTH conditions?

---

### Manual (GT) Implementation - OR Logic

```python
@tomok.rule_method
def long_term_allowable_compressive_stress_of_cast_in_place_concrete_pile(fIloteco, fIfck):
    """현장타설 콘크리트말뚝의 장기 허용압축응력

    Args:
        fIloteco (float): 현장타설 콘크리트말뚝의 장기 허용압축응력
        fIfck (float): 콘크리트 설계기준 압축강도

    Returns:
        pass_fail (bool): 판단 결과
    """
    # OR logic: Pass if EITHER condition is satisfied
    if fIloteco <= fIfck * 0.25 or fIloteco <= 8.5:
        return tomok.RuleUnitResult(result_variables={"pass_fail": True})
    else:
        return tomok.RuleUnitResult(result_variables={"pass_fail": False})
```

**Manual Interpretation**: **PERMISSIVE OR**
- Pass if `allowable ≤ design * 0.25` **OR** `allowable ≤ 8.5`
- Either condition independently satisfies requirement
- More lenient interpretation

**Logic**: The two limits are **alternative acceptable criteria**

---

### LLM Generated Implementation - AND Logic

```python
@tomok.rule_method
def check_concrete_strength(self, concrete_strength: float, design_strength: float):
    '''말뚝본체 콘크리트 타설을 위한 굴착구멍에 물 또는 흙탕물이 없는 상태에서 콘크리트가 타설될 경우
    또는 수중타설콘크리트에 대한 조치가 있는 경우는 콘크리트 설계기준강도의 25% 또는 8.5 MPa 이하

    Args:
        concrete_strength (float): 콘크리트 강도
        design_strength (float): 설계 강도

    Returns:
        is_valid (bool): 콘크리트 강도가 설계 강도의 25% 또는 8.5 MPa 이하인지 여부
    '''
    # AND logic via min(): Pass if BOTH conditions are satisfied
    max_allowed = min(design_strength * 0.25, 8.5)
    is_valid = concrete_strength <= max_allowed

    return tomok.RuleUnitResult(result_variables={"is_valid": is_valid})
```

**LLM Interpretation**: **RESTRICTIVE AND**
- Pass if `allowable ≤ min(design * 0.25, 8.5)`
- Must satisfy BOTH conditions (the more restrictive limit)
- More conservative interpretation

**Logic**: "이하" (or less) applies to the entire phrase → take the **minimum** (most restrictive)

---

### Ambiguity Analysis

**The Source of Ambiguity**:

Korean "또는" (or) in constraint contexts can mean:

**Interpretation A (Manual)**: **DISJUNCTIVE OR** (Either/Or)
- Engineer can choose to satisfy EITHER limit
- Two **independent acceptable criteria**
- Common in building codes: "use this method OR that method"

**Interpretation B (LLM)**: **CONJUNCTIVE AND** (Min/Both)
- "25% 또는 8.5 MPa 이하" = "whichever is **smaller** of 25% or 8.5 MPa"
- The phrase provides TWO caps, both apply
- "이하" (or less) applies to entire expression → most restrictive interpretation

**Linguistic Analysis**:

The key is how "이하" (or less) scopes over "A 또는 B":

```
Reading 1: [A 이하] 또는 [B 이하]  → "≤A OR ≤B"  (EITHER condition)
Reading 2: [A 또는 B] 이하          → "≤ min(A,B)" (BOTH conditions via minimum)
```

Korean syntax does NOT disambiguate between these readings!

---

### Test Case Analysis

**Test inputs showing disagreement**:

| Input (allowable, design) | Manual Result | LLM Result | Why Different? |
|---------------------------|---------------|------------|-----------------|
| (1.0, 1.0) | ✅ Pass | ❌ Fail | Manual: 1.0 ≤ 8.5 (OR satisfied)<br>LLM: 1.0 > min(0.25, 8.5) = 0.25 |
| (0.5, 0.5) | ✅ Pass | ❌ Fail | Manual: 0.5 ≤ 8.5 (OR satisfied)<br>LLM: 0.5 > min(0.125, 8.5) = 0.125 |
| (5.0, 10.0) | ✅ Pass | ❌ Fail | Manual: 5.0 ≤ 8.5 (OR satisfied)<br>LLM: 5.0 > min(2.5, 8.5) = 2.5 |
| (10.0, 5.0) | ❌ Fail | ❌ Fail | Both agree: 10.0 > both limits |

**Pattern**: Manual passes when `allowable ≤ 8.5` (absolute limit), even if `allowable > design * 0.25` (percentage limit)

**Engineering Implication**:
- Manual allows **8.5 MPa for all design strengths ≥ 34 MPa**
- LLM restricts to **min(0.25 * design, 8.5)** - more conservative

---

### Engineering Perspective

**Manual (OR) - More Permissive**:
- **Safety Philosophy**: Provides multiple acceptable paths
- **Practical Benefit**: Simpler for low-strength concrete (always allows up to 8.5 MPa)
- **Industry Practice**: Common in codes to offer alternative compliance methods

**LLM (AND via MIN) - More Conservative**:
- **Safety Philosophy**: Use the most restrictive limit
- **Mathematical Reading**: "이하" applies to entire expression
- **Fail-safe Design**: When in doubt, take stricter interpretation

**Which is safer?**

The LLM's interpretation is **MORE CONSERVATIVE** and arguably **SAFER** from a structural engineering standpoint!

---

### Validation Results

**Parameter Count**: Both 2 parameters ✅

**Test Results**: 5/8 tests passing (62.5%) - **BELOW 80% threshold**

**Why failing**: Semantic disagreement on OR vs. AND logic, not computational error

---

### Which is More Correct?

**Manual Advantages**:
- More permissive (builder-friendly)
- Allows 8.5 MPa absolute limit for convenience
- OR logic common in Korean building codes

**LLM Advantages**:
- More conservative (safety-first)
- Mathematical consistency ("이하" scopes over full phrase)
- Fail-safe interpretation when ambiguous

**Verdict**: **Neither is objectively correct**. This is a **genuine semantic ambiguity** in the Korean text. Different interpretations lead to different safety margins. The manual chose permissive OR logic, the LLM chose conservative AND logic via `min()`.

**Critical Observation**: The Korean building code text itself is **ambiguous** and should be clarified for consistent implementation!

---

# Cross-Cutting Observations

## 1. Types of Semantic Ambiguity

| Type | Example | Root Cause |
|------|---------|------------|
| **Scope Ambiguity** | Rule 4.1.4.1 (1) | Unclear which sentences are functional requirements vs. context |
| **Workflow Ambiguity** | Rule 4.1.4.2 (1) | Unclear if rule validates existing value or calculates new value |
| **Logic Ambiguity** | Rule 4.1.4.3 (1) ② | Korean "또는" (OR) in constraint contexts is ambiguous |

## 2. Linguistic Patterns Causing Ambiguity

### Pattern 1: Absence of Discourse Markers

Korean building codes rarely use explicit markers like:
- "참고:" (Note:) - for explanatory context
- "계산식:" (Formula:) - for calculations
- "조건:" (Condition:) - for validation criteria

**Impact**: Readers must infer functional vs. explanatory text from context

### Pattern 2: Modal Verb Ambiguity

Korean modals like "수 있다" (can) are ambiguous:
- Permissive: "may use this value" (validation)
- Capability: "is calculated as" (calculation)

### Pattern 3: Connective Ambiguity

"또는" (or) has multiple semantic functions:
- Disjunctive OR: "A or B" (either acceptable)
- Exhaustive listing: "including A or B" (min/max interpretation)

### Pattern 4: Quantifier Scope

"이하" (or less) can scope over:
- Single term: "A 이하" = "≤A"
- Compound term: "A 또는 B 이하" = ambiguous!

## 3. Manual Implementation Patterns

Analyzing the manual GT implementations reveals:

**Design Inconsistencies**:
- Rule 4.1.4.1 (1): Uses `float` as boolean flag - unusual pattern
- Rule 4.1.4.1 (1): Returns different variable names based on branch
- Rule 4.1.4.2 (1): Implements validation + pass-through pattern

**Subjective Choices**:
- Scope decisions (implement full text vs. core requirement)
- Workflow decisions (validation vs. calculation)
- Safety decisions (permissive vs. conservative logic)

**Key Finding**: **Manual implementations are not "ground truth"** - they represent **one possible interpretation** with design trade-offs.

## 4. LLM Interpretation Patterns

The LLM consistently demonstrates:

**Literalism**:
- Implements ALL sentences in Korean text
- Takes phrases like "산정한다" (shall calculate) as functional requirements
- Literal reading of formulas and constraints

**Type Safety**:
- Prefers string enums over numeric flags
- Consistent parameter naming
- Cleaner output variable patterns

**Mathematical Consistency**:
- Conservative interpretation of ambiguous constraints (min/max)
- Fail-safe approach when multiple readings exist

**Key Finding**: **LLM interpretations are often MORE defensible** from literal text reading and engineering safety perspective.

## 5. Validation Methodology Implications

**Parameter Count as Validation Criterion**:
- Assumes manual implementation has "correct" parameter count
- But parameter count depends on INTERPRETATION of rule scope
- **Limitation**: Cannot distinguish interpretation differences from errors

**Output Comparison as Validation Criterion**:
- Assumes manual logic is "correct"
- But logic choices (OR vs. AND) reflect subjective safety philosophy
- **Limitation**: Fails on legitimate alternative interpretations

**Recommendation**: Validation should distinguish:
1. **Computational errors** (bugs in implementation)
2. **Interpretation differences** (ambiguous specification)

## 6. Implications for Automated Code Generation

**Research Findings**:

1. **Natural language specifications contain inherent ambiguities** that experts resolve through subjective interpretation

2. **"Ground truth" implementations are not objective** - they represent interpretive choices, not absolute correctness

3. **LLM literal interpretations can be MORE correct** than human interpretations that make implicit assumptions

4. **Validation must account for legitimate interpretation variance** - not all "failures" are errors

**For Building Code Automation**:

These ambiguities suggest:
- Building codes need **formal disambiguation** (e.g., UML diagrams, pseudocode)
- Code validation should allow **interpretation variance** within safety bounds
- Some "LLM errors" are actually **code specification defects**

---

# Conclusion

## Key Takeaway for Research Paper

These three case studies provide **empirical evidence** that:

1. **Semantic ambiguity is pervasive** in Korean building code specifications
2. **Expert manual implementations reflect subjective choices**, not objective ground truth
3. **LLM interpretations are often equally or more defensible** than manual implementations
4. **Traditional validation metrics** (parameter count, output matching) may penalize valid alternative interpretations

## Recommendations for KDS Code Specification

**Short-term**:
- Add discourse markers to distinguish requirements from context
- Use explicit formulas: "X = Y × 0.25" instead of "최대 1/4까지"
- Disambiguate logical connectives: "A 또는 B 중 작은 값" vs. "A 또는 B 중 하나"

**Long-term**:
- Develop formal specification language for Korean building codes
- Include pseudocode or flowcharts for complex rules
- Standardize parameter naming and calculation workflows

## Research Contributions

These case studies demonstrate:

1. **Limitations of manual GT**: Manual implementations are interpretive, not absolute
2. **LLM strengths**: Literal interpretation can be more defensible than human assumptions
3. **Evaluation challenges**: Need metrics that distinguish errors from interpretation variance

**Novel insight**: In natural language to code translation, "failures" may reveal **specification ambiguities** rather than model deficiencies.

---

## Case Study Summary Table

| Rule | Ambiguity Type | Manual Choice | LLM Choice | Which is "More Correct"? |
|------|----------------|---------------|------------|-------------------------|
| **4.1.4.1 (1)** | Scope | Sentence 1 only (stress) | Both sentences (stress + load) | **LLM** - literal interpretation, more useful output |
| **4.1.4.2 (1)** | Workflow | Validation of existing value | Calculation of new value | **Tie** - both workflows valid for different use cases |
| **4.1.4.3 (1) ②** | Logic | Permissive OR (either) | Conservative AND (min) | **LLM** - more conservative/safer interpretation |

**Overall**: In 2 out of 3 cases, the LLM interpretation is **equally or more defensible** than the manual implementation.

---

## Data for Paper

**Quantitative Metrics**:
- 3 validation "failures" analyzed
- 100% traced to semantic ambiguity, NOT computational errors
- 2/3 cases: LLM interpretation arguably superior
- 1/3 cases: Both interpretations equally valid

**Qualitative Findings**:
- Manual implementations show design inconsistencies (float-as-boolean, variable naming)
- LLM shows consistent literal interpretation strategy
- Korean building code text lacks formal disambiguation mechanisms

**Research Impact**:
- Challenges assumption that expert manual implementations are "ground truth"
- Demonstrates need for specification quality metrics
- Suggests evaluation frameworks should account for legitimate interpretation variance

---

## Future Work

1. **Expand case study corpus**: Analyze more "failed" validations across different code categories
2. **Expert adjudication**: Have multiple structural engineers independently implement ambiguous rules
3. **Specification quality metrics**: Develop measures of linguistic ambiguity in building codes
4. **Evaluation framework**: Design metrics that distinguish errors from interpretation differences
5. **Formal specification**: Develop semi-formal language for disambiguated building code representation

---

**Document Purpose**: This analysis provides research evidence that automated code generation evaluation must account for natural language ambiguity. Traditional "ground truth" validation may be inappropriate for specifications with inherent semantic variance.

**Recommended Citation Context**: "Case studies of Korean building code automation (Koo et al., 2025) revealed that validation 'failures' often represent legitimate interpretation differences rather than model errors, challenging conventional assumptions about ground truth in natural language to code translation."

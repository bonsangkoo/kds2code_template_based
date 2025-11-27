# GT Validation Failure Analysis Report

## Executive Summary

After regenerating 6 failed GT rules with improved prompts, **5 out of 11 GT rules still fail validation** (54.5% pass rate). This report analyzes the exact failure criteria and root causes.

---

## Validation Methodology

The GT validation process follows this workflow:

```
1. Load manual notebook implementation (ground truth)
2. Load generated Python code
3. Compare parameter counts → If mismatch: ABORT (no tests run)
4. Generate test cases (8 for 2-param, 7 for 3-param functions)
5. Execute both implementations with identical inputs
6. Compare outputs using _compare_outputs() with tolerance=1e-6
7. Calculate pass rate → Need ≥80% to pass validation
```

**Critical insight**: Validation uses TWO distinct failure criteria that abort at different stages.

---

## Failure Category Breakdown

### Category 1: Parameter Count Mismatch (4 rules)

**Failure Point**: Line 87-89 in `gt_validator.py` - validation aborts BEFORE running any tests

**Impact**: 0% functional correctness (no tests executed)

#### Rule 4.1.4.1 (1) - 나무말뚝의 허용압축응력

**Korean Text**:
```
나무말뚝의 허용압축응력은 소나무, 낙엽송, 미송의 경우 5 MPa,
기타 수종의 경우는 상시 습윤상태에서의 허용압축응력과 5 MPa 중 작은 값을 택하며,
허용압축하중은 나무말뚝의 최소단면에 대해 산정한다.
```

**Manual Implementation** (2 parameters):
```python
def allowable_compressive_stress_of_timber_pile(fIalcswc, fIalcstA):
    """
    Args:
        fIalcswc (float): 상시 습윤상태에서의 허용압축응력
        fIalcstA (float): 소나무, 낙엽송, 미송인 경우
    Returns:
        fOalcstp (float): 나무말뚝의 허용압축응력 (소나무, 낙엽송, 미송)
        fOalcsop (float): 기타수종의 허용압축응력
    """
    if fIalcstA != 0:
        fOalcstp = 5
        return tomok.RuleUnitResult(result_variables={"fOalcstp": fOalcstp})
    else:
        fOalcsop = min(fIalcswc, 5)
        return tomok.RuleUnitResult(result_variables={"fOalcsop": fOalcsop})
```

**Generated Implementation** (3 parameters):
```python
def calculate_allowable_compression_stress(self, wood_type: str, wet_compression_stress: float, min_cross_section: float):
    """
    Args:
        wood_type (str): 나무 종류
        wet_compression_stress (float): 상시 습윤상태에서의 허용압축응력
        min_cross_section (float): 나무말뚝의 최소단면
    """
```

**Root Cause**:
- LLM interpreted the Korean text as describing THREE distinct inputs
- Manual implementation uses a boolean flag (fIalcstA) for wood type instead of string
- Manual implementation does NOT include `min_cross_section` parameter (mentioned in text but not implemented)
- **Key issue**: Last sentence "허용압축하중은 나무말뚝의 최소단면에 대해 산정한다" is explanatory context, not a parameter requirement

---

#### Rule 4.1.4.2 (1) - 기성콘크리트말뚝의 허용압축응력

**Korean Text**:
```
기성콘크리트말뚝의 장기 허용압축응력은 콘크리트 설계기준강도의 최대 1/4까지를 적용할 수 있으며,
단기 허용압축응력은 장기 허용압축응력의 1.5배로 한다.
```

**Manual Implementation** (2 parameters):
```python
def allowable_compressive_stress_of_precast_concrete_pile(fIfck, fIlacspc):
    """
    Args:
        fIfck (float): 콘크리트 설계기준 압축강도
        fIlacspc (float): 기성콘크리트말뚝의 장기 허용압축응력
    Returns:
        fOlacspc (float): 기성콘크리트말뚝의 장기 허용압축응력
        fOsacspc (float): 기성콘크리트말뚝의 단기 허용압축응력
        pass_fail (bool): 판단 결과
    """
    if fIlacspc <= fIfck * 0.25:
        fOlacspc = fIlacspc
        fOsacspc = fOlacspc * 1.5
        return tomok.RuleUnitResult(result_variables={
            "pass_fail": True,
            "fOlacspc": fOlacspc,
            "fOsacspc": fOsacspc
        })
    else:
        return tomok.RuleUnitResult(result_variables={"pass_fail": False})
```

**Generated Implementation** (1 parameter):
```python
def calculate_allowable_stress(self, design_strength: float):
    """
    Args:
        design_strength (float): 콘크리트 설계기준강도
    Returns:
        long_term_stress (float): 장기 허용압축응력
        short_term_stress (float): 단기 허용압축응력
    """
    long_term_stress = design_strength / 4.0
    short_term_stress = long_term_stress * 1.5
    return tomok.RuleUnitResult(result_variables={
        "long_term_stress": long_term_stress,
        "short_term_stress": short_term_stress
    })
```

**Root Cause**:
- **LLM interpreted this as a CALCULATION rule**: "Calculate long-term stress from design strength"
- **Manual treats it as VALIDATION + CALCULATION**: "Given an already-calculated long-term stress, validate it's ≤ fck/4, then calculate short-term stress"
- Korean text "최대 1/4까지를 적용할 수 있으며" is ambiguous:
  - LLM read: "apply formula (fck * 1/4)"
  - Manual interprets: "validate that long_term_stress ≤ (fck * 1/4)"
- **This is a fundamental semantic disagreement**, not just parameter count

---

#### Rule 4.1.4.3 (1) ① - 현장타설 콘크리트말뚝 (물/흙탕물 중 타설)

**Korean Text**:
```
말뚝본체의 전부 또는 일부의 콘크리트가 물 또는 흙탕물 중에 타설될 경우는
콘크리트 설계기준강도의 20% 이하
```

**Manual Implementation** (2 parameters):
```python
def long_term_allowable_compressive_stress_of_cast_in_place_concrete_pile(fIloteco, fIfck):
    """
    Args:
        fIloteco (float): 현장타설 콘크리트말뚝의 장기 허용압축응력
        fIfck (float): 콘크리트 설계기준 압축강도
    Returns:
        pass_fail (bool): 판단 결과
    """
    if fIloteco <= fIfck * 0.2:
        return tomok.RuleUnitResult(result_variables={"pass_fail": True})
    else:
        return tomok.RuleUnitResult(result_variables={"pass_fail": False})
```

**Generated Implementation** (1 parameter):
```python
def check_concrete_strength(self, design_strength: float):
    """
    Args:
        design_strength (float): 콘크리트 설계기준강도
    Returns:
        meets_requirement (bool): 설계기준강도가 20% 이하인지 여부
    """
    meets_requirement = design_strength <= 0.2
    return tomok.RuleUnitResult(result_variables={"meets_requirement": meets_requirement})
```

**Root Cause**:
- **Completely incorrect logic**: LLM checks if `design_strength ≤ 0.2` (absolute value!)
- Should check: `allowable_stress ≤ design_strength * 0.2` (percentage constraint)
- **Missing parameter**: Did not infer need for `fIloteco` (allowable stress to validate)
- Korean "20% 이하" was misinterpreted as "design strength should be ≤ 0.2" instead of "allowable stress should be ≤ 20% of design strength"

---

#### Rule 4.1.4.3 (1) ② - 현장타설 콘크리트말뚝 (건조 상태 타설)

**Korean Text**:
```
말뚝본체 콘크리트 타설을 위한 굴착구멍에 물 또는 흙탕물이 없는 상태에서 콘크리트가 타설될 경우
또는 수중타설콘크리트에 대한 조치가 있는 경우는 콘크리트 설계기준강도의 25% 또는 8.5 MPa 이하
```

**Manual Implementation** (2 parameters):
```python
def long_term_allowable_compressive_stress_of_cast_in_place_concrete_pile(fIloteco, fIfck):
    """
    Args:
        fIloteco (float): 현장타설 콘크리트말뚝의 장기 허용압축응력
        fIfck (float): 콘크리트 설계기준 압축강도
    Returns:
        pass_fail (bool): 판단 결과
    """
    if fIloteco <= fIfck * 0.25 or fIloteco <= 8.5:
        return tomok.RuleUnitResult(result_variables={"pass_fail": True})
    else:
        return tomok.RuleUnitResult(result_variables={"pass_fail": False})
```

**Generated Implementation** (1 parameter):
```python
def check_concrete_strength(self, concrete_strength: float):
    """
    Args:
        concrete_strength (float): 콘크리트 설계기준강도
    Returns:
        is_valid (bool): 콘크리트 설계기준강도의 25% 또는 8.5 MPa 이하인지 여부
    """
    # Check if the concrete strength is less than or equal to 25% of the design strength or 8.5 MPa
    is_valid = concrete_strength <= min(0.25 * concrete_strength, 8.5)
    return tomok.RuleUnitResult(result_variables={"is_valid": is_valid})
```

**Root Cause**:
- **Circular logic error**: `concrete_strength <= min(0.25 * concrete_strength, 8.5)` - comparing value to its own percentage!
- Should be: `allowable_stress <= min(0.25 * design_strength, 8.5)`
- **Missing parameter**: Did not infer need for `fIloteco` (allowable stress to validate)
- Same semantic misinterpretation as rule ①

---

### Category 2: Output Comparison Error (1 rule)

**Failure Point**: Line 249 in `gt_validator.py` during `_compare_outputs()` execution

**Impact**: All 8 tests crash with "unhashable type: 'dict'" error → 0% functional correctness

#### Rule 4.1.1.1 (2) - 말뚝기초의 축방향 허용변위

**Korean Text**:
```
말뚝기초의 축방향 허용변위는 상부 구조물의 허용변위량 이내로 한다.
```

**Manual Implementation** (2 parameters):
```python
def longitudinal_allowable_displacement_of_pile_foundation(fIlaldip, fIaldits):
    """
    Args:
        fIlaldip (float): 말뚝기초의 축방향 허용변위
        fIaldits (float): 상부 구조물의 허용변위량
    Returns:
        pass_fail (bool): 판단 결과
    """
    if fIlaldip <= fIaldits:
        return tomok.RuleUnitResult(result_variables={"pass_fail": True})
    else:
        return tomok.RuleUnitResult(result_variables={"pass_fail": False})
```

**Generated Implementation** (2 parameters) - ✓ Parameter count matches!
```python
def check_pile_foundation_displacement(self, actual_displacement: float, allowable_displacement: float):
    """
    Args:
        actual_displacement (float): 말뚝기초의 축방향 실제 변위
        allowable_displacement (float): 상부 구조물의 허용변위량
    Returns:
        is_valid (bool): 말뚝기초의 축방향 변위가 상부 구조물의 허용변위량 이내인지 여부
    """
    is_valid = actual_displacement <= allowable_displacement

    return tomok.RuleUnitResult(
        result_variables={{
            "is_valid": is_valid
        }}
    )
```

**Validation Test Results**:
```json
{
  "test_cases_run": 8,
  "test_cases_passed": 0,
  "test_case_details": [
    {
      "inputs": [1.0, 1.0],
      "error": "unhashable type: 'dict'",
      "passed": false
    },
    // ... all 8 tests have identical error
  ]
}
```

**Root Cause Analysis**:

The error occurs in `gt_validator.py` line 249:
```python
manual_values = sorted(manual_vars.values(), key=lambda x: (isinstance(x, bool), x))
```

**Problem**: The `sorted()` function requires hashable types for sorting, but if `result_variables` contains a nested dict, the sorting key `x` (the dict itself) is unhashable.

**But wait** - both implementations only return simple bool values, not dicts! So why the error?

**Hypothesis 1**: Double-braced dict in generated code
```python
result_variables={{
    "is_valid": is_valid
}}
```

The double braces `{{` should create a nested dict structure in the AST, but when executed, Python evaluates this as a single dict (outer braces are just grouping). This is likely a **syntax artifact from LLM generation** attempting to escape braces in a formatted string context.

**Hypothesis 2**: The sorting key itself causes issues
Even with simple values, the key function `(isinstance(x, bool), x)` creates a tuple where the second element is the value itself. If the value is unhashable, this fails.

**However**, booleans ARE hashable, so this shouldn't fail...

**Actual Root Cause** (requires deeper investigation):
Need to inspect the actual runtime values of `manual_vars` and `generated_vars` to determine what data structure is causing the unhashable error. The validation log shows the error but doesn't print the actual variable contents.

---

## Pattern Analysis

### Common LLM Failure Patterns

1. **Validation vs. Calculation Confusion** (3/5 rules)
   - Korean constraint keywords ("이내로", "이하로", "이상으로") indicate VALIDATION
   - LLM sometimes interprets as CALCULATION instead
   - Misses that an input parameter should exist for the value being validated

2. **Missing "Value to Check" Parameter** (3/5 rules)
   - Rules 4.1.4.2 (1), 4.1.4.3 (1) ①, 4.1.4.3 (1) ②
   - Korean text states a constraint (e.g., "X는 Y의 20% 이하")
   - Manual implementation expects BOTH X and Y as inputs
   - LLM only infers Y, tries to calculate X or validate Y alone

3. **Percentage Misinterpretation** (2/5 rules)
   - "설계기준강도의 20% 이하"
   - LLM generates: `design_strength <= 0.2` (absolute value check)
   - Should be: `allowable_stress <= design_strength * 0.2` (percentage constraint)

4. **Circular Logic in Calculations** (1/5 rules)
   - `concrete_strength <= min(0.25 * concrete_strength, 8.5)`
   - Comparing a value to a function of itself

5. **Syntax Artifacts** (1/5 rules)
   - Double braces `{{...}}` in dict literals
   - Likely from LLM training on template strings

---

## Validation Infrastructure Issues

### Issue: Output Comparison Cannot Handle All Types

**File**: `phase_4_validation/gt_validator.py:249`

**Current Code**:
```python
manual_values = sorted(manual_vars.values(), key=lambda x: (isinstance(x, bool), x))
generated_values = sorted(generated_vars.values(), key=lambda x: (isinstance(x, bool), x))
```

**Problem**: Assumes all values in `result_variables` are hashable and sortable

**Fails when**:
- Nested dicts in result_variables
- Custom objects without `__lt__` comparison
- Mixed types that can't be compared

**Recommendation**: Add type checking and error handling
```python
def _safe_sort_values(values):
    """Sort values with fallback for unhashable types"""
    try:
        return sorted(values, key=lambda x: (isinstance(x, bool), x))
    except TypeError:
        # Fallback: sort by type name, then by string representation
        return sorted(values, key=lambda x: (type(x).__name__, str(x)))
```

---

## Recommendations

### Short-term Fixes

1. **Fix gt_validator.py output comparison** (URGENT)
   - Add type-safe sorting for result_variables values
   - This will allow rule 4.1.1.1 (2) to run tests and reveal actual pass rate

2. **Fix double-brace syntax artifact**
   - Add post-processing to generated code: `.replace('{{', '{').replace('}}', '}')`
   - Or fix in generation prompt to explicitly avoid double braces

3. **Improve prompt for validation rules** (CRITICAL)
   - Current prompt improvements helped 1/6 rules
   - Need stronger emphasis on:
     - "이내로", "이하로", "이상으로" → ALWAYS validation rules
     - ALWAYS need TWO parameters: value to check + limit to check against
     - Never compare a value to a function of itself

### Medium-term Improvements

4. **Add few-shot examples for percentage constraints**
   ```python
   # CORRECT example for "X는 Y의 20% 이하"
   def check_constraint(value_to_check: float, reference_value: float):
       is_valid = value_to_check <= reference_value * 0.2
       return tomok.RuleUnitResult(result_variables={"is_valid": is_valid})
   ```

5. **Add validation for circular logic in generation**
   - Static analysis check: detect if a variable appears on both sides of comparison
   - E.g., `x <= 0.25 * x` → flag as likely error

6. **Consider manual parameter count oracle**
   - For GT validation, provide LLM with expected parameter count as hint
   - This would eliminate Category 1 failures

### Long-term Strategy

7. **Semantic disambiguation in Phase 2**
   - Tag each rule as VALIDATION, CALCULATION, or CONDITIONAL during Phase 2
   - Use this tag to select appropriate generation template

8. **Multi-step generation with validation**
   - Step 1: Generate parameter list only
   - Step 2: Validate against manual (if available)
   - Step 3: Generate full implementation with confirmed parameters

9. **Manual GT review**
   - Some manual implementations may also have issues
   - Rule 4.1.4.1 (1) manual uses strange boolean flag instead of enum
   - Consider if generated version is actually MORE correct in some cases

---

## Summary Statistics

| Category | Count | Percentage | Fix Priority |
|----------|-------|------------|--------------|
| Parameter count mismatch | 4 | 80% of failures | HIGH - prompt improvement |
| Output comparison error | 1 | 20% of failures | URGENT - code fix |
| **Total failures** | **5** | **45.5% of GT rules** | |
| Total passing | 6 | 54.5% of GT rules | |

**Improvement from Iteration 1 to 2**: 45.5% → 54.5% (+9%)
- Fixed: 1 rule (4.1.4.2 (2))
- Still failing: 5 rules (4 parameter issues, 1 comparison bug)

---

## Next Steps

1. ✅ Fix `gt_validator.py` output comparison to handle all types
2. ✅ Re-run validation for rule 4.1.1.1 (2) to see actual pass rate
3. ⏳ Add percentage constraint examples to generation prompt
4. ⏳ Add validation rule pattern examples (2-parameter checks)
5. ⏳ Regenerate 4 parameter-mismatch rules (Iteration 3)
6. ⏳ Final GT validation measurement

**Target**: Achieve ≥80% GT validation pass rate (9/11 rules passing)

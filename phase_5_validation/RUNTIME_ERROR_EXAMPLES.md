# Runtime Error Examples - Real Cases

**What are runtime errors?** Code that has valid Python syntax and structure but crashes or fails **when you try to run it** with actual inputs.

---

## Example 1: Type Mismatch (bool expected, float given)

**File**: `generated_KDS_4_1_1_2__1__2_다.py`

**The Code** (lines 13-36):
```python
@tomok.rule_method
def calculate_allowable_compression_load(self, corrosion_risk: bool, steel_pile_load: float):
    '''지하수에 의해 부식이 우려되는 경우에는 강재 부식 방지공을 검토하고...'''
    assert isinstance(corrosion_risk, bool)  # ← Expects bool
    assert isinstance(steel_pile_load, float)

    if corrosion_risk:  # ← Tries to use as boolean
        allowable_compression_load = steel_pile_load * 0.8
    else:
        allowable_compression_load = steel_pile_load

    return tomok.RuleUnitResult(...)
```

**What Happens**:
- Smoke test calls: `calculate_allowable_compression_load(1.0, 1.0)`  # Both floats
- Expected: `calculate_allowable_compression_load(True, 1.0)`  # First should be bool
- **Error**: `AssertionError` on line 23 - `assert isinstance(corrosion_risk, bool)` fails because `1.0` is not a bool

**Why It Fails**: The dummy input generator doesn't know this parameter should be boolean, so it passes `1.0` instead of `True/False`.

---

## Example 2: Type Mismatch (list expected, float given)

**File**: `generated_KDS_4_1_3_1__1.py`

**The Code** (lines 13-38):
```python
@tomok.rule_method
def calculate_spring_constant(self, load_settlement_curve: list, soil_test_result: float, field_test_result: float):
    '''외말뚝의 축방향 스프링정수는 압축재하시험을 통한 하중-침하량 곡선으로부터 결정...'''
    assert isinstance(load_settlement_curve, list)  # ← Expects list
    assert isinstance(soil_test_result, float)
    assert isinstance(field_test_result, float)

    # Try to compute using list
    spring_constant = (sum(load_settlement_curve) / len(load_settlement_curve)) + ...

    return tomok.RuleUnitResult(...)
```

**What Happens**:
- Smoke test calls: `calculate_spring_constant(1.0, 1.0, 1.0)`  # All floats
- Expected: `calculate_spring_constant([1.0, 2.0, 3.0], 1.0, 1.0)`  # First should be list
- **Error**: `AssertionError` - `assert isinstance(load_settlement_curve, list)` fails

**Why It Fails**: The parameter needs a list of values (load-settlement curve data), but dummy input gives a single float.

---

## Example 3: Undefined Attribute

**File**: `generated_KDS_4_1_1_4__1__2_다.py` (line 26)

**The Code**:
```python
class KDS_4_1_1_4__1__2_다(tomok.RuleUnit):
    priority = 1
    # ... metadata ...
    # ⚠️ NOTICE: No safe_stress_limit defined!

    @tomok.rule_method
    def evaluate_pile_foundation(self, stress: float):
        '''말뚝과 확대기초의 결합부에 생기는 모든 응력들에 대해 안전하도록...'''
        assert isinstance(stress, float)

        # Try to use self.safe_stress_limit
        safe_design = stress <= self.safe_stress_limit  # ← ERROR: This doesn't exist!

        return tomok.RuleUnitResult(
            result_variables={"safe_design": safe_design}
        )
```

**What Happens**:
- Method tries to access `self.safe_stress_limit`
- But this attribute was never defined in the class
- **Error**: `AttributeError: 'KDS_4_1_1_4__1__2_다' object has no attribute 'safe_stress_limit'`

**Why It Fails**: LLM generated code that references a constant without defining it. Should have been:
```python
class KDS_4_1_1_4__1__2_다(tomok.RuleUnit):
    safe_stress_limit = 150.0  # ← Should define this!

    @tomok.rule_method
    def evaluate_pile_foundation(self, stress: float):
        ...
```

---

## Example 4: Undefined Variable (Placeholder Not Replaced)

**File**: `generated_KDS_4_1_1_5__3.py`

**The Code**:
```python
@tomok.rule_method
def estimate_compressive_support(self, soil_type: str, pile_diameter: float):
    '''지반조건, 말뚝의 제원 등의 함수로 추정할 수 있다'''
    assert isinstance(soil_type, str)
    assert isinstance(pile_diameter, float)

    # Try to calculate
    compressive_support = function_of(soil_type, pile_diameter)  # ← ERROR: What is function_of?

    return tomok.RuleUnitResult(...)
```

**What Happens**:
- Code tries to call `function_of()`
- But `function_of` was never defined - it's a placeholder!
- **Error**: `NameError: name 'function_of' is not defined`

**Why It Fails**: LLM didn't know the actual formula, so it left a placeholder. The Korean text says "can be estimated as a function of..." but doesn't give the formula.

---

## Example 5: Validation Rule Type Mismatch

**File**: `generated_KDS_4_1_1_3__5.py`

**The Code**:
```python
@tomok.rule_method
def determine_pile_support(self, test_pile_result: bool, design_depth: float,
                           pile_length: float, construction_method: str):
    '''말뚝의 지지력은 시공의 영향이 크므로 본말뚝 시공 전에 시험시공말뚝을 설치하고...'''
    assert isinstance(test_pile_result, bool)  # ← Expects bool
    assert isinstance(design_depth, float)
    assert isinstance(pile_length, float)
    assert isinstance(construction_method, str)  # ← Expects string

    is_valid = test_pile_result
    return tomok.RuleUnitResult(...)
```

**What Happens**:
- Smoke test calls: `determine_pile_support(1.0, 1.0, 1.0, "test")`
- First parameter is `1.0` (float) but should be `True/False` (bool)
- **Error**: `AssertionError` - `isinstance(test_pile_result, bool)` fails

**Why It Fails**: Same as Example 1 - dummy input doesn't generate booleans.

---

## Summary of Runtime Error Types

| Error Type | Count | Example | Root Cause |
|------------|-------|---------|------------|
| **Type assertion failures** | ~10 | `assert isinstance(x, bool)` fails | Dummy inputs don't match expected types (bool, list, etc.) |
| **Undefined attributes** | 1 | `self.safe_stress_limit` not found | LLM references constant without defining it |
| **Undefined variables** | 1 | `function_of()` not defined | LLM left placeholder for unknown formula |
| **Other logic errors** | ~5 | Various | Complex conditional logic, missing calculations |

---

## Key Insight

**Runtime errors are NOT syntax errors!**

✅ **Syntax errors** = Python can't even parse the code
❌ **Runtime errors** = Python parses the code fine, but it crashes when you run it

All these files have:
- ✅ Valid Python syntax (100%)
- ✅ Proper TOMOK structure (100%)
- ✅ Can be imported (100%)
- ✅ Can be instantiated (100%)
- ❌ **Crash during execution** (27% fail here)

---

## Why These Are Hard to Fix

1. **Type mismatches**: Need smarter dummy input generation that respects type hints
2. **Undefined attributes**: Need prompt examples showing how to define class constants
3. **Placeholders**: Need static analysis to detect and regenerate
4. **Logic errors**: Need individual analysis and targeted fixes

**Bottom line**: Syntax is solved. **Logic is the challenge!**

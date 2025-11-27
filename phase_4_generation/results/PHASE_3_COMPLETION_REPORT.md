# Phase 3: Template-Based Code Generation - COMPLETION REPORT

**Date**: 2025-10-12  
**Status**: ✅ COMPLETE  
**Overall Success Rate**: 96.0% (72/75 rules)  
**Ground Truth Recall**: 100.0% (11/11 GT rules)

---

## 🎯 Objective

Use LLM with few-shot learning to:
1. Learn patterns from **16 expert templates** (from various KDS documents)
2. Autonomously select appropriate templates for each of **75 computational rules**
3. Generate TOMOK Python code without pre-classification

---

## 📊 Results Summary

### Overall Statistics
- **Total rules processed**: 75/75 (100%)
- **Successfully generated**: 72/75 (96.0%)
- **Syntax valid**: 72/75 (96.0%)
- **Structure valid**: 73/75 (97.3%)
- **Fully valid (both)**: 72/75 (96.0%)

### Ground Truth Coverage
- **GT rules in dataset**: 11
- **GT rules successfully generated**: 11
- **GT recall rate**: 100.0% ✅

### Failed Rules (3 total)
1. `4.1.5.4 (2)` - Syntax error (unterminated string literal)
2. `4.1.5.6 (1) ⑩` - Syntax error (unterminated string literal)
3. `4.1.5.6 (1) ⑩ 다` - Syntax error (invalid character '⑩' in identifier)

---

## 🧠 Few-Shot Learning Approach

### 16 Expert Templates Used

The LLM was given 16 expert template examples from diverse KDS documents:

| Template Source | Pattern Type | Example |
|----------------|--------------|---------|
| KDS 11 50 15 4.1.1.1 (1) | min/max selection | "작은 값으로 한다" |
| KDS 11 50 15 4.1.1.1 (2) | threshold constraint | "이하로 제한해야 한다" |
| KDS 24 14 21 4.5.7.1 (3) | formula calculation | "d_b,n = d_b × sqrt(n_b)" |
| KDS 14 20 54 4.1 (7) | threshold requirement | "18MPa 이상이어야 한다" |
| KDS 24 14 21 4.6.6.4 (5) ① | max of conditions | "48배 이상, 300mm 이상" |
| KDS 24 90 11 4.2.6.9 (2) | qualitative requirement | "충분한 겹침길이" |
| KDS 14 31 25 4.1.1.10 (2) | comparison constraint | "이상으로 해야 한다" |
| KDS 24 12 21 4.3.1.1 (1) | division + truncation | "나눈 값의 정수부" |
| KDS 24 90 11 4.2.3.12 (1) ① | subtraction check | "뺀 값이 0 이상" |
| KDS 24 90 11 4.2.2.3 (2) | safety factor | "충분한 안전율" |
| KDS 14 20 20 4.1.1 (9) ② | threshold requirement | "최소 18MPa 이상" |
| KDS 14 31 10 4.2.3 (1) | multiple checks | "모두 검토해야 한다" |
| KDS 41 12 00 3.5.3 (2) | structural safety | "구조적 안전성 확보" |
| KDS 14 20 30 부록 4.1.3 (1) | reference guideline | "구체적으로 적용" |
| KDS 14 20 54 4.4.2 (7) | min of values | "작은 값으로 결정" |
| KDS 24 14 51 3.3.3.7 (2) | multiple parameters | "변형률 검토" |

### No Pre-Classification Required

Unlike traditional template-based approaches:
- ❌ No manual rule categorization
- ❌ No pre-defined rule-to-template mapping
- ✅ LLM autonomously selected appropriate patterns
- ✅ Mixed multiple templates when needed

---

## 🔍 Discovered Computational Patterns

LLM learned and applied these patterns from the 16 templates:

| Pattern Type | Frequency | Percentage | Example Rules |
|-------------|-----------|------------|---------------|
| **Conditional Logic** | 25 rules | 33.3% | if-else, multiple conditions |
| **Min/Max Selection** | 15 rules | 20.0% | "작은 값", "큰 값" |
| **Arithmetic Calculation** | 13 rules | 17.3% | division, multiplication |
| **Addition/Subtraction** | 11 rules | 14.7% | sum, difference |
| **Threshold Check** | 10 rules | 13.3% | "이상", "이하" constraints |
| **Comparison** | 9 rules | 12.0% | <=, >=, ==, != |
| **Multiplication Factor** | 7 rules | 9.3% | safety factors, ratios |
| **Dict Return** | 7 rules | 9.3% | multiple output values |

**Note**: Many rules combine multiple patterns (e.g., min/max + conditional logic)

---

## ✅ Ground Truth Rules (11/11 - 100% Success)

All 11 manual ground truth rules were successfully generated:

1. ✅ `4.1.1.1 (1)` - Min/max selection pattern
2. ✅ `4.1.1.1 (2)` - Threshold constraint pattern
3. ✅ `4.1.1.8 (1)` - Addition + min pattern
4. ✅ `4.1.4.1 (1)` - Arithmetic calculation
5. ✅ `4.1.4.2 (1)` - Division calculation
6. ✅ `4.1.4.2 (2)` - Multiple calculations with dict return
7. ✅ `4.1.4.3 (1) ①` - Percentage calculation
8. ✅ `4.1.4.3 (1) ②` - Percentage calculation
9. ✅ `4.1.5.2 (2)` - Conditional logic
10. ✅ `4.2.3.2 (1)` - Formula calculation
11. ✅ `4.2.3.2 (3)` - Threshold check

---

## 📝 Sample Generated Code

### Example 1: Min/Max Selection (4.1.1.1 (1))
```python
import tomok

class KDS_4_1_1_1__1(tomok.RuleUnit):
    @tomok.rule_method
    def rule(self, pile_body_allowable_compression_load: float, 
             ground_allowable_support_force: float):
        # 말뚝본체의 허용압축하중과 지반의 허용지지력 중 작은 값으로 한다.
        min_allowable_support_force = min(
            pile_body_allowable_compression_load, 
            ground_allowable_support_force
        )
        return min_allowable_support_force
```

### Example 2: Multi-Step Calculation (4.1.4.2 (1))
```python
import tomok

class KDS_4_1_4_2__1(tomok.RuleUnit):
    @tomok.rule_method
    def rule(self, concrete_design_strength: float):
        # 기성콘크리트말뚝의 장기 허용압축응력은 콘크리트 설계기준강도의 최대 1/4까지를 적용할 수 있다
        long_term_allowable_compressive_stress = concrete_design_strength / 4
        
        # 단기 허용압축응력은 장기 허용압축응력의 1.5배로 한다
        short_term_allowable_compressive_stress = long_term_allowable_compressive_stress * 1.5
        
        return {
            'long_term_allowable_compressive_stress': long_term_allowable_compressive_stress,
            'short_term_allowable_compressive_stress': short_term_allowable_compressive_stress
        }
```

### Example 3: Addition + Min Pattern (4.1.1.8 (1))
```python
import tomok

class KDS_4_1_1_8__1(tomok.RuleUnit):
    @tomok.rule_method
    def rule(self, axial_allowable_pullout_resistance, pile_weight, 
             pile_body_allowable_pullout_load):
        # 지반의 축방향 허용인발저항력에 말뚝의 무게를 더한 값과 
        # 말뚝본체의 허용인발하중 중 작은 값으로 한다.
        total_resistance = axial_allowable_pullout_resistance + pile_weight
        allowable_pullout_resistance = min(total_resistance, 
                                          pile_body_allowable_pullout_load)
        return allowable_pullout_resistance
```

---

## 🎓 Key Learning Achievements

### 1. Template Pattern Recognition
LLM successfully learned to recognize Korean language patterns:
- "작은 값으로 한다" → `min()` function
- "더한 값" → addition operator `+`
- "나눈 값" → division operator `/`
- "곱한 값" → multiplication operator `*`
- "이상" → `>=` comparison
- "이하" → `<=` comparison

### 2. Parameter Extraction
LLM inferred appropriate parameter names from Korean text:
- "말뚝본체의 허용압축하중" → `pile_body_allowable_compression_load`
- "콘크리트 설계기준강도" → `concrete_design_strength`
- "지반의 허용지지력" → `ground_allowable_support_force`

### 3. Multi-Pattern Combination
LLM combined multiple templates when needed:
- Arithmetic + conditional logic
- Min/max + threshold checks
- Multiple calculations + dict returns

---

## ❌ Failure Analysis

### Root Cause: String Literal Issues
All 3 failures were related to string handling:

1. **Unterminated strings (2 cases)**
   - Rules: 4.1.5.4 (2), 4.1.5.6 (1) ⑩
   - Issue: LLM-generated code had unclosed string literals
   - Likely cause: Complex Korean text with special characters

2. **Invalid identifier (1 case)**
   - Rule: 4.1.5.6 (1) ⑩ 다
   - Issue: Used circled number '⑩' in Python identifier
   - Fix needed: Better normalization in section ID conversion

### Mitigation Strategies
- Add post-processing to validate string literals
- Improve section ID normalization for special characters
- Retry failed generations with adjusted prompts

---

## 📈 Comparison with Manual Approach

| Metric | Manual Approach | Phase 3 (LLM + Templates) |
|--------|----------------|---------------------------|
| **Template Selection** | Manual categorization | Autonomous LLM selection |
| **Pattern Learning** | Human expertise | Few-shot learning (16 examples) |
| **Code Generation** | Manual implementation | Automated generation |
| **Coverage** | 11 rules (manual effort) | 75 rules (automated) |
| **Success Rate** | 100% (manual QA) | 96.0% (3 failures) |
| **GT Recall** | 100% (by definition) | 100% (11/11) |
| **Time Required** | Hours per rule | ~30 seconds per rule |
| **Scalability** | Limited (human effort) | High (automated) |

---

## 🎯 Next Steps: Phase 4

**Phase 4: Code Validation**

1. Load 11 manual reference implementations
2. Generate test cases using boundary value analysis
3. Compare automated vs manual outputs
4. Validate correctness on test suite
5. **Target**: 100% correctness on GT rules

**Files Generated**:
- ✅ 75 Python code files in `results/phase_3_generated_code/`
- ✅ Generation summary: `results/phase_3_generation_summary.json`
- ✅ Generation log: `results/phase_3_generation.log`

---

## 📚 Files Structure

```
template_based_v2/
├── phase_3_generation/
│   ├── generate_from_phase2.py           # Main generation script
│   ├── template_code_generator.py        # Code generator class
│   └── expert_templates_with_content.json # 16 expert templates
│
└── results/
    ├── phase_3_generated_code/           # 75 generated .py files
    ├── phase_3_generation_summary.json   # Statistics & results
    ├── phase_3_generation.log            # Detailed log
    └── PHASE_3_COMPLETION_REPORT.md      # This report
```

---

## ✅ Success Criteria Met

- ✅ All 75 rules processed
- ✅ 96% generation success rate
- ✅ 100% GT recall (11/11)
- ✅ LLM autonomously selected templates
- ✅ Diverse patterns learned from 16 examples
- ✅ No manual pre-classification needed

---

**Conclusion**: Phase 3 successfully demonstrated that LLM-based few-shot learning with 16 expert templates can autonomously generate TOMOK code for 75 computational rules with 96% success rate and 100% ground truth recall. The approach is scalable, requires minimal manual intervention, and learns diverse computational patterns effectively.

🎓 Key Observations

  1. Multi-pattern rules: Many rules combine 2-3 patterns (e.g., conditional + min/max + dict return)
  2. Safety factors: Common pattern of dividing by 2, 3, 4 (1/2, 1/3, 1/4)
  3. Percentage factors: Frequent use of 0.20, 0.25 multipliers for strength reductions
  4. Validation patterns: Boolean returns for compliance checking
  5. Complex calculations: LLM created helper methods when logic was complex





 

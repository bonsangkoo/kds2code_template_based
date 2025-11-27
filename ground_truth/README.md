# Ground Truth: 11 Manual Rules from KDS 11 50 15

This directory contains the 11 manually identified quantitative rules from KDS 11 50 15 (깊은기초 설계기준).

## Purpose

These manual rules serve as **ground truth** for validating the template_based_v2 pipeline:

1. **Extraction Validation**: Verify 100% GT recall (all 11 rules extracted)
2. **Code Generation Validation**: Compare automated vs manual implementations
3. **Paper Thesis**: Demonstrate automated approach superiority over manual

## Structure

```
ground_truth/
├── KDS_11_50_15_manual_11_rules.json          # Rule metadata and descriptions
├── KDS_11_50_15_manual_notebooks/             # Original 11 manual rule notebooks
│   ├── KDS115015_04010101_01.ipynb
│   ├── KDS115015_04010101_02.ipynb
│   ├── KDS115015_04010108_01.ipynb
│   ├── KDS115015_04010401_01.ipynb
│   ├── KDS115015_04010402_01.ipynb
│   ├── KDS115015_04010402_02.ipynb
│   ├── KDS115015_04010403_01_01.ipynb
│   ├── KDS115015_04010403_01_02.ipynb
│   ├── KDS115015_04010502_02.ipynb
│   ├── KDS115015_04020302_01.ipynb
│   └── KDS115015_04020302_03.ipynb
└── KDS_11_50_15_manual_implementations/        # Manual Python implementations
    ├── rule_01_4.1.1.1_1.py                   # Rule 1: Pile axial bearing capacity
    ├── rule_02_4.1.1.1_2.py                   # Rule 2: Safety factors
    ├── rule_03_4.1.1.2_1.py                   # Rule 3: Lateral bearing capacity
    ├── rule_04_4.1.1.2_2.py                   # Rule 4: Displacement limits
    ├── rule_05_4.1.2.1_1.py                   # Rule 5: Settlement calculation
    ├── rule_06_4.1.2.1_2.py                   # Rule 6: Allowable settlement
    ├── rule_07_4.1.2.2_1.py                   # Rule 7: Displacement
    ├── rule_08_4.1.2.3_1.py                   # Rule 8: Group effects
    ├── rule_09_4.1.3.1_1.py                   # Rule 9: Structural design
    ├── rule_10_4.1.3.2_1.py                   # Rule 10: Material strength
    └── rule_11_4.1.4.1_1.py                   # Rule 11: Construction requirements
```

## The 11 Manual Rules

| Rule ID | Section ID | Title | Template Type |
|---------|------------|-------|---------------|
| rule_01 | 4.1.1.1 (1) | 말뚝 축방향 지지력 산정 - 일반 | threshold_check |
| rule_02 | 4.1.1.1 (2) | 말뚝 축방향 지지력 산정 - 안전율 | safety_factor |
| rule_03 | 4.1.1.2 (1) | 말뚝 수평 지지력 산정 - 일반 | threshold_check |
| rule_04 | 4.1.1.2 (2) | 말뚝 수평 지지력 산정 - 변위 제한 | min_max_constraint |
| rule_05 | 4.1.2.1 (1) | 말뚝 침하 산정 - 일반 | threshold_check |
| rule_06 | 4.1.2.1 (2) | 말뚝 침하 산정 - 허용침하량 | min_max_constraint |
| rule_07 | 4.1.2.2 (1) | 말뚝 변위 산정 | threshold_check |
| rule_08 | 4.1.2.3 (1) | 말뚝 군 효과 | ratio_calculation |
| rule_09 | 4.1.3.1 (1) | 말뚝 구조설계 - 일반 | threshold_check |
| rule_10 | 4.1.3.2 (1) | 말뚝 재료 강도 | min_max_constraint |
| rule_11 | 4.1.4.1 (1) | 말뚝 시공 요구사항 | threshold_check |

## Template Type Distribution

- **threshold_check**: 6 rules (55%)
- **min_max_constraint**: 3 rules (27%)
- **safety_factor**: 1 rule (9%)
- **ratio_calculation**: 1 rule (9%)

## Current Status

**⚠️ PLACEHOLDERS CREATED** - All files contain placeholder implementations marked as `TO BE IMPLEMENTED`.

### Next Steps:

1. **Extract actual rule text from PDF** using Phase 0 extraction
2. **Fill in `pdf_text` fields** in `KDS_11_50_15_manual_11_rules.json`
3. **Implement manual Python functions** in each rule file:
   - Parse rule requirements from PDF text
   - Define function parameters
   - Implement check logic
   - Create test cases

4. **Validate implementations**:
   - Test each manual implementation
   - Ensure test cases pass
   - Document assumptions

## Implementation Template

Each manual implementation file follows this structure:

```python
#!/usr/bin/env python3
"""
Manual Implementation: rule_XX
Section: X.X.X.X (X)
Title: Rule title

TO BE IMPLEMENTED WITH ACTUAL RULE FROM PDF
"""

# Rule metadata
SECTION_ID = "X.X.X.X (X)"
RULE_ID = "rule_XX"
TEMPLATE_TYPE = "template_type"


def check_rule(**kwargs) -> bool:
    """
    Check if rule is satisfied

    Args:
        **kwargs: Rule-specific parameters

    Returns:
        True if rule is satisfied, False otherwise
    """
    # TO BE IMPLEMENTED
    raise NotImplementedError("Manual implementation pending")


# Test cases for validation
TEST_CASES = [
    {
        "description": "Test case 1",
        "inputs": {},  # TO BE DEFINED
        "expected_output": True  # TO BE DEFINED
    },
]
```

## Usage in Validation Pipeline

### Phase 4: Code Validation

```python
from ground_truth.KDS_11_50_15_manual_implementations import rule_01_4_1_1_1_1

# Load manual implementation
manual_func = rule_01_4_1_1_1_1.check_rule
test_cases = rule_01_4_1_1_1_1.TEST_CASES

# Compare with automated implementation
for test in test_cases:
    manual_result = manual_func(**test['inputs'])
    automated_result = generated_function(**test['inputs'])

    assert manual_result == automated_result, \
        f"Mismatch for {test['description']}"
```

## Notes

- These are **fine-grained rules** extracted at lowest granularity level
- Manual implementations will be used for **100% code correctness validation**
- Automated extraction must achieve **100% GT recall (11/11 rules)**
- Any **discovered rules** beyond these 11 demonstrate superiority of automated approach

## References

- PDF Source: `/Users/bonsangkoo/My projects 2025/kds2code/전체 취합본/KDS_Ruleunit_취합본_250912/KDS 11 50 15/KDS 11 50 15_extracted.pdf`
- Configuration: `../config/kds_11_50_15_config.yaml`
- Implementation Plan: `../_notes/template_based_v2_implementation_plan.md`

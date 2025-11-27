#!/usr/bin/env python3
"""Manual test for KDS_4_1_1_4__4 to diagnose the issue."""

import sys
sys.path.insert(0, '/Users/bonsangkoo/My projects 2025/kds2code/template_based_v2/phase_4_generation/results/phase_3_generated_code')
sys.path.insert(0, '/Users/bonsangkoo/My projects 2025/kds2code/template_based_v2/phase_5_validation')

try:
    from generated_KDS_4_1_1_4__4 import KDS_4_1_1_4__4

    print("✅ Import successful")

    rule = KDS_4_1_1_4__4()
    print("✅ Instantiation successful")

    # Test with dummy inputs
    result = rule.calculate_minimum_test_quantity(100, 5)
    print(f"✅ Execution successful: {result}")
    print(f"   Result type: {type(result)}")
    print(f"   Result variables: {result.result_variables if hasattr(result, 'result_variables') else 'No result_variables'}")

except Exception as e:
    print(f"❌ Error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()

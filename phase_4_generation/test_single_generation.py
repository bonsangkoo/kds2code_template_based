#!/usr/bin/env python3
"""
Test Phase 3 code generation with a single GT rule
"""

import os
import json
from pathlib import Path
from generate_from_phase2 import Phase3CodeGenerator

def main():
    """Test with first GT rule: 4.1.1.1 (1)"""

    # Check for API key
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ Error: OPENAI_API_KEY not found")
        return

    # Initialize generator
    generator = Phase3CodeGenerator(api_key=api_key)

    # Find first GT rule
    gt_rule = None
    for rule in generator.computational_rules:
        if rule['section_id'] == '4.1.1.1 (1)':
            gt_rule = rule
            break

    if not gt_rule:
        print("❌ GT rule 4.1.1.1 (1) not found")
        return

    print(f"\n🧪 Testing code generation for GT rule:")
    print(f"   Section: {gt_rule['section_id']}")
    print(f"   Text: {gt_rule['full_text']}")

    # Generate code
    result = generator.generate_code(gt_rule)

    # Display result
    print(f"\n📊 Generation Result:")
    print(f"   Syntax valid:    {result['syntax_valid']}")
    print(f"   Structure valid: {result['structure_valid']}")

    if result['syntax_error']:
        print(f"   Syntax error:    {result['syntax_error']}")

    print(f"\n📄 Generated Code:")
    print("="*80)
    print(result['generated_code'])
    print("="*80)

    # Save to test directory
    test_dir = Path(__file__).parent.parent / 'results' / 'phase_3_test'
    test_dir.mkdir(parents=True, exist_ok=True)

    generator.save_generated_code(result, test_dir)

    print(f"\n✅ Test complete - code saved to {test_dir}")


if __name__ == "__main__":
    main()

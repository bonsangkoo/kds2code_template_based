#!/usr/bin/env python3
"""
Quick regeneration of just 11 GT rules for Phase 4 validation
"""

import os
from generate_from_phase2 import Phase3CodeGenerator

def main():
    # GT section IDs
    gt_section_ids = {
        '4.1.1.1 (1)', '4.1.1.1 (2)', '4.1.1.8 (1)', '4.1.4.1 (1)',
        '4.1.4.2 (1)', '4.1.4.2 (2)', '4.1.4.3 (1) ①', '4.1.4.3 (1) ②',
        '4.1.5.2 (2)', '4.2.3.2 (1)', '4.2.3.2 (3)'
    }

    print("="*80)
    print("REGENERATING 11 GT RULES ONLY")
    print("="*80)

    # Initialize generator
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ Error: OPENAI_API_KEY not found")
        return

    generator = Phase3CodeGenerator(api_key=api_key)

    # Filter to GT rules only
    gt_rules = [r for r in generator.computational_rules if r['section_id'] in gt_section_ids]

    print(f"\n📋 Found {len(gt_rules)} GT rules to regenerate\n")

    # Regenerate each
    from pathlib import Path
    output_dir = Path(__file__).parent / 'results' / 'phase_3_generated_code'

    for i, rule in enumerate(gt_rules, 1):
        print(f"[{i}/{len(gt_rules)}] Regenerating {rule['section_id']}...")

        result = generator.generate_code(rule)

        if result['generated_code']:
            generator.save_generated_code(result, output_dir)
        else:
            print(f"   ❌ Failed: {result.get('syntax_error')}")

    print("\n✅ GT regeneration complete!")


if __name__ == "__main__":
    main()

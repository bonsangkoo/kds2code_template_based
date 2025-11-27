#!/usr/bin/env python3
"""
Regenerate the 2 files with ⑩ character issue.

These files were generated before the normalization fix was applied.
Now that the normalization handles ①-⑩, we can regenerate them successfully.
"""

import sys
from pathlib import Path

# Add phase_4_generation to path
phase3_dir = Path(__file__).parent.parent / 'phase_4_generation'
sys.path.insert(0, str(phase3_dir))

from generate_from_phase2 import Phase3CodeGenerator

def main():
    """Regenerate the 2 files with ⑩ character"""

    print("="*80)
    print("REGENERATING 2 FILES WITH ⑩ CHARACTER ISSUE")
    print("="*80)

    # Files to regenerate
    broken_section_ids = [
        "4.1.5.6 (1) ⑩",
        "4.1.5.6 (1) ⑩ 다"
    ]

    # Setup paths
    base_dir = Path(__file__).parent.parent
    output_dir = base_dir / 'phase_4_generation' / 'results' / 'phase_3_generated_code'

    # Initialize generator
    generator = Phase3CodeGenerator()

    # Filter to only the 2 broken rules
    rules_to_regenerate = [
        rule for rule in generator.computational_rules
        if rule['section_id'] in broken_section_ids
    ]

    print(f"\n📋 Found {len(rules_to_regenerate)} rules to regenerate:")
    for rule in rules_to_regenerate:
        print(f"   - {rule['section_id']}")

    # Regenerate
    print("\n🔄 Regenerating...")
    successful = 0
    failed = 0

    for rule in rules_to_regenerate:
        section_id = rule['section_id']
        print(f"\n[{successful + failed + 1}/{len(rules_to_regenerate)}] Regenerating {section_id}...")

        try:
            # Generate code
            result = generator.generate_code(rule)

            # Save if successful
            if result['generated_code'] and result['syntax_valid'] and result['structure_valid']:
                generator.save_generated_code(result, output_dir)
                successful += 1
            else:
                failed += 1
                print(f"   ❌ Failed: syntax={result['syntax_valid']}, structure={result['structure_valid']}")
        except Exception as e:
            failed += 1
            print(f"   ❌ Error: {str(e)}")

    # Summary
    print("\n" + "="*80)
    print("✅ REGENERATION COMPLETE")
    print("="*80)
    print(f"   Successful: {successful}/{len(rules_to_regenerate)}")
    print(f"   Failed: {failed}/{len(rules_to_regenerate)}")

    return 0 if failed == 0 else 1

if __name__ == "__main__":
    sys.exit(main())

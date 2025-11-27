#!/usr/bin/env python3
"""
Regenerate 4 Failed GT Rules - Iteration 3

Uses updated prompt with percentage constraint examples to fix the 4 GT rules
that still fail with parameter count mismatches.
"""

import os
import json
from pathlib import Path
from generate_from_phase2 import Phase3CodeGenerator

# 4 failed GT rules with parameter count mismatches
FAILED_GT_RULES = {
    '4.1.4.1 (1)',      # Manual: 2 params, Generated: 3 params
    '4.1.4.2 (1)',      # Manual: 2 params, Generated: 1 param
    '4.1.4.3 (1) ①',    # Manual: 2 params, Generated: 1 param (percentage error)
    '4.1.4.3 (1) ②'     # Manual: 2 params, Generated: 1 param (circular logic)
}

def main():
    """Regenerate 4 failed GT rules with improved prompt"""

    print("="*80)
    print("REGENERATING 4 FAILED GT RULES - ITERATION 3")
    print("="*80)
    print("\nFailed rules to regenerate:")
    for rule_id in sorted(FAILED_GT_RULES):
        print(f"  - {rule_id}")

    # Check for API key
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("\n❌ Error: OPENAI_API_KEY not found")
        return

    # Initialize generator (with improved prompt including percentage examples)
    generator = Phase3CodeGenerator(api_key=api_key)

    # Filter to only failed GT rules
    failed_rules = [
        r for r in generator.computational_rules
        if r['section_id'] in FAILED_GT_RULES
    ]

    print(f"\n📋 Found {len(failed_rules)}/{len(FAILED_GT_RULES)} failed rules to regenerate")

    if len(failed_rules) != len(FAILED_GT_RULES):
        missing = FAILED_GT_RULES - {r['section_id'] for r in failed_rules}
        print(f"⚠️  Warning: Missing rules: {missing}")

    # Output directory (same as Phase 3)
    output_dir = Path(__file__).parent / 'results' / 'phase_3_generated_code'
    output_dir.mkdir(parents=True, exist_ok=True)

    # Regenerate each failed rule
    results = []
    for i, rule in enumerate(failed_rules, 1):
        print(f"\n[{i}/{len(failed_rules)}] Regenerating {rule['section_id']}...")
        print(f"   Korean text: {rule['full_text'][:80]}...")

        result = generator.generate_code(rule)
        results.append(result)

        if result['generated_code']:
            generator.save_generated_code(result, output_dir)
        else:
            print(f"   ❌ Failed: {result.get('syntax_error')}")

    # Calculate statistics
    total = len(results)
    syntax_valid = sum(1 for r in results if r['syntax_valid'])
    structure_valid = sum(1 for r in results if r['structure_valid'])
    fully_valid = sum(1 for r in results if r['syntax_valid'] and r['structure_valid'])

    # Summary
    print("\n" + "="*80)
    print("REGENERATION COMPLETE - ITERATION 3")
    print("="*80)
    print(f"\n📊 Results:")
    print(f"   Total regenerated:   {total}")
    print(f"   Syntax valid:        {syntax_valid}/{total} ({syntax_valid/total*100:.1f}%)")
    print(f"   Structure valid:     {structure_valid}/{total} ({structure_valid/total*100:.1f}%)")
    print(f"   Fully valid:         {fully_valid}/{total} ({fully_valid/total*100:.1f}%)")

    # Save regeneration summary
    summary = {
        'iteration': 3,
        'regenerated_rules': sorted(list(FAILED_GT_RULES)),
        'improvements': [
            'Added percentage constraint examples',
            'Added critical rules for percentage patterns',
            'Emphasized two-parameter validation for percentage checks'
        ],
        'total': total,
        'syntax_valid': syntax_valid,
        'structure_valid': structure_valid,
        'fully_valid': fully_valid,
        'individual_results': results
    }

    summary_path = Path(__file__).parent / 'results' / 'failed_gt_regeneration_iteration3_summary.json'
    with open(summary_path, 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"\n💾 Summary saved to: {summary_path}")
    print(f"\n🎯 Next Step: Re-run GT validation to measure improvement")


if __name__ == "__main__":
    main()

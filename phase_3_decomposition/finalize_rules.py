#!/usr/bin/env python3
"""
Phase 2: Finalize Rules for Code Generation

Since Phase 0 already performed hierarchical extraction and Phase 1 filtered
to quantitative rules, Phase 2 simply:
1. Removes non-computational section headers
2. Validates all rules are at appropriate granularity (paragraph/circle/subclause)
3. Prepares final dataset for Phase 3 template matching

Input: 79 filtered rules from Phase 1
Output: ~75 fine-grained computational rules
"""

import json
from pathlib import Path
from typing import List, Dict, Any


def load_phase1_results(json_path: Path) -> Dict[str, Any]:
    """Load Phase 1 filtered rules"""
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def finalize_rules(filtered_rules: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Finalize rules by removing section headers

    Keep only:
    - paragraph level (actual rules)
    - circle level (sub-rules)
    - subclause level (fine-grained rules)

    Remove:
    - subsection level (section headers, not computational)
    """
    print("\n🔧 Finalizing rules for code generation...")
    print(f"Input: {len(filtered_rules)} filtered rules\n")

    # Separate by level
    computational_rules = []
    section_headers = []

    for rule in filtered_rules:
        level = rule['level']
        section_id = rule['section_id']
        char_count = rule['char_count']

        if level == 'subsection':
            # Section headers - not computational
            section_headers.append(rule)
            print(f"  ✗ Removing header: {section_id} ({char_count} chars)")
        else:
            # Computational rules
            computational_rules.append(rule)

    print(f"\n✅ Finalization complete:")
    print(f"   Computational rules: {len(computational_rules)}")
    print(f"   Section headers removed: {len(section_headers)}")

    # Group by level for statistics
    from collections import Counter
    levels = Counter(r['level'] for r in computational_rules)

    print(f"\n📊 Final rule distribution:")
    for level, count in sorted(levels.items()):
        print(f"   {level:20s}: {count:3d} rules")

    return {
        'computational_rules': computational_rules,
        'section_headers_removed': section_headers,
        'statistics': {
            'total_computational': len(computational_rules),
            'headers_removed': len(section_headers),
            'by_level': dict(levels)
        }
    }


def validate_ground_truth_recall(
    computational_rules: List[Dict[str, Any]],
    gt_section_ids: List[str]
) -> Dict[str, Any]:
    """Validate that all GT rules are still present"""
    rule_ids = set(r['section_id'] for r in computational_rules)

    found = [sid for sid in gt_section_ids if sid in rule_ids]
    missing = [sid for sid in gt_section_ids if sid not in rule_ids]

    recall = len(found) / len(gt_section_ids) if gt_section_ids else 0.0

    print(f"\n📊 Ground Truth Recall Validation:")
    print(f"   Total GT rules: {len(gt_section_ids)}")
    print(f"   Found: {len(found)} ({recall:.1%})")

    if missing:
        print(f"   ⚠️ Missing: {missing}")
    else:
        print(f"   ✅ All GT rules retained!")

    return {
        'total_gt': len(gt_section_ids),
        'found': len(found),
        'missing': missing,
        'recall': recall
    }


def save_finalized_results(
    finalized_data: Dict[str, Any],
    gt_validation: Dict[str, Any],
    output_path: Path,
    original_data: Dict[str, Any]
) -> None:
    """Save finalized rules ready for template matching"""

    output_data = {
        'document': original_data['document'],
        'extraction_stats': original_data['extraction_stats'],
        'phase0_total': original_data['phase0_total'],
        'phase1_total': original_data['phase1_total'],
        'phase2_total': finalized_data['statistics']['total_computational'],
        'computational_rules': finalized_data['computational_rules'],
        'phase2_statistics': finalized_data['statistics'],
        'ground_truth_validation': gt_validation
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)

    print(f"\n💾 Saved finalized rules to: {output_path}")


def main():
    """Run Phase 2: Finalize computational rules"""

    print("=" * 80)
    print("PHASE 2: FINALIZE COMPUTATIONAL RULES")
    print("=" * 80)

    # Paths
    base_dir = Path(__file__).parent.parent
    phase1_path = base_dir / 'results' / 'phase_2_filtered.json'
    output_path = base_dir / 'results' / 'phase_3_finalized.json'

    # Load Phase 1 results
    print(f"\n📂 Loading Phase 1 results...")
    phase1_data = load_phase1_results(phase1_path)
    filtered_rules = phase1_data['filtered_sections']

    print(f"   Phase 1 filtered rules: {len(filtered_rules)}")

    # Finalize rules
    finalized_data = finalize_rules(filtered_rules)

    # Validate GT recall
    import yaml
    config_path = base_dir / 'config' / 'kds_11_50_15_config.yaml'
    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)

    gt_section_ids = config['ground_truth']['expected_section_ids']
    gt_validation = validate_ground_truth_recall(
        finalized_data['computational_rules'],
        gt_section_ids
    )

    # Save results
    save_finalized_results(
        finalized_data,
        gt_validation,
        output_path,
        phase1_data
    )

    # Summary
    print(f"\n{'=' * 80}")
    print("✅ PHASE 2 COMPLETE")
    print("=" * 80)

    stats = finalized_data['statistics']
    print(f"\n📊 Pipeline Progress:")
    print(f"   Phase 0 (Extraction): {phase1_data['phase0_total']} sections")
    print(f"   Phase 1 (Filtering):  {phase1_data['phase1_total']} rules")
    print(f"   Phase 2 (Finalized):  {stats['total_computational']} computational rules")
    print(f"   GT Recall:            {gt_validation['recall']:.1%} ({gt_validation['found']}/{gt_validation['total_gt']})")

    print(f"\n🎯 Next Step: Phase 3 - Template matching and code generation")
    print(f"   Ready for template matching: {stats['total_computational']} rules")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Track 2 Step 1: Breakdown Major Aggregates

Detects 13 major un-decomposed sections from Stage 2 results
and applies hierarchical extraction to break them into fine-grained rules.

Input: Stage 2 (105 rules) with 13 major aggregates
Output: ~147 fine-grained rules (105 - 13 + ~55 new)
"""

import json
import sys
from pathlib import Path
from typing import List, Dict, Any
from collections import defaultdict

# Add phase_1_extraction to path
sys.path.insert(0, str(Path(__file__).parent / 'phase_1_extraction'))

from hierarchical_extractor import HierarchicalExtractor


def load_stage2_results(json_path: Path) -> List[Dict[str, Any]]:
    """Load Stage 2 filtered rules (105 rules)"""
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    return data.get('llm_extracted_sections', [])


def identify_major_aggregates(rules: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Identify major un-decomposed aggregates

    Criteria for major aggregates:
    - No parentheses (not paragraph-level)
    - No circle numbers (not circle-level)
    - Large text (>1000 chars suggests un-decomposed content)

    Returns:
        {
            'major_aggregates': [...],  # Rules to break down
            'fine_grained_rules': [...],  # Rules to keep as-is
            'aggregate_count': int,
            'fine_grained_count': int
        }
    """
    major_aggregates = []
    fine_grained_rules = []

    for rule in rules:
        section_id = rule['section_id']
        full_text = rule.get('full_text', rule.get('text', ''))

        # Check if it's a major section (no parentheses, no circles)
        has_parenthesis = '(' in section_id
        has_circle = any(c in section_id for c in '①②③④⑤⑥⑦⑧⑨⑩')
        is_large = len(full_text) > 1000

        # Major aggregate if:
        # - No parentheses AND no circles (major level)
        # - Text is large (suggests internal structure)
        if not has_parenthesis and not has_circle and is_large:
            major_aggregates.append(rule)
        else:
            fine_grained_rules.append(rule)

    return {
        'major_aggregates': major_aggregates,
        'fine_grained_rules': fine_grained_rules,
        'aggregate_count': len(major_aggregates),
        'fine_grained_count': len(fine_grained_rules)
    }


def breakdown_aggregate(
    aggregate: Dict[str, Any],
    hierarchical_extractor: HierarchicalExtractor
) -> List[Dict[str, Any]]:
    """
    Break down a major aggregate into fine-grained rules

    Uses hierarchical extractor to:
    1. Extract paragraphs (1), (2), (3)
    2. Extract circle numbers ①, ②, ③

    Args:
        aggregate: Major section rule
        hierarchical_extractor: HierarchicalExtractor instance

    Returns:
        List of fine-grained rules
    """
    section_id = aggregate['section_id']
    section_text = aggregate.get('full_text', aggregate.get('text', ''))

    # Apply hierarchical extraction to this section
    # We'll manually call _extract_paragraphs and _extract_circle_numbers

    fine_grained_rules = []

    # Step 2: Extract paragraphs
    paragraphs = hierarchical_extractor._extract_paragraphs(section_id, section_text)

    if not paragraphs:
        # No paragraphs found - return original if computational
        if hierarchical_extractor._has_computational_content(section_text):
            return [aggregate]
        else:
            return []

    # Step 3: Extract circle numbers from each paragraph
    for para in paragraphs:
        para_id = para['paragraph_id']
        para_text = para['text']

        circle_items = hierarchical_extractor._extract_circle_numbers(para_id, para_text)

        if circle_items:
            # Add circle-level rules
            for item in circle_items:
                if 'text' not in item:
                    continue

                fine_grained_rules.append({
                    'section_id': item['section_id'],
                    'title': item.get('title', ''),
                    'full_text': item['text'],
                    'extraction_method': 'breakdown_hierarchical_step3'
                })
        else:
            # No circles - paragraph itself is a rule
            if hierarchical_extractor._has_computational_content(para_text):
                fine_grained_rules.append({
                    'section_id': para_id,
                    'title': para.get('title', ''),
                    'full_text': para_text,
                    'extraction_method': 'breakdown_hierarchical_step2'
                })

    return fine_grained_rules


def breakdown_all_aggregates(
    major_aggregates: List[Dict[str, Any]],
    fine_grained_rules: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """
    Break down all major aggregates and merge with fine-grained rules

    Returns:
        {
            'expanded_rules': [...],  # All rules at fine granularity
            'breakdown_statistics': {...}
        }
    """
    print(f"\n🔧 Breaking down {len(major_aggregates)} major aggregates...")

    hierarchical_extractor = HierarchicalExtractor()

    all_expanded_rules = []
    breakdown_stats = {
        'aggregates_processed': 0,
        'aggregates_expanded': 0,
        'aggregates_kept_as_is': 0,
        'new_rules_created': 0,
        'breakdown_details': []
    }

    for i, aggregate in enumerate(major_aggregates, 1):
        section_id = aggregate['section_id']
        original_text_length = len(aggregate.get('full_text', ''))

        print(f"\n   [{i}/{len(major_aggregates)}] Breaking down {section_id} ({original_text_length} chars)...")

        # Break down this aggregate
        expanded = breakdown_aggregate(aggregate, hierarchical_extractor)

        breakdown_stats['aggregates_processed'] += 1

        if len(expanded) > 1:
            # Successfully expanded
            breakdown_stats['aggregates_expanded'] += 1
            breakdown_stats['new_rules_created'] += len(expanded) - 1  # -1 for original
            all_expanded_rules.extend(expanded)

            print(f"      ✅ Expanded into {len(expanded)} fine-grained rules")

            breakdown_stats['breakdown_details'].append({
                'section_id': section_id,
                'original_length': original_text_length,
                'expanded_count': len(expanded),
                'expanded_section_ids': [r['section_id'] for r in expanded[:5]]  # First 5
            })
        else:
            # Could not expand or no computational content
            breakdown_stats['aggregates_kept_as_is'] += 1
            if expanded:
                all_expanded_rules.extend(expanded)

            print(f"      ⚠️ Could not expand - keeping as-is")

    # Merge with fine-grained rules
    all_rules = all_expanded_rules + fine_grained_rules

    # Sort by section_id
    all_rules = sorted(all_rules, key=lambda r: _section_id_sort_key(r['section_id']))

    print(f"\n✅ Breakdown complete:")
    print(f"   Aggregates processed: {breakdown_stats['aggregates_processed']}")
    print(f"   Aggregates expanded: {breakdown_stats['aggregates_expanded']}")
    print(f"   Aggregates kept as-is: {breakdown_stats['aggregates_kept_as_is']}")
    print(f"   New rules created: {breakdown_stats['new_rules_created']}")
    print(f"   Total fine-grained rules: {len(all_rules)}")

    return {
        'expanded_rules': all_rules,
        'breakdown_statistics': breakdown_stats
    }


def _section_id_sort_key(section_id: str):
    """Generate sort key for section_id ordering"""
    import re
    parts = re.findall(r'\d+', section_id)
    return tuple(int(p) for p in parts) if parts else (999,)


def save_expanded_results(
    expanded_data: Dict[str, Any],
    identification: Dict[str, Any],
    output_json_path: Path,
    output_analysis_path: Path,
    original_data: Dict[str, Any]
) -> None:
    """Save expanded fine-grained rules and analysis"""

    # Save expanded JSON
    expanded_output = {
        **original_data,
        'llm_extracted_sections': expanded_data['expanded_rules'],
        'breakdown_metadata': {
            'stage': 'track2_step1_breakdown',
            'input_rule_count': identification['aggregate_count'] + identification['fine_grained_count'],
            'major_aggregates_count': identification['aggregate_count'],
            'output_rule_count': len(expanded_data['expanded_rules']),
            'expansion_gain': len(expanded_data['expanded_rules']) - (identification['aggregate_count'] + identification['fine_grained_count'])
        }
    }

    output_json_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_json_path, 'w', encoding='utf-8') as f:
        json.dump(expanded_output, f, ensure_ascii=False, indent=2)

    # Save analysis
    analysis_output = {
        'stage': 'track2_step1_breakdown',
        'identification': {
            'major_aggregates_count': identification['aggregate_count'],
            'fine_grained_rules_count': identification['fine_grained_count'],
            'major_aggregates': [
                {
                    'section_id': r['section_id'],
                    'title': r.get('title', ''),
                    'text_length': len(r.get('full_text', ''))
                }
                for r in identification['major_aggregates']
            ]
        },
        'breakdown_statistics': expanded_data['breakdown_statistics'],
        'output_summary': {
            'total_fine_grained_rules': len(expanded_data['expanded_rules']),
            'expansion_ratio': len(expanded_data['expanded_rules']) / (identification['aggregate_count'] + identification['fine_grained_count']) if (identification['aggregate_count'] + identification['fine_grained_count']) > 0 else 0
        }
    }

    output_analysis_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_analysis_path, 'w', encoding='utf-8') as f:
        json.dump(analysis_output, f, ensure_ascii=False, indent=2)


def main():
    """Run major aggregate breakdown"""

    print("=" * 80)
    print("TRACK 2 STEP 1: BREAKDOWN MAJOR AGGREGATES")
    print("=" * 80)

    # Paths
    base_dir = Path(__file__).parent
    input_json = base_dir / 'results' / 'KDS241451_교량하부구조설계기준(한계상태설계법)_vision_extraction_filtered_stage2.json'

    output_json = base_dir / 'results' / 'aggregation' / 'fine_grained' / 'stage3_expanded_fine_grained.json'
    output_analysis = base_dir / 'results' / 'aggregation' / 'fine_grained' / 'breakdown_analysis.json'

    # Load Stage 2 results
    print(f"\n📂 Loading Stage 2 results...")
    print(f"   Input: {input_json.name}")

    with open(input_json, 'r', encoding='utf-8') as f:
        original_data = json.load(f)

    stage2_rules = load_stage2_results(input_json)
    print(f"   Stage 2 rules: {len(stage2_rules)}")

    # Identify major aggregates
    print(f"\n🔍 Identifying major aggregates...")
    identification = identify_major_aggregates(stage2_rules)

    print(f"   Major aggregates: {identification['aggregate_count']}")
    print(f"   Fine-grained rules: {identification['fine_grained_count']}")

    # Show major aggregates
    print(f"\n📋 Major aggregates to break down:")
    for i, agg in enumerate(identification['major_aggregates'][:10], 1):
        text_len = len(agg.get('full_text', ''))
        print(f"   {i}. {agg['section_id']} - {text_len} chars")

    if len(identification['major_aggregates']) > 10:
        print(f"   ...and {len(identification['major_aggregates']) - 10} more")

    # Break down aggregates
    expanded_data = breakdown_all_aggregates(
        identification['major_aggregates'],
        identification['fine_grained_rules']
    )

    # Save results
    print(f"\n💾 Saving results...")
    save_expanded_results(
        expanded_data,
        identification,
        output_json,
        output_analysis,
        original_data
    )

    print(f"   ✅ Expanded JSON saved: {output_json}")
    print(f"   ✅ Analysis saved: {output_analysis}")

    # Summary
    print(f"\n{'=' * 80}")
    print("✅ TRACK 2 STEP 1 COMPLETE")
    print("=" * 80)

    stats = expanded_data['breakdown_statistics']
    print(f"\n📊 Breakdown Statistics:")
    print(f"   Input rules (Stage 2): {identification['aggregate_count'] + identification['fine_grained_count']}")
    print(f"   Major aggregates: {identification['aggregate_count']}")
    print(f"   Aggregates expanded: {stats['aggregates_expanded']}")
    print(f"   New rules created: {stats['new_rules_created']}")
    print(f"   Output fine-grained rules: {len(expanded_data['expanded_rules'])}")

    expansion_gain = len(expanded_data['expanded_rules']) - len(stage2_rules)
    print(f"   Net expansion: +{expansion_gain} rules ({expansion_gain/len(stage2_rules)*100:.1f}%)")

    print(f"\n🎯 Next Step: Run universal aggregation on {len(expanded_data['expanded_rules'])} fine-grained rules")


if __name__ == "__main__":
    main()

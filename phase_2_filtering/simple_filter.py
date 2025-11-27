#!/usr/bin/env python3
"""
Simple Phase 1 Filter for template_based_v2

Since we already have:
- 256 sections extracted (deduplicated from 359)
- 100% GT recall (11/11)
- No duplicate IDs

We only need to remove obviously non-rule sections:
- TOC/header entries (very short, no content)
- Definition sections (1.4, 1.5)
- Metadata sections (1.1, 1.2, 1.3, 1.6, 2, 3)

Keep all sections from Chapter 4 (actual rules).
"""

import json
from pathlib import Path
from typing import List, Dict, Any


class SimpleFilter:
    """Simple rule filter that removes non-rule sections"""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.min_length = 30  # Minimum char count for a valid rule

        # Quantitative indicators (from template_based)
        self.quantitative_patterns = [
            r'[=≤≥<>]',  # Mathematical operators
            r'\d+\.?\d*',  # Numbers
            r'계산|산정|구하|결정|판단',  # Calculation terms
            r'최소|최대|이상|이하|초과|미만',  # Threshold terms
            r'min|max',  # Min/max
            r'작은\s*값|큰\s*값',  # Comparative values (smaller/larger value)
            r'이내로|이상으로',  # Threshold expressions (within, at least)
            r'나눈\s*값|곱한\s*값|합한\s*값|뺀\s*값',  # Arithmetic operations (divided by, multiplied by, sum of, subtracted)
        ]

    def has_quantitative_content(self, text: str) -> bool:
        """Check if text has quantitative/computational indicators"""
        import re
        for pattern in self.quantitative_patterns:
            if re.search(pattern, text):
                return True
        return False

    def filter_rules(self, sections: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Filter out non-rule sections

        Keep sections if:
        1. Section ID starts with "4." (Chapter 4 - actual design rules)
        2. Has sufficient content (>= 30 chars)
        3. Has quantitative/computational content (numbers, operators, calculation terms)
        """
        print("\n🔍 Filtering rules...")
        print(f"Input: {len(sections)} sections")

        filtered = []
        removed_by_chapter = []
        removed_by_length = []
        removed_by_non_quantitative = []

        for section in sections:
            section_id = section['section_id']
            char_count = section['char_count']
            text = section['full_text']

            # Filter 1: Only keep Chapter 4 (design rules)
            if not section_id.startswith('4.'):
                removed_by_chapter.append(section_id)
                continue

            # Filter 2: Minimum content length
            if char_count < self.min_length:
                removed_by_length.append(section_id)
                continue

            # Filter 3: Must have quantitative content
            if not self.has_quantitative_content(text):
                removed_by_non_quantitative.append(section_id)
                continue

            # Passed all filters
            filtered.append(section)

        print(f"\nFiltering results:")
        print(f"  Kept: {len(filtered)}")
        print(f"  Removed by chapter filter: {len(removed_by_chapter)}")
        print(f"  Removed by length filter: {len(removed_by_length)}")
        print(f"  Removed by non-quantitative filter: {len(removed_by_non_quantitative)}")

        return filtered


def main():
    """Run simple filtering on Phase 0 extraction results"""
    import yaml

    # Load config
    base_dir = Path(__file__).parent.parent
    config_path = base_dir / 'config' / 'kds_11_50_15_config.yaml'
    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)

    # Load Phase 0 extraction
    phase0_path = base_dir / 'results' / 'phase_1_extraction.json'
    with open(phase0_path, 'r', encoding='utf-8') as f:
        phase0_data = json.load(f)

    sections = phase0_data['parsed_rules']

    # Filter
    filter_obj = SimpleFilter(config)
    filtered_sections = filter_obj.filter_rules(sections)

    # Check GT recall
    gt_section_ids = config['ground_truth']['expected_section_ids']
    found_gt = [sid for sid in gt_section_ids if sid in [s['section_id'] for s in filtered_sections]]
    missing_gt = [sid for sid in gt_section_ids if sid not in [s['section_id'] for s in filtered_sections]]

    print(f"\n📊 Ground Truth Recall After Filtering:")
    print(f"  Found: {len(found_gt)}/{len(gt_section_ids)} ({len(found_gt)/len(gt_section_ids)*100:.1f}%)")
    if missing_gt:
        print(f"  Missing: {missing_gt}")
    else:
        print(f"  ✅ All GT rules retained!")

    # Save filtered results
    output_dir = base_dir / 'results'
    output_path = output_dir / 'phase_2_filtered.json'

    output_data = {
        'document': phase0_data['document'],
        'extraction_stats': phase0_data['extraction'],
        'phase0_total': len(sections),
        'phase1_total': len(filtered_sections),
        'filtered_sections': filtered_sections,
        'ground_truth_recall': {
            'total': len(gt_section_ids),
            'found': len(found_gt),
            'missing': missing_gt,
            'recall': len(found_gt) / len(gt_section_ids) if gt_section_ids else 0.0
        }
    }

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)

    print(f"\n💾 Saved filtered results to: {output_path}")
    print(f"\n✅ Phase 1 Filtering Complete")
    print(f"   {len(filtered_sections)} rules ready for Phase 2")


if __name__ == '__main__':
    main()

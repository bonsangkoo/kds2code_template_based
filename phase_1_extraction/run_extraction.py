#!/usr/bin/env python3
"""
Phase 0 Extraction Pipeline with Quality Validation

Orchestrates:
1. PDF text extraction (pdfplumber)
2. Hierarchical parsing (enhanced boundary detection)
3. Quality validation (lessons learned checks)
4. Ground truth recall measurement
"""

import yaml
import json
from pathlib import Path
from pdf_text_extractor import PDFTextExtractor
from hierarchical_parser import HierarchicalParser
from rule_validator import RuleValidator


def load_config(config_path: str) -> dict:
    """Load YAML configuration"""
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


def main():
    """Run complete Phase 0 extraction pipeline"""

    # Load configuration
    base_dir = Path(__file__).parent.parent
    config_path = base_dir / 'config' / 'kds_11_50_15_config.yaml'
    config = load_config(config_path)

    print("=" * 80)
    print("PHASE 0: PDF EXTRACTION WITH QUALITY VALIDATION")
    print("=" * 80)
    print(f"\nDocument: {config['document']['code']}")
    print(f"Title: {config['document']['title']}")
    print(f"Extraction method: {config['extraction']['method']}")
    print()

    # Step 1: Extract text from PDF
    print("\n" + "-" * 80)
    print("STEP 1: PDF TEXT EXTRACTION")
    print("-" * 80)

    pdf_path = base_dir / 'phase_1_extraction' / 'pdfs' / 'KDS 11 50 15_extracted.pdf'
    extractor = PDFTextExtractor(config)
    extraction_result = extractor.extract_text(str(pdf_path))

    print(f"✓ Extracted {extraction_result['total_pages']} pages")
    print(f"✓ Total text length: {len(extraction_result['full_text'])} chars")
    print(f"✓ Page contamination removed: {extraction_result['chars_removed']} chars")

    # Step 2: Parse hierarchical structure
    print("\n" + "-" * 80)
    print("STEP 2: HIERARCHICAL PARSING")
    print("-" * 80)

    parser = HierarchicalParser(config)
    parsed_rules = parser.parse(extraction_result['full_text'])

    print(f"✓ Extracted {len(parsed_rules)} sections")

    # Show level distribution
    from collections import Counter
    level_counts = Counter(r['level'] for r in parsed_rules)
    print(f"\nLevel distribution:")
    for level, count in sorted(level_counts.items()):
        print(f"  {level}: {count}")

    # Step 3: Quality validation
    print("\n" + "-" * 80)
    print("STEP 3: QUALITY VALIDATION")
    print("-" * 80)

    validator = RuleValidator(config)
    validation_result = validator.validate_all(parsed_rules)

    # Step 4: Ground truth recall
    print("\n" + "-" * 80)
    print("STEP 4: GROUND TRUTH RECALL")
    print("-" * 80)

    gt_section_ids = config['ground_truth']['expected_section_ids']
    gt_result = validator.check_ground_truth_recall(parsed_rules, gt_section_ids)

    # Save results
    output_dir = base_dir / 'results'
    output_dir.mkdir(exist_ok=True)

    output_path = output_dir / 'phase_1_extraction.json'
    result_data = {
        'document': config['document'],
        'extraction': {
            'total_pages': extraction_result['total_pages'],
            'total_chars': len(extraction_result['full_text']),
            'chars_removed': extraction_result['chars_removed'],
            'method': config['extraction']['method']
        },
        'parsed_rules': parsed_rules,
        'validation': validation_result,
        'ground_truth_recall': gt_result
    }

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(result_data, f, indent=2, ensure_ascii=False)

    print(f"\n✓ Results saved to: {output_path}")

    # Final summary
    print("\n" + "=" * 80)
    print("PHASE 0 EXTRACTION COMPLETE")
    print("=" * 80)
    print(f"\nTotal sections extracted: {len(parsed_rules)}")
    print(f"Quality score: {validation_result['quality_score']:.1%}")
    print(f"Ground truth recall: {gt_result['recall']:.1%} ({len(gt_result['found'])}/{gt_result['total_gt']})")
    print(f"Validation status: {'✓ PASS' if validation_result['valid'] else '✗ FAIL'}")

    if not validation_result['valid']:
        print(f"\n⚠ Errors found: {len(validation_result['errors'])}")
        print("Review validation errors above before proceeding to Phase 1")

    if gt_result['recall'] < 1.0:
        print(f"\n⚠ Missing {len(gt_result['missing'])} GT rules")
        print("Review extraction to achieve 100% GT recall")

    print()

    return result_data


if __name__ == "__main__":
    result = main()

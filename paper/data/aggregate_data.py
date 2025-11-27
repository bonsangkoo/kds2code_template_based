#!/usr/bin/env python3
"""
Aggregate data from all pipeline phases for paper generation.

Reads JSON results from phases 0-4 and creates unified data files
for easy visualization and table generation.
"""

import json
from pathlib import Path
from typing import Dict, Any

def load_json(filepath: Path) -> Dict[str, Any]:
    """Load JSON file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def aggregate_pipeline_stats() -> Dict[str, Any]:
    """Aggregate statistics across all pipeline phases"""

    base_dir = Path(__file__).parent.parent.parent

    # Load all phase results
    phase0 = load_json(base_dir / 'phase_1_extraction/results/phase_1_extraction.json')
    phase1 = load_json(base_dir / 'phase_2_filtering/results/phase_2_filtered.json')
    phase2 = load_json(base_dir / 'phase_3_decomposition/results/phase_3_finalized.json')
    phase3 = load_json(base_dir / 'phase_4_generation/results/phase_4_generation_summary.json')
    gt_validation = load_json(base_dir / 'phase_5_validation/results/gt_validation_results.json')
    smoke_tests = load_json(base_dir / 'phase_5_validation/results/smoke_test_results.json')

    # Aggregate pipeline statistics
    pipeline_stats = {
        'phase_1_extraction': {
            'total_sections': len(phase0.get('sections', [])),
            'total_rules': sum(1 for s in phase0.get('sections', []) if s.get('level') == 'circle'),
            'description': 'PDF extraction to structured JSON'
        },
        'phase_2_filtering': {
            'input_rules': len(phase0.get('sections', [])),
            'output_computational': len(phase1.get('computational_rules', [])),
            'filter_rate': len(phase1.get('computational_rules', [])) / len(phase0.get('sections', [])) if phase0.get('sections') else 0,
            'description': 'Filter to computational rules only'
        },
        'phase_3_decomposition': {
            'input_rules': len(phase1.get('computational_rules', [])),
            'output_finalized': len(phase2.get('computational_rules', [])),
            'description': 'Decompose rules into structured specifications'
        },
        'phase_4_generation': {
            'total_rules': phase3.get('total_rules', 0),
            'syntax_valid': phase3.get('syntax_valid', 0),
            'structure_valid': phase3.get('structure_valid', 0),
            'fully_valid': phase3.get('fully_valid', 0),
            'gt_total': phase3.get('gt_total', 0),
            'gt_valid': phase3.get('gt_valid', 0),
            'gt_recall': phase3.get('gt_recall', 0),
            'success_rate': phase3.get('fully_valid', 0) / phase3.get('total_rules', 1),
            'description': 'Template-based code generation with 16 templates'
        },
        'phase_4_gt_validation': {
            'total_rules': gt_validation.get('total_rules', 0),
            'passing_rules': gt_validation.get('passing_rules', 0),
            'average_correctness': gt_validation.get('average_correctness', 0),
            'pass_rate': gt_validation.get('passing_rules', 0) / gt_validation.get('total_rules', 1),
            'description': 'Deep validation against manual implementations'
        },
        'phase_4_smoke_tests': {
            'total_files': smoke_tests.get('total_files', 0),
            'level_1_syntax_pass': smoke_tests.get('level_1_syntax_pass', 0),
            'level_2_structure_pass': smoke_tests.get('level_2_structure_pass', 0),
            'level_3_import_pass': smoke_tests.get('level_3_import_pass', 0),
            'level_4_instantiation_pass': smoke_tests.get('level_4_instantiation_pass', 0),
            'level_5_execution_pass': smoke_tests.get('level_5_execution_pass', 0),
            'fully_passed': smoke_tests.get('fully_passed', 0),
            'pass_rate': smoke_tests.get('pass_rate', 0),
            'description': '5-level smoke testing on discovered rules'
        }
    }

    return pipeline_stats

def aggregate_validation_results() -> Dict[str, Any]:
    """Aggregate validation results for comparison"""

    base_dir = Path(__file__).parent.parent.parent

    gt_validation = load_json(base_dir / 'phase_5_validation/results/gt_validation_results.json')
    smoke_tests = load_json(base_dir / 'phase_5_validation/results/smoke_test_results.json')

    # Count error types in smoke tests
    error_types = {
        'type_mismatches': 0,
        'undefined_attributes': 0,
        'placeholders': 0,
        'logic_errors': 0,
        'passed': 0
    }

    for result in smoke_tests.get('individual_results', []):
        if result.get('fully_passed'):
            error_types['passed'] += 1
        else:
            error_msg = result.get('execution_error', '')
            if 'safe_stress_limit' in error_msg:
                error_types['undefined_attributes'] += 1
            elif 'function_of' in error_msg:
                error_types['placeholders'] += 1
            elif error_msg:
                error_types['logic_errors'] += 1

    # Type mismatches = failures before Fix 1 - failures after Fix 1
    # From report: 17 failures before, 5 after = 12 type mismatches
    type_mismatch_estimate = 12  # From Fix 1 report

    validation_results = {
        'gt_validation': {
            'sample_size': gt_validation.get('total_rules', 0),
            'pass_rate': gt_validation.get('passing_rules', 0) / gt_validation.get('total_rules', 1),
            'passing': gt_validation.get('passing_rules', 0),
            'failing': gt_validation.get('total_rules', 0) - gt_validation.get('passing_rules', 0)
        },
        'smoke_tests': {
            'sample_size': smoke_tests.get('total_files', 0),
            'pass_rate': smoke_tests.get('pass_rate', 0),
            'passing': smoke_tests.get('fully_passed', 0),
            'failing': smoke_tests.get('total_files', 0) - smoke_tests.get('fully_passed', 0),
            'level_breakdown': {
                'level_1_syntax': smoke_tests.get('level_1_syntax_pass', 0) / smoke_tests.get('total_files', 1),
                'level_2_structure': smoke_tests.get('level_2_structure_pass', 0) / smoke_tests.get('total_files', 1),
                'level_3_import': smoke_tests.get('level_3_import_pass', 0) / smoke_tests.get('total_files', 1),
                'level_4_instantiation': smoke_tests.get('level_4_instantiation_pass', 0) / smoke_tests.get('total_files', 1),
                'level_5_execution': smoke_tests.get('level_5_execution_pass', 0) / smoke_tests.get('total_files', 1)
            }
        },
        'error_distribution': {
            'type_mismatches': type_mismatch_estimate,
            'undefined_attributes': error_types['undefined_attributes'],
            'placeholders': error_types['placeholders'],
            'logic_errors': error_types['logic_errors'],
            'passed': error_types['passed']
        }
    }

    return validation_results

def aggregate_section_performance() -> Dict[str, Any]:
    """Aggregate performance by KDS section"""

    base_dir = Path(__file__).parent.parent.parent
    smoke_tests = load_json(base_dir / 'phase_5_validation/results/smoke_test_results.json')

    # Group by section (first 3 levels: 4.1.1, 4.1.2, etc.)
    section_performance = {}

    for result in smoke_tests.get('individual_results', []):
        section_id = result.get('section_id', '')
        # Extract major section (e.g., "4.1.1.2 ( 1  1)" → "4.1.1")
        parts = section_id.split('.')
        if len(parts) >= 3:
            major_section = f"{parts[0]}.{parts[1]}.{parts[2].split()[0]}"
        else:
            major_section = "Unknown"

        if major_section not in section_performance:
            section_performance[major_section] = {
                'total': 0,
                'passed': 0,
                'failed': 0
            }

        section_performance[major_section]['total'] += 1
        if result.get('fully_passed'):
            section_performance[major_section]['passed'] += 1
        else:
            section_performance[major_section]['failed'] += 1

    # Calculate pass rates
    for section, stats in section_performance.items():
        stats['pass_rate'] = stats['passed'] / stats['total'] if stats['total'] > 0 else 0

    return section_performance

def main():
    """Main aggregation function"""

    print("="*60)
    print("AGGREGATING DATA FOR PAPER GENERATION")
    print("="*60)

    # Aggregate all data
    print("\n1. Aggregating pipeline statistics...")
    pipeline_stats = aggregate_pipeline_stats()

    print("2. Aggregating validation results...")
    validation_results = aggregate_validation_results()

    print("3. Aggregating section performance...")
    section_performance = aggregate_section_performance()

    # Save aggregated data
    output_dir = Path(__file__).parent

    print("\n4. Saving aggregated data...")

    with open(output_dir / 'pipeline_stats.json', 'w', encoding='utf-8') as f:
        json.dump(pipeline_stats, f, ensure_ascii=False, indent=2)
    print(f"   ✅ Saved: pipeline_stats.json")

    with open(output_dir / 'validation_results.json', 'w', encoding='utf-8') as f:
        json.dump(validation_results, f, ensure_ascii=False, indent=2)
    print(f"   ✅ Saved: validation_results.json")

    with open(output_dir / 'section_performance.json', 'w', encoding='utf-8') as f:
        json.dump(section_performance, f, ensure_ascii=False, indent=2)
    print(f"   ✅ Saved: section_performance.json")

    # Print summary
    print("\n" + "="*60)
    print("📊 DATA AGGREGATION COMPLETE")
    print("="*60)
    print(f"\nPipeline Statistics:")
    print(f"  - Phase 3 generation: {pipeline_stats['phase_4_generation']['success_rate']*100:.1f}%")
    print(f"  - GT recall: {pipeline_stats['phase_4_generation']['gt_recall']*100:.1f}%")
    print(f"  - Smoke tests: {validation_results['smoke_tests']['pass_rate']*100:.1f}%")
    print(f"\nError Distribution:")
    print(f"  - Passed: {validation_results['error_distribution']['passed']}")
    print(f"  - Type mismatches: {validation_results['error_distribution']['type_mismatches']}")
    print(f"  - Undefined attributes: {validation_results['error_distribution']['undefined_attributes']}")
    print(f"  - Placeholders: {validation_results['error_distribution']['placeholders']}")
    print(f"  - Logic errors: {validation_results['error_distribution']['logic_errors']}")

if __name__ == "__main__":
    main()

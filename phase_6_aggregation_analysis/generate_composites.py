#!/usr/bin/env python3
"""
Generate Composite Functions for Phase 5

Reads the 7 detected composites from expanded analysis and generates
composite Python code using the code stitcher.
"""

import json
from pathlib import Path
from code_stitcher import CodeStitcher


def load_composite_specs():
    """Load the 7 composite specifications from expanded analysis"""
    results_file = Path(__file__).parent / 'results' / 'expanded_semantic_aggregation_analysis.json'

    with open(results_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Filter for COMPOSITE classifications with HIGH confidence
    composites = [
        r for r in data['detailed_results']
        if r['analysis']['classification'] == 'COMPOSITE'
        and r['analysis']['confidence'] == 'HIGH'
    ]

    print(f"📊 Loaded {len(composites)} composite specifications")
    return composites


def main():
    """Generate all composite functions"""
    print("=" * 80)
    print("PHASE 5: COMPOSITE FUNCTION GENERATION")
    print("=" * 80)

    # Load composite specs
    composites = load_composite_specs()

    # Initialize stitcher
    stitcher = CodeStitcher()

    # Create output directory
    output_dir = Path(__file__).parent / 'results' / 'phase_5_composite_code'
    output_dir.mkdir(parents=True, exist_ok=True)

    generated_count = 0
    skipped_count = 0

    for i, comp in enumerate(composites, 1):
        parent_id = comp['parent_id']
        children_ids = comp['children_ids']
        korean_evidence = comp['analysis']['korean_evidence']
        workflow = comp['analysis']['workflow_description']

        print(f"\n{'='*80}")
        print(f"Composite {i}/{len(composites)}: {parent_id}")
        print(f"{'='*80}")

        # Skip sub-detections (single-child composites detected via semantic patterns)
        if len(children_ids) == 1:
            print(f"⚠️  Skipping: Single-child composite (likely sub-detection)")
            print(f"   This is probably part of a larger composite already processed.")
            skipped_count += 1
            continue

        # Generate composite
        try:
            composite_code = stitcher.stitch_composite(
                parent_id=parent_id,
                children_ids=children_ids,
                korean_evidence=korean_evidence,
                workflow_description=workflow
            )

            if not composite_code:
                print(f"❌ Failed to generate composite")
                continue

            # Create filename
            filename = parent_id.replace(' ', '_').replace('(', '').replace(')', '').replace('.', '_')
            # Handle Korean characters
            filename = filename.replace('가', '_가').replace('나', '_나').replace('다', '_다')
            # Handle circles
            circle_map = {
                '①': '_1', '②': '_2', '③': '_3', '④': '_4',
                '⑤': '_5', '⑥': '_6', '⑦': '_7', '⑧': '_8',
                '⑨': '_9', '⑩': '_10'
            }
            for circle, num in circle_map.items():
                filename = filename.replace(circle, num)

            output_file = output_dir / f"composite_{filename}.py"

            # Save composite
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(composite_code)

            print(f"\n✅ Generated: {output_file.name}")
            generated_count += 1

        except Exception as e:
            print(f"\n❌ Error generating composite: {e}")
            import traceback
            traceback.print_exc()

    # Summary
    print("\n" + "=" * 80)
    print("GENERATION COMPLETE")
    print("=" * 80)
    print(f"\n📊 Summary:")
    print(f"   Total composites found: {len(composites)}")
    print(f"   Successfully generated: {generated_count}")
    print(f"   Skipped (sub-detections): {skipped_count}")
    print(f"   Failed: {len(composites) - generated_count - skipped_count}")
    print(f"\n💾 Output directory: {output_dir}")

    # List generated files
    if generated_count > 0:
        print(f"\n📝 Generated files:")
        for file in sorted(output_dir.glob("*.py")):
            print(f"   - {file.name}")


if __name__ == "__main__":
    main()

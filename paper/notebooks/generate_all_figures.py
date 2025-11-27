#!/usr/bin/env python3
"""
Generate all figures for KDS2Code paper_v2
Updated for 36 rules (11 GT + 25 discovered)
"""
import json
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import pandas as pd
import numpy as np
from pathlib import Path

# Set style
sns.set_style('whitegrid')
plt.rcParams['figure.dpi'] = 300
plt.rcParams['savefig.dpi'] = 300
plt.rcParams['font.size'] = 10
plt.rcParams['figure.figsize'] = (8, 6)

# Output directory
output_dir = Path('../figures')
output_dir.mkdir(exist_ok=True)

print("="*60)
print("GENERATING FIGURES FOR KDS2CODE PAPER_V2")
print("="*60)

# Load aggregated data
print("\n📂 Loading data...")
data_dir = Path('../data')

with open(data_dir / 'pipeline_stats.json', 'r') as f:
    pipeline_stats = json.load(f)

with open(data_dir / 'validation_results.json', 'r') as f:
    validation_results = json.load(f)

print(f"✅ Data loaded successfully")
print(f"   Total rules: {pipeline_stats['phase_4_generation']['total_rules']}")
print(f"   GT rules: {pipeline_stats['phase_5_validation']['gt_validation']['total']}")
print(f"   Discovered rules: {pipeline_stats['phase_5_validation']['discovered_validation']['total']}")

# ============================================================================
# Figure 1: Pipeline Overview
# ============================================================================
print("\n📊 Generating Figure 1: Pipeline Overview...")

fig, ax = plt.subplots(figsize=(14, 6))
ax.axis('off')

# Phase boxes - Updated for paper_v2 with Phase 1-5 labels
phases = [
    ('Phase 1\nExtraction', '200 pages → 256 sections', 0.1),
    ('Phase 2\nFiltering', '2-stage: 79 → 36 rules\n(11 GT + 25 discovered)', 0.28),
    ('Phase 3\nDeduplication', '36 → 36 atomic rules\n(0 duplicates)', 0.46),
    ('Phase 4\nGeneration', '16 templates\n36/36 (100%)', 0.64),
    ('Phase 5\nValidation', 'GT: 8/11 (72.7%)\nDiscovered: 24/25 (96.0%)', 0.82)
]

for i, (title, desc, x) in enumerate(phases):
    # Box color: blue for data prep (1-3), green for LLM phases (4-5)
    color = 'lightblue' if i < 3 else 'lightgreen'

    # Box
    box = mpatches.FancyBboxPatch(
        (x-0.08, 0.35), 0.16, 0.3,
        boxstyle="round,pad=0.01",
        facecolor=color,
        edgecolor='black',
        linewidth=2
    )
    ax.add_patch(box)

    # Text
    ax.text(x, 0.55, title, ha='center', va='center', fontsize=11, fontweight='bold')
    ax.text(x, 0.45, desc, ha='center', va='center', fontsize=8)

    # Arrow to next phase
    if i < len(phases) - 1:
        ax.arrow(x + 0.08, 0.5, 0.08, 0, head_width=0.03, head_length=0.02, fc='black', ec='black')

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_title('KDS2Code 5-Phase Pipeline: PDF → Validated Python Code', fontsize=14, fontweight='bold', pad=20)

# Add legend
legend_elements = [
    mpatches.Patch(facecolor='lightblue', edgecolor='black', label='Data Preparation'),
    mpatches.Patch(facecolor='lightgreen', edgecolor='black', label='LLM-Powered Phases')
]
ax.legend(handles=legend_elements, loc='lower center', bbox_to_anchor=(0.5, -0.05), ncol=2)

plt.tight_layout()
plt.savefig(output_dir / 'fig1_pipeline_overview.png', bbox_inches='tight', dpi=300)
plt.savefig(output_dir / 'fig1_pipeline_overview.pdf', bbox_inches='tight')
plt.close()

print("   ✅ Figure 1 saved")

# ============================================================================
# Figure 4: 5-Level Validation Funnel (for Discovered Rules)
# ============================================================================
print("\n📊 Generating Figure 4: 5-Level Validation Funnel...")

# 5-level validation data for 25 discovered rules
levels_data = validation_results['smoke_tests']['level_counts']
total = validation_results['smoke_tests']['sample_size']

level_data = [
    ('Level 1: Syntax', levels_data['level_1_syntax_pass'], total),
    ('Level 2: Structure', levels_data['level_2_structure_pass'], total),
    ('Level 3: Import', levels_data['level_3_import_pass'], total),
    ('Level 4: Instantiation', levels_data['level_4_instantiation_pass'], total),
    ('Level 5: Execution', levels_data['level_5_execution_pass'], total),
]

fig, ax = plt.subplots(figsize=(10, 8))

# Create funnel
colors = sns.color_palette("YlGnBu", len(level_data))
y_positions = np.arange(len(level_data), 0, -1)

for i, (label, count, total) in enumerate(level_data):
    percentage = (count / total) * 100
    width = (count / total) * 0.8  # Scale for visual
    x_center = 0.5

    # Draw rectangle
    rect = mpatches.Rectangle(
        (x_center - width/2, y_positions[i] - 0.35),
        width, 0.7,
        facecolor=colors[i],
        edgecolor='black',
        linewidth=2
    )
    ax.add_patch(rect)

    # Add text
    ax.text(0.5, y_positions[i], f"{label}\n{percentage:.1f}% ({int(count)}/{total})",
            ha='center', va='center', fontsize=11, fontweight='bold')

ax.set_xlim(0, 1)
ax.set_ylim(0, len(level_data) + 1)
ax.axis('off')
ax.set_title('5-Level Progressive Smoke Test Validation Funnel\n(25 Discovered Rules)',
             fontsize=14, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig(output_dir / 'fig4_validation_funnel.png', bbox_inches='tight', dpi=300)
plt.savefig(output_dir / 'fig4_validation_funnel.pdf', bbox_inches='tight')
plt.close()

print("   ✅ Figure 4 saved")

# ============================================================================
# Figure 5: Iterative Refinement Progress (Section 7.5)
# ============================================================================
print("\n📊 Generating Figure 5: Iterative Refinement Progress...")

# Refinement data from Section 7.5
baseline = {
    'GT': {'passed': 5, 'total': 11, 'rate': 45.5},
    'Discovered': {'passed': 11, 'total': 25, 'rate': 44.0}
}
final = {
    'GT': {'passed': 8, 'total': 11, 'rate': 72.7},
    'Discovered': {'passed': 24, 'total': 25, 'rate': 96.0}
}
improvements = {
    'GT': 27.2,  # percentage points
    'Discovered': 52.0  # percentage points
}

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Left panel: Bar chart comparison - Baseline vs Final
categories = ['GT\nRules', 'Discovered\nRules']
baseline_rates = [baseline['GT']['rate'], baseline['Discovered']['rate']]
final_rates = [final['GT']['rate'], final['Discovered']['rate']]

x = np.arange(len(categories))
width = 0.35

bars1 = ax1.bar(x - width/2, baseline_rates, width, label='Baseline Generation',
                color='lightcoral', alpha=0.7, edgecolor='black', linewidth=1.5)
bars2 = ax1.bar(x + width/2, final_rates, width, label='After Refinement',
                color='lightgreen', alpha=0.7, edgecolor='black', linewidth=1.5)

ax1.set_ylabel('Functional Correctness (%)', fontsize=12)
ax1.set_title('Iterative Refinement Impact', fontsize=12, fontweight='bold')
ax1.set_xticks(x)
ax1.set_xticklabels(categories)
ax1.set_ylim(0, 105)
ax1.legend(loc='upper left')
ax1.grid(axis='y', alpha=0.3)

# Add value labels
for i, (b1, b2, cat) in enumerate(zip(bars1, bars2, categories)):
    # Baseline label
    height1 = b1.get_height()
    ax1.text(b1.get_x() + b1.get_width()/2., height1 + 2,
             f'{height1:.1f}%\n({baseline[cat.split()[0]]["passed"]}/{baseline[cat.split()[0]]["total"]})',
             ha='center', va='bottom', fontsize=9)
    # Final label
    height2 = b2.get_height()
    ax1.text(b2.get_x() + b2.get_width()/2., height2 + 2,
             f'{height2:.1f}%\n({final[cat.split()[0]]["passed"]}/{final[cat.split()[0]]["total"]})',
             ha='center', va='bottom', fontsize=9, fontweight='bold')

# Right panel: Improvement magnitude
improvement_cats = ['GT Rules\n(5→8 of 11)', 'Discovered Rules\n(11→24 of 25)']
improvement_vals = [improvements['GT'], improvements['Discovered']]
colors_improve = ['coral', 'skyblue']

bars = ax2.barh(improvement_cats, improvement_vals, color=colors_improve,
                alpha=0.7, edgecolor='black', linewidth=2)
ax2.set_xlabel('Improvement (Percentage Points)', fontsize=12)
ax2.set_title('Refinement Improvement Magnitude', fontsize=12, fontweight='bold')
ax2.set_xlim(0, 60)
ax2.grid(axis='x', alpha=0.3)
ax2.invert_yaxis()

# Add value labels
for bar, val in zip(bars, improvement_vals):
    width = bar.get_width()
    ax2.text(width + 1, bar.get_y() + bar.get_height()/2.,
             f'+{val:.1f}pp', ha='left', va='center',
             fontsize=11, fontweight='bold')

# Add refinement types annotation
refinements_text = "Refinements Applied:\n• AST inspection (dict formatting)\n• Percentage constraint templates\n• Double-brace f-string examples\n• 3 manual fixes (Appendix E)"
ax2.text(0.02, 0.02, refinements_text, transform=ax2.transAxes,
         fontsize=9, verticalalignment='bottom',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()
plt.savefig(output_dir / 'fig5_iterative_refinement.png', bbox_inches='tight', dpi=300)
plt.savefig(output_dir / 'fig5_iterative_refinement.pdf', bbox_inches='tight')
plt.close()

print("   ✅ Figure 5 saved")

# ============================================================================
# Figure 6: Validation Comparison (GT vs Discovered)
# ============================================================================
print("\n📊 Generating Figure 6: Validation Comparison...")

# Comparison data - GT vs Discovered
gt_data = validation_results['gt_validation']
discovered_data = validation_results['smoke_tests']

fig, ax = plt.subplots(figsize=(10, 6))

methods = ['Ground Truth\n(11 rules)', 'Discovered\n(25 rules)']
pass_rates = [gt_data['pass_rate'] * 100, discovered_data['pass_rate'] * 100]
sizes = [gt_data['sample_size'], discovered_data['sample_size']]
passing = [gt_data['passing'], discovered_data['passing']]

bars = ax.bar(methods, pass_rates, color=['coral', 'skyblue'], alpha=0.7, edgecolor='black', linewidth=2)
ax.set_ylabel('Functional Correctness (%)', fontsize=12)
ax.set_title('Validation Performance: Ground Truth vs Discovered Rules', fontsize=14, fontweight='bold')
ax.set_ylim(0, 105)
ax.grid(axis='y', alpha=0.3)

# Add value labels
for i, (bar, rate, size, passed) in enumerate(zip(bars, pass_rates, sizes, passing)):
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height + 2,
            f'{rate:.1f}%\n({passed}/{size} rules)', ha='center', va='bottom',
            fontsize=11, fontweight='bold')

# Add annotation explaining the difference
ax.text(0.5, 60, 'Discovered rules outperform GT\ndue to clearer specifications\n(0/25 vs 3/11 ambiguities)',
        ha='center', fontsize=10, style='italic',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()
plt.savefig(output_dir / 'fig6_validation_comparison.png', bbox_inches='tight', dpi=300)
plt.savefig(output_dir / 'fig6_validation_comparison.pdf', bbox_inches='tight')
plt.close()

print("   ✅ Figure 6 saved")

# ============================================================================
# Figure 7: Quality Gap Analysis
# ============================================================================
print("\n📊 Generating Figure 7: Quality Gap Analysis...")

# Quality metrics across levels (for all 36 rules combined)
levels = ['Level 1\nSyntax', 'Level 2\nStructure', 'Level 3\nImport',
          'Level 4\nInstantiation', 'Level 5\nExecution']

# Structural quality is 100% for all rules at all structural levels
structural_quality = [100, 100, 100, 100, 100]

# Functional quality drops at Level 5 (execution)
# All 36 rules pass Levels 1-4, but only 32/36 pass Level 5
functional_quality = [100, 100, 100, 100, 88.9]

fig, ax = plt.subplots(figsize=(12, 6))

x = np.arange(len(levels))

# Plot lines
ax.plot(x[:4], structural_quality[:4], 'o-', linewidth=3, markersize=10,
        color='green', label='Structural Validity (Levels 1-4)', alpha=0.7)
ax.plot(x, functional_quality, 's-', linewidth=3, markersize=10,
        color='blue', label='Functional Correctness (All Levels)', alpha=0.7)

# Highlight the quality gap at Level 5
ax.fill_between([3.5, 4.5], 85, 100, alpha=0.2, color='red',
                 label=f'Quality Gap: {100 - functional_quality[4]:.1f}%')

ax.set_xticks(x)
ax.set_xticklabels(levels)
ax.set_ylabel('Pass Rate (%)', fontsize=12)
ax.set_xlabel('Validation Level', fontsize=12)
ax.set_title('Quality Gap Analysis: Structural Validity vs Functional Correctness', fontsize=14, fontweight='bold')
ax.set_ylim(85, 102)
ax.grid(True, alpha=0.3)
ax.legend(loc='lower left', fontsize=10)

# Add annotations
ax.annotate('100% Structural\nValidity', xy=(3, 100), xytext=(1.5, 99),
            arrowprops=dict(arrowstyle='->', color='green', lw=2),
            fontsize=10, fontweight='bold', color='green')

ax.annotate(f'{functional_quality[4]:.1f}% Functional\nCorrectness\n(32/36 rules)',
            xy=(4, functional_quality[4]), xytext=(3.5, 87),
            arrowprops=dict(arrowstyle='->', color='blue', lw=2),
            fontsize=10, fontweight='bold', color='blue')

# Add gap attribution note
gap_attr = validation_results['quality_gap']['gap_attribution']
gap_text = f"Gap Attribution:\n• Spec ambiguity: {gap_attr['specification_ambiguity']*100:.1f}% (3/36)\n• Test infra: {gap_attr['testing_infrastructure']*100:.1f}% (1/36)\n• True failures: {gap_attr['true_generation_failures']*100:.1f}%"
ax.text(0.02, 0.98, gap_text, transform=ax.transAxes, fontsize=9,
        verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()
plt.savefig(output_dir / 'fig7_quality_gap.png', bbox_inches='tight', dpi=300)
plt.savefig(output_dir / 'fig7_quality_gap.pdf', bbox_inches='tight')
plt.close()

print("   ✅ Figure 7 saved")

# ============================================================================
# Summary
# ============================================================================
figures = sorted(output_dir.glob('*.png'))

print("\n" + "="*60)
print("📊 FIGURE GENERATION COMPLETE")
print("="*60)
print(f"\nGenerated figures:")
print("   ✓ fig1_pipeline_overview.png - Updated 5-phase pipeline")
print("   ✓ fig4_validation_funnel.png - 5-level smoke test funnel (25 discovered)")
print("   ✓ fig5_iterative_refinement.png - Baseline vs Final refinement progress")
print("   ✓ fig6_validation_comparison.png - GT vs Discovered comparison")
print("   ✓ fig7_quality_gap.png - Structural vs functional quality gap")
print("\nFigures NOT regenerated (will be archived):")
print("   × fig2_template_patterns.png - Redundant with Table 1")
print("   × fig3_section_performance.png - Not discussed in paper")
print("\n" + "="*60)

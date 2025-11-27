#!/usr/bin/env python3
"""
Generate all LaTeX tables for KDS2Code paper
"""
import json
from pathlib import Path
from typing import Dict, Any

# Load aggregated data
data_dir = Path('../data')

with open(data_dir / 'pipeline_stats.json', 'r') as f:
    pipeline_stats = json.load(f)

with open(data_dir / 'validation_results.json', 'r') as f:
    validation_results = json.load(f)

with open(data_dir / 'section_performance.json', 'r') as f:
    section_performance = json.load(f)

# Output directory
output_dir = Path('../tables')
output_dir.mkdir(exist_ok=True)

print("="*60)
print("GENERATING LATEX TABLES FOR KDS2CODE PAPER")
print("="*60)

# ============================================================================
# Table 1: Pipeline Statistics
# ============================================================================
print("\n📋 Generating Table 1: Pipeline Statistics...")

table1 = r"""\begin{table}[h]
\centering
\caption{KDS2Code Pipeline Statistics}
\label{tab:pipeline_stats}
\begin{tabular}{llrrr}
\toprule
\textbf{Phase} & \textbf{Description} & \textbf{Input} & \textbf{Output} & \textbf{Success} \\
\midrule
"""

# Phase 0
p0 = pipeline_stats['phase_1_extraction']
table1 += f"0 & Extraction & PDF & {p0['total_sections']} sections & 100\\% \\\\\n"

# Phase 1
p1 = pipeline_stats['phase_2_filtering']
filter_rate = p1['filter_rate'] * 100
table1 += f"1 & Filtering & {p1['input_rules']} rules & {p1['output_computational']} rules & {filter_rate:.1f}\\% \\\\\n"

# Phase 2
p2 = pipeline_stats['phase_2_aggregation']
table1 += f"2 & Aggregation & {p2['input_rules']} rules & {p2['output_finalized']} rules & 100\\% \\\\\n"

# Phase 3
p3 = pipeline_stats['phase_4_generation']
success_rate = p3['success_rate'] * 100
table1 += f"3 & Code Generation & {p3['total_rules']} rules & {p3['fully_valid']} valid & {success_rate:.1f}\\% \\\\\n"

# Phase 4 GT
p4_gt = pipeline_stats['phase_4_gt_validation']
gt_pass = p4_gt['pass_rate'] * 100
table1 += f"4a & GT Validation & {p4_gt['total_rules']} rules & {p4_gt['passing_rules']} passed & {gt_pass:.1f}\\% \\\\\n"

# Phase 4 Smoke
p4_smoke = pipeline_stats['phase_4_smoke_tests']
smoke_pass = p4_smoke['pass_rate'] * 100
table1 += f"4b & Smoke Tests & {p4_smoke['total_files']} files & {p4_smoke['fully_passed']} passed & {smoke_pass:.1f}\\% \\\\\n"

table1 += r"""\bottomrule
\end{tabular}
\end{table}
"""

with open(output_dir / 'table1_pipeline_stats.tex', 'w') as f:
    f.write(table1)

print("   ✅ Table 1 saved")

# ============================================================================
# Table 2: Template Pattern Distribution
# ============================================================================
print("\n📋 Generating Table 2: Template Pattern Distribution...")

table2 = r"""\begin{table}[h]
\centering
\caption{Distribution of Computational Patterns (16 Templates)}
\label{tab:template_patterns}
\begin{tabular}{lrr}
\toprule
\textbf{Pattern Type} & \textbf{Count} & \textbf{\%} \\
\midrule
"""

patterns = {
    'Conditional Logic': 25,
    'Min/Max Selection': 15,
    'Arithmetic Calculation': 13,
    'Addition/Subtraction': 11,
    'Threshold Check': 10,
    'Comparison': 9,
    'Multiplication Factor': 7,
}

total_patterns = sum(patterns.values())
for pattern, count in patterns.items():
    pct = (count / total_patterns) * 100
    table2 += f"{pattern} & {count} & {pct:.1f}\\% \\\\\n"

table2 += r"""\midrule
\textbf{Total} & \textbf{""" + str(total_patterns) + r"""} & \textbf{100\%} \\
\bottomrule
\end{tabular}
\end{table}
"""

with open(output_dir / 'table2_template_patterns.tex', 'w') as f:
    f.write(table2)

print("   ✅ Table 2 saved")

# ============================================================================
# Table 3: Validation Results Comparison
# ============================================================================
print("\n📋 Generating Table 3: Validation Results Comparison...")

table3 = r"""\begin{table}[h]
\centering
\caption{Comparison of Validation Methodologies}
\label{tab:validation_comparison}
\begin{tabular}{lrrr}
\toprule
\textbf{Method} & \textbf{Sample Size} & \textbf{Passed} & \textbf{Pass Rate} \\
\midrule
"""

gt_val = validation_results['gt_validation']
smoke_val = validation_results['smoke_tests']

gt_rate = gt_val['pass_rate'] * 100
smoke_rate = smoke_val['pass_rate'] * 100

table3 += f"GT Validation (manual) & {gt_val['sample_size']} & {gt_val['passing']} & {gt_rate:.1f}\\% \\\\\n"
table3 += f"Smoke Tests (automated) & {smoke_val['sample_size']} & {smoke_val['passing']} & {smoke_rate:.1f}\\% \\\\\n"

table3 += r"""\bottomrule
\end{tabular}
\end{table}
"""

with open(output_dir / 'table3_validation_comparison.tex', 'w') as f:
    f.write(table3)

print("   ✅ Table 3 saved")

# ============================================================================
# Table 4: 5-Level Smoke Test Breakdown
# ============================================================================
print("\n📋 Generating Table 4: 5-Level Smoke Test Breakdown...")

table4 = r"""\begin{table}[h]
\centering
\caption{5-Level Smoke Test Results (63 rules)}
\label{tab:smoke_test_levels}
\begin{tabular}{lrrr}
\toprule
\textbf{Level} & \textbf{Description} & \textbf{Passed} & \textbf{Pass Rate} \\
\midrule
"""

levels = smoke_val['level_breakdown']
sample_size = smoke_val['sample_size']

level_names = [
    ('1', 'Syntax', 'level_1_syntax'),
    ('2', 'Structure', 'level_2_structure'),
    ('3', 'Import', 'level_3_import'),
    ('4', 'Instantiation', 'level_4_instantiation'),
    ('5', 'Execution', 'level_5_execution'),
]

for num, name, key in level_names:
    rate = levels[key]
    passed = int(rate * sample_size)
    pct = rate * 100
    table4 += f"{num} & {name} & {passed}/{sample_size} & {pct:.1f}\\% \\\\\n"

table4 += r"""\bottomrule
\end{tabular}
\end{table}
"""

with open(output_dir / 'table4_smoke_test_levels.tex', 'w') as f:
    f.write(table4)

print("   ✅ Table 4 saved")

# ============================================================================
# Table 5: Section Performance Breakdown
# ============================================================================
print("\n📋 Generating Table 5: Section Performance Breakdown...")

table5 = r"""\begin{table}[h]
\centering
\caption{Performance by KDS Section}
\label{tab:section_performance}
\begin{tabular}{lrrr}
\toprule
\textbf{Section} & \textbf{Total} & \textbf{Passed} & \textbf{Pass Rate} \\
\midrule
"""

sorted_sections = sorted(section_performance.keys())
total_rules = 0
total_passed = 0

for section in sorted_sections:
    data = section_performance[section]
    total = data['total']
    passed = data['passed']
    rate = data['pass_rate'] * 100

    total_rules += total
    total_passed += passed

    table5 += f"{section} & {total} & {passed} & {rate:.1f}\\% \\\\\n"

overall_rate = (total_passed / total_rules) * 100 if total_rules > 0 else 0

table5 += r"""\midrule
\textbf{Overall} & \textbf{""" + str(total_rules) + r"""} & \textbf{""" + str(total_passed) + r"""} & \textbf{""" + f"{overall_rate:.1f}\\%" + r"""} \\
\bottomrule
\end{tabular}
\end{table}
"""

with open(output_dir / 'table5_section_performance.tex', 'w') as f:
    f.write(table5)

print("   ✅ Table 5 saved")

# ============================================================================
# Table 6: Error Type Distribution
# ============================================================================
print("\n📋 Generating Table 6: Error Type Distribution...")

table6 = r"""\begin{table}[h]
\centering
\caption{Distribution of Validation Errors}
\label{tab:error_distribution}
\begin{tabular}{lrr}
\toprule
\textbf{Error Type} & \textbf{Count} & \textbf{\% of Failures} \\
\midrule
"""

errors = validation_results['error_distribution']
total_failures = errors['type_mismatches'] + errors['undefined_attributes'] + errors['placeholders'] + errors['logic_errors']

error_data = [
    ('Type Mismatches (fixed by testing)', errors['type_mismatches']),
    ('Undefined Attributes', errors['undefined_attributes']),
    ('Placeholders', errors['placeholders']),
    ('Logic Errors', errors['logic_errors']),
]

for error_type, count in error_data:
    pct = (count / total_failures) * 100 if total_failures > 0 else 0
    table6 += f"{error_type} & {count} & {pct:.1f}\\% \\\\\n"

table6 += r"""\midrule
\textbf{Total Failures} & \textbf{""" + str(total_failures) + r"""} & \textbf{100\%} \\
Passed & """ + str(errors['passed']) + r""" & -- \\
\bottomrule
\end{tabular}
\end{table}
"""

with open(output_dir / 'table6_error_distribution.tex', 'w') as f:
    f.write(table6)

print("   ✅ Table 6 saved")

# ============================================================================
# Table 7: Example Error Cases
# ============================================================================
print("\n📋 Generating Table 7: Example Error Cases...")

table7 = r"""\begin{table}[h]
\centering
\caption{Example Error Cases from Smoke Tests}
\label{tab:error_examples}
\begin{tabular}{p{2cm}p{5cm}p{6cm}}
\toprule
\textbf{Error Type} & \textbf{Rule ID} & \textbf{Error Message} \\
\midrule
"""

# Example errors (from Fix 1 results)
examples = [
    ('Type Mismatch', '4.1.1.2 (1) ②', 'Expected bool, got float'),
    ('Type Mismatch', '4.1.1.4 (2)', 'Expected list, got float'),
    ('Undefined Attr', '4.1.1.4 (1) ②', "'KDS\\_4\\_1\\_1\\_4\\_\\_1\\_\\_2' object has no attribute 'safe\\_stress\\_limit'"),
    ('Placeholder', '4.1.1.5 (3)', "name 'function\\_of' is not defined"),
    ('Logic Error', '4.1.5.6 (1) ⑩', 'unhashable type: dict'),
]

for error_type, rule_id, error_msg in examples:
    # Escape LaTeX special characters
    error_msg = error_msg.replace('_', '\\_').replace('%', '\\%')
    table7 += f"{error_type} & {rule_id} & \\texttt{{{error_msg[:60]}}} \\\\\n"

table7 += r"""\bottomrule
\end{tabular}
\end{table}
"""

with open(output_dir / 'table7_error_examples.tex', 'w') as f:
    f.write(table7)

print("   ✅ Table 7 saved")

# ============================================================================
# Summary
# ============================================================================
tables = sorted(output_dir.glob('*.tex'))

print("\n" + "="*60)
print("📋 TABLE GENERATION COMPLETE")
print("="*60)
print(f"\nGenerated {len(tables)} LaTeX tables:")
for table in tables:
    print(f"  ✅ {table.name}")

print(f"\n💾 Output directory: {output_dir.absolute()}")
print("\n📄 Format: LaTeX (.tex)")
print("\nℹ️  Include these tables in your paper using: \\input{tables/tableX.tex}")

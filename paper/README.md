# KDS2Code Research Paper

This directory contains all materials for the KDS2Code research paper.

## Directory Structure

```
paper/
├── data/                       # Aggregated data for paper
│   ├── aggregate_data.py      # Script to aggregate pipeline results
│   ├── pipeline_stats.json    # Phase-by-phase metrics
│   ├── validation_results.json # GT validation vs smoke tests
│   └── section_performance.json # Performance by KDS section
│
├── figures/                    # Generated figures (PNG + PDF)
│   ├── fig1_pipeline_overview.{png,pdf}
│   ├── fig2_template_patterns.{png,pdf}
│   ├── fig3_section_performance.{png,pdf}
│   ├── fig4_validation_funnel.{png,pdf}
│   ├── fig5_error_taxonomy.{png,pdf}
│   ├── fig6_validation_comparison.{png,pdf}
│   └── fig7_quality_gap.{png,pdf}
│
├── tables/                     # LaTeX tables
│   ├── table1_pipeline_stats.tex
│   ├── table2_template_patterns.tex
│   ├── table3_validation_comparison.tex
│   ├── table4_smoke_test_levels.tex
│   ├── table5_section_performance.tex
│   ├── table6_error_distribution.tex
│   └── table7_error_examples.tex
│
├── notebooks/                  # Generation scripts
│   ├── generate_figures.ipynb # Original Jupyter notebook
│   ├── generate_all_figures.py # Python script version
│   └── generate_tables.py     # LaTeX table generator
│
├── manuscript/                 # LaTeX manuscript
│   ├── main.tex               # Main document
│   ├── references.bib         # Bibliography
│   └── sections/              # Individual sections
│       ├── 01_introduction.tex
│       ├── 02_related_work.tex
│       ├── 03_methodology.tex
│       ├── 04_experiments.tex
│       ├── 05_results.tex
│       ├── 06_discussion.tex
│       └── 07_conclusion.tex
│
└── venv/                       # Python virtual environment
```

## Quick Start

### 1. Generate Data

```bash
cd data
python aggregate_data.py
```

This creates:
- `pipeline_stats.json` - Phase-by-phase metrics
- `validation_results.json` - GT validation vs smoke tests
- `section_performance.json` - Performance by KDS section

### 2. Generate Figures

```bash
cd notebooks
source ../venv/bin/activate
python generate_all_figures.py
```

This creates 7 figures in both PNG (300 DPI) and PDF formats:
1. **Pipeline Overview** - 4-phase architecture diagram
2. **Template Patterns** - Distribution of 16 computational patterns
3. **Section Performance** - Success rates by KDS section
4. **5-Level Validation Funnel** - Progressive pass rates
5. **Error Taxonomy** - Distribution of error types
6. **Validation Comparison** - GT validation vs smoke tests
7. **Quality Gap Analysis** - Structural (100%) vs functional (92.1%)

### 3. Generate Tables

```bash
cd notebooks
source ../venv/bin/activate
python generate_tables.py
```

This creates 7 LaTeX tables:
1. **Pipeline Statistics** - Phase-by-phase metrics
2. **Template Pattern Distribution** - 16 pattern types
3. **Validation Results Comparison** - GT vs smoke tests
4. **5-Level Smoke Test Breakdown** - Detailed level metrics
5. **Section Performance Breakdown** - Performance by section
6. **Error Type Distribution** - Classification of failures
7. **Example Error Cases** - Concrete error examples

### 4. Compile Manuscript

```bash
cd manuscript
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

Or use your preferred LaTeX editor (Overleaf, TeXShop, etc.)

## Key Results

### Pipeline Performance
- **Phase 3 Generation:** 72/75 (96%) - successful code generation
- **Phase 4 GT Validation:** 11/11 (100%) - exact match with manual implementations
- **Phase 4 Smoke Tests:** 58/63 (92.1%) - functional correctness

### Quality Metrics
- **Structural Validity:** 100% (all 5 levels pass through Level 4)
- **Functional Correctness:** 92.1% (Level 5 execution)
- **Quality Gap:** 7.9% (semantic understanding challenge)

### Error Analysis
- **Type Mismatches:** 12 cases (70% of initial failures) - fixed by test refinement
- **Undefined Attributes:** 1 case (1.6%) - fixable with template enhancement
- **Placeholders:** 1 case (1.6%) - detectable via static analysis
- **Logic Errors:** 2 cases (3.2%) - require manual investigation

### Validation Methodology Impact
- **Before (naive testing):** 73.0% pass rate (46/63)
- **After (type-aware testing):** 92.1% pass rate (58/63)
- **Improvement:** +19.1% absolute without code changes

## Dependencies

### Python Packages
```bash
pip install matplotlib seaborn pandas numpy
```

Or use the provided virtual environment:
```bash
source venv/bin/activate
```

### LaTeX Packages
- IEEEtran (document class)
- graphicx (figures)
- booktabs (tables)
- hyperref (cross-references)

## Citation

If you use this work, please cite:

```bibtex
@article{kds2code2025,
  title={KDS2Code: Automated Translation of Korean Building Codes to Executable Python Using Template-Based LLM Generation},
  author={[Your Name]},
  journal={[Conference/Journal]},
  year={2025}
}
```

## Paper Outline

1. **Introduction** - Motivation, problem, approach, contributions
2. **Related Work** - LLM code generation, program synthesis, compliance checking
3. **Methodology** - 4-phase pipeline, template design, validation framework
4. **Experiments** - Dataset, implementation, metrics, baselines
5. **Results** - Performance metrics, validation analysis, error distribution
6. **Discussion** - Key findings, error analysis, limitations, implications
7. **Conclusion** - Contributions, insights, future work

## Key Contributions

1. **End-to-end automation:** 96% code generation + 92.1% functional correctness
2. **Template efficiency:** 16 patterns cover 75 diverse rules
3. **5-level validation framework:** Distinguishes structural (100%) vs functional (92.1%) quality
4. **Validation methodology insights:** 70% of failures were test issues, not code defects

## Contact

[Add contact information]

## License

[Add license information]

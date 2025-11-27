# KDS2Code: Template-Based Pipeline for Korean Building Code Automation

A research pipeline that automatically extracts quantitative rules from Korean building code documents (KDS 11 50 15) and generates executable Python code using LLM-powered template-based synthesis.

## Overview

This project demonstrates an end-to-end pipeline for:
1. Extracting structural rules from Korean PDF building codes
2. Filtering for computational/quantitative rules
3. Generating executable Python code using expert templates
4. Validating generated code against ground truth implementations
5. Analyzing semantic aggregation patterns in Korean regulatory text

## Project Structure

```
template_based_v2/
├── expert_templates/          # 16 manual expert templates (examples)
├── ground_truth/              # 11 manual implementations for validation
│   └── KDS_11_50_15_manual_notebooks/
├── phase_1_extraction/        # PDF extraction & hierarchical parsing
├── phase_2_filtering/         # Quantitative rule filtering
├── phase_3_decomposition/     # Rule finalization & breakdown
├── phase_4_generation/        # LLM-based code generation (75 rules)
├── phase_5_validation/        # Code validation & testing
└── phase_6_aggregation_analysis/  # Semantic aggregation detection
```

## Prerequisites

- Python 3.8 or higher
- OpenAI API key (for LLM-powered code generation)
- Basic understanding of Python and Korean building codes

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <your-github-url>
cd template_based_v2
```

### 2. Set Up Python Environment

It's recommended to use a virtual environment:

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install openai python-dotenv pdfplumber
```

### 4. Configure API Keys

Create a `.env` file in the project root:

```bash
echo "OPENAI_API_KEY=your_openai_api_key_here" > .env
```

**Important**: Never commit your `.env` file to version control!

## Pipeline Phases

### Phase 1: Extraction (Optional - Results Provided)

Extracts 256 sections from KDS 11 50 15 PDF document.

```bash
cd phase_1_extraction
python3 run_extraction.py
```

**Output**: `results/phase_0_extraction.json` (256 sections)

### Phase 2: Filtering (Optional - Results Provided)

Filters for quantitative/computational rules using regex and LLM classification.

```bash
cd phase_2_filtering
python3 quantitative_rule_filter.py
```

**Output**: `results/phase_1_filtered.json` (79 rules)

### Phase 3: Decomposition (Optional - Results Provided)

Finalizes rules and removes section headers.

```bash
cd phase_3_decomposition
python3 finalize_rules.py
```

**Output**: `results/phase_2_finalized.json` (75 computational rules)

### Phase 4: Code Generation (Main Focus)

Generates Python code using LLM and 16 expert templates.

```bash
cd phase_4_generation
python3 generate_from_phase2.py    # Generate all 75 rules
python3 regenerate_gt_only.py      # Generate only 11 GT rules (faster)
```

**Output**: `results/phase_3_generated_code/` (75 Python files)

**Key Metrics**:
- Syntax validity: 97.3% (73/75 rules)
- Structure validity: 98.7% (74/75 rules)
- GT coverage: 100% (11/11 ground truth rules)

### Phase 5: Validation

Validates generated code against manual ground truth implementations.

```bash
cd phase_5_validation
python3 gt_validator.py              # Validate 11 GT rules
python3 smoke_test_validator.py      # Run smoke tests on all rules
```

**Output**: `results/gt_validation_results.json`

**GT Validation Results**:
- Perfect matches: 5/11 (45.5%)
- Average correctness: 45.5%

### Phase 6: Semantic Aggregation Analysis

Demonstrates LLM's ability to detect composite workflows in Korean text.

```bash
cd phase_6_aggregation_analysis
python3 semantic_aggregation_detector.py
```

**Output**: `results/semantic_aggregation_analysis.json`

## Key Results

| Phase | Input | Output | Success Rate |
|-------|-------|--------|--------------|
| Extraction | 1 PDF | 256 sections | 100% |
| Filtering | 256 sections | 79 rules | 30.9% |
| Decomposition | 79 rules | 75 rules | 95.0% |
| Generation | 75 rules | 73 valid codes | 97.3% |
| Validation | 11 GT rules | 5 perfect matches | 45.5% |

## Understanding the Pipeline

### Expert Templates

The `expert_templates/` directory contains 16 manually crafted Python implementations that serve as examples for the LLM. These templates demonstrate:
- TOMOK framework integration
- Proper parameter handling
- Korean documentation standards
- Computational patterns (min/max, thresholds, conditionals)

### Ground Truth

The `ground_truth/KDS_11_50_15_manual_notebooks/` directory contains 11 Jupyter notebooks with manual implementations used for validation.

### Generated Code

All generated code follows this structure:

```python
from tomok import Rule

class KDS_X_Y_Z(Rule):
    def run(self, params):
        # Extract parameters
        param1 = params.get('param1')
        param2 = params.get('param2')

        # Computation logic
        result = ...

        # Return result
        return {'result': result}
```

## Common Issues & Troubleshooting

### API Key Issues

If you see "OPENAI_API_KEY not found":
1. Ensure `.env` file exists in project root
2. Check that the key is correctly formatted
3. Restart your terminal/IDE after creating `.env`

### Import Errors

If you see "ModuleNotFoundError":
```bash
pip install openai python-dotenv pdfplumber
```

### Permission Errors

If you cannot run scripts:
```bash
chmod +x phase_4_generation/generate_from_phase2.py
```

## Research Contributions

1. **Template-Based LLM Code Generation**: Achieves 97.3% syntax validity using 16 expert examples
2. **Semantic Aggregation Detection**: LLM successfully identifies composite workflows in Korean regulatory text
3. **End-to-End Automation**: Complete pipeline from PDF to executable code

## Project Statistics

- **Total rules extracted**: 256 sections
- **Computational rules**: 75
- **Generated implementations**: 73 valid codes
- **Ground truth coverage**: 11/11 (100%)
- **Functional correctness**: 5/11 (45.5%)
- **Composite workflows detected**: 1 (demonstrates semantic understanding)

## File Naming Convention

Generated files follow this pattern:
```
generated_KDS_X_Y_Z__N.py
```
Where:
- `X.Y.Z` = Section number (e.g., 4.1.1.1)
- `N` = Subsection/circle number

## Further Reading

See `DIRECTORY_ORGANIZATION.md` for detailed phase-by-phase documentation.

## Citation

If you use this pipeline in your research, please cite:

```bibtex
@article{kds2code2025,
  title={KDS2Code: Automated Korean Building Code Translation via Template-Based LLM Synthesis},
  author={Your Name},
  journal={Your Journal},
  year={2025}
}
```

## License

[Specify your license here]

## Contact

For questions or issues, please contact [your-email@university.edu]

## Acknowledgments

This project uses:
- OpenAI GPT models for code generation
- TOMOK framework for structural engineering computations
- KDS 11 50 15 Korean Building Code as source material

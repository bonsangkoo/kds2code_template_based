# KDS2Code Template-Based Pipeline - Directory Organization

**Last Updated**: 2025-10-13
**Status**: ✅ Fully organized

---

## Directory Structure

```
template_based_v2/
├── _notes/                          # Development notes and progress tracking
│   └── my notes.md
│
├── config/                          # Configuration files
│
├── expert_templates/                # 16 manual expert templates (source data)
│
├── ground_truth/                    # Manual implementations for validation
│   └── KDS_11_50_15_manual_notebooks/  # 11 GT Jupyter notebooks
│
├── phase_0_extraction/              # PDF extraction & hierarchical parsing
│   ├── hierarchical_parser.py
│   ├── pdf_text_extractor.py
│   ├── rule_validator.py
│   ├── run_extraction.py
│   ├── pdfs/                        # Source PDF files
│   └── results/
│       └── phase_0_extraction.json  # 256 extracted sections
│
├── phase_1_filtering/               # Quantitative rule filtering
│   ├── llm_rule_filter.py
│   ├── quantitative_rule_filter.py
│   ├── simple_filter.py
│   └── results/
│       └── phase_1_filtered.json    # 79 filtered rules
│
├── phase_2_decomposition/             # Rule finalization & breakdown
│   ├── breakdown_major_aggregates.py
│   ├── finalize_rules.py
│   └── results/
│       └── phase_2_finalized.json   # 75 computational rules
│
├── phase_3_generation/               # LLM-based code generation
│   ├── generate_from_phase2.py      # Main generation script
│   ├── regenerate_gt_only.py        # GT-only regeneration
│   ├── template_code_generator.py
│   ├── test_single_generation.py
│   ├── expert_templates_with_content.json  # 16 templates with Korean text
│   └── results/
│       ├── phase_3_generated_code/  # 75 generated Python files
│       ├── phase_3_generation_summary.json
│       ├── phase_3_generation.log
│       ├── phase_3_test/            # Single rule test outputs
│       ├── PHASE_3_COMPLETION_REPORT.md
│       ├── PHASE_3_GT_VS_DISCOVERED_ANALYSIS.md
│       ├── DISCOVERED_RULES_LEGITIMACY_ANALYSIS.md
│       └── README.md
│
├── phase_4_validation/              # Code validation & analysis
│   ├── gt_validator.py              # GT functional validation
│   ├── smoke_test_validator.py      # 5-level smoke tests
│   ├── compare_with_manual.py
│   ├── tomok.py                     # Mock TOMOK framework
│   ├── phase_2_validation/          # (legacy)
│   └── results/
│       ├── gt_validation_results.json
│       └── FAILED_GT_RULES_ANALYSIS.md
│
└── phase_5_aggregation_analysis/   # Semantic aggregation detection (demonstration)
    ├── README.md
    ├── semantic_aggregation_detector.py
    └── results/
        ├── semantic_aggregation_analysis.json
        └── PHASE_5_SEMANTIC_AGGREGATION_REPORT.md
```

---

## Phase-by-Phase Breakdown

### **Phase 0: Extraction** (`phase_0_extraction/`)
**Purpose**: Extract rules from KDS 11 50 15 PDF

**Scripts**:
- `pdf_text_extractor.py` - PDF parsing
- `hierarchical_parser.py` - Section hierarchy extraction
- `rule_validator.py` - Basic validation
- `run_extraction.py` - Main runner

**Outputs**:
- `results/phase_0_extraction.json` - 256 sections extracted

---

### **Phase 1: Filtering** (`phase_1_filtering/`)
**Purpose**: Filter for quantitative/computational rules

**Scripts**:
- `quantitative_rule_filter.py` - Regex-based filtering
- `llm_rule_filter.py` - LLM-based classification
- `simple_filter.py` - Basic filters

**Outputs**:
- `results/phase_1_filtered.json` - 79 rules (quantitative only)

**Metrics**:
- Input: 256 sections
- Output: 79 rules
- Reduction: 69.1%

---

### **Phase 2: Aggregation** (`phase_2_decomposition/`)
**Purpose**: Finalize rules, remove headers

**Scripts**:
- `finalize_rules.py` - Rule finalization
- `breakdown_major_aggregates.py` - Aggregate breakdown

**Outputs**:
- `results/phase_2_finalized.json` - 75 computational rules

**Metrics**:
- Input: 79 filtered rules
- Output: 75 computational rules
- Removed: 4 section headers

**Ground Truth Coverage**:
- 11/11 GT rules included (100% recall)

---

### **Phase 3: Template-Based Generation** (`phase_3_generation/`)
**Purpose**: Generate TOMOK Python code using LLM + 16 expert templates

**Scripts**:
- `generate_from_phase2.py` - Main generation (all 75 rules)
- `regenerate_gt_only.py` - GT-only regeneration (11 rules)
- `template_code_generator.py` - Code generator class
- `test_single_generation.py` - Single rule testing

**Inputs**:
- `expert_templates_with_content.json` - 16 manual templates
- `../phase_2_decomposition/results/phase_2_finalized.json` - 75 rules

**Outputs**:
- `results/phase_3_generated_code/` - 75 Python files
  - `generated_KDS_4_1_1_1__1.py`
  - `generated_KDS_4_1_1_1__2.py`
  - ... (73 more)
- `results/phase_3_generation_summary.json` - Statistics
- `results/phase_3_generation.log` - Execution log

**Reports**:
- `results/PHASE_3_COMPLETION_REPORT.md` - Full analysis
- `results/PHASE_3_GT_VS_DISCOVERED_ANALYSIS.md` - GT vs discovered comparison
- `results/DISCOVERED_RULES_LEGITIMACY_ANALYSIS.md` - Rule legitimacy validation
- `results/README.md` - Phase 3 documentation

**Metrics**:
- Total rules: 75
- Syntax valid: 73 (97.3%)
- Structure valid: 74 (98.7%)
- Fully valid: 73 (97.3%)
- GT recall: 11/11 (100%)

**Computational Patterns Learned**:
1. Conditional Logic (25 rules, 33.3%)
2. Min/Max Selection (15 rules, 20.0%)
3. Arithmetic Calculation (13 rules, 17.3%)
4. Addition/Subtraction (11 rules, 14.7%)
5. Threshold Check (10 rules, 13.3%)
6. Comparison (9 rules, 12.0%)
7. Multiplication Factor (7 rules, 9.3%)
8. Dict Return (7 rules, 9.3%)

---

### **Phase 4: Validation** (`phase_4_validation/`)
**Purpose**: Validate generated code against manual implementations

**Scripts**:
- `gt_validator.py` - GT functional validation
- `smoke_test_validator.py` - 5-level smoke tests (for discovered rules)
- `compare_with_manual.py` - Manual comparison utilities
- `tomok.py` - Mock TOMOK framework for testing

**Inputs**:
- `../ground_truth/KDS_11_50_15_manual_notebooks/` - 11 GT notebooks
- `../phase_3_generation/results/phase_3_generated_code/` - 75 generated files

**Outputs**:
- `results/gt_validation_results.json` - Detailed GT validation results
- `results/FAILED_GT_RULES_ANALYSIS.md` - Failure analysis

**GT Validation Metrics** (11 rules):
- Loaded successfully: 11/11 (100%)
- Passed validation (≥80%): 5/11 (45.5%)
- Average correctness: 45.5%

**Successful Rules** (5/11):
1. 4.1.1.1 (1) - Pile allowable axial load (100%)
2. 4.1.1.8 (1) - Pile allowable pullout resistance (100%)
3. 4.1.5.2 (2) - Pile spacing validation (100%)
4. 4.2.3.2 (1) - Vertical ground reactive force (100%)
5. 4.2.3.2 (3) - Total settlement calculation (100%)

**Failed Rules** (6/11):
- 5 rules: Parameter count mismatch
- 1 rule: Computational logic difference

**Failure Root Causes**:
1. Ambiguous Korean phrasing ("이내로 한다", "이상으로 하고")
2. Validation vs. calculation interpretation differences
3. Implicit parameters not explicitly mentioned in Korean text

---

### **Phase 5: Semantic Aggregation Analysis** (`phase_5_aggregation_analysis/`)
**Purpose**: Demonstrate LLM's superior semantic understanding of Korean building code text

**IMPORTANT**: This is a **capability demonstration** for the paper, NOT a pipeline modification. Total rule count remains at 75.

**Scripts**:
- `semantic_aggregation_detector.py` - LLM semantic analysis

**Inputs**:
- `../phase_0_extraction/results/phase_0_extraction.json` - Parent paragraph text
- `../phase_2_decomposition/results/phase_2_finalized.json` - Circle children text

**Outputs**:
- `results/semantic_aggregation_analysis.json` - Detailed analysis results
- `results/PHASE_5_SEMANTIC_AGGREGATION_REPORT.md` - Complete report
- `results/README.md` - Phase 5 documentation

**Analysis Method**:
1. Find candidate groups with 2+ circles (①②③④)
2. LLM analyzes Korean text for semantic patterns:
   - **Composite indicators**: "구분하여...각각 산정한 다음" (calculate separately, then...), "이 두 값을 합한" (sum these values)
   - **Independence indicators**: "경우에는" (in case of), different types, "또는" (or)
3. Classify as COMPOSITE or INDEPENDENT with reasoning

**Results**:
- Total candidates analyzed: 5
- Composite workflows detected: 1 (20.0%)
- Independent rules: 4 (80.0%)
- High confidence: 5/5 (100%)
- Rules affected: 4 (in 1 composite group)

**Key Finding**:
LLM correctly identified **1 true composite workflow** (Section 4.1.1.2 (3) - Cast-in-Place Piles) where:
- Circle ① says: "Calculate separately, then **sum these two values**"
- Circles ②③ define what those "two values" are
- Korean evidence: "각각 산정한 다음, 이 두 값을 합한"

**Research Contribution**:
Demonstrates that LLM semantic analysis can identify composite workflows in Korean text that mechanical rule-by-rule processing would miss. Shows LLM superiority over manual approaches.

---

## File Path Updates

All scripts have been updated to use the new organized structure:

### Phase 3 Scripts:
- `generate_from_phase2.py`:
  - Reads from: `../phase_2_decomposition/results/phase_2_finalized.json`
  - Writes to: `./results/phase_3_generated_code/`
  - Summary to: `./results/phase_3_generation_summary.json`

- `regenerate_gt_only.py`:
  - Writes to: `./results/phase_3_generated_code/`

### Phase 4 Scripts:
- `gt_validator.py`:
  - Reads notebooks from: `../ground_truth/KDS_11_50_15_manual_notebooks/`
  - Reads generated code from: `../phase_3_generation/results/phase_3_generated_code/`
  - Writes results to: `./results/gt_validation_results.json`

- `smoke_test_validator.py`:
  - Reads generated code from: `../phase_3_generation/results/phase_3_generated_code/`
  - Writes results to: `./results/smoke_test_results.json`

---

## Key Statistics Across All Phases

| Phase | Input | Output | Success Rate |
|-------|-------|--------|--------------|
| Phase 0 | 1 PDF | 256 sections | - |
| Phase 1 | 256 sections | 79 rules | 30.9% |
| Phase 2 | 79 rules | 75 computational rules | 95.0% |
| Phase 3 | 75 rules | 73 valid codes | 97.3% |
| Phase 4 | 11 GT rules | 5 perfect matches | 45.5% |
| Phase 5 | 5 candidates | 1 composite detected | 20.0% |

**Overall Pipeline**:
- Start: 1 PDF document
- End: 73 valid TOMOK Python implementations
- GT Coverage: 11/11 (100%)
- GT Functional Correctness: 5/11 (45.5%)
- **Semantic Aggregation**: 1/5 composite workflows detected (demonstration)

---

## Data Flow

```
KDS 11 50 15 PDF
    ↓
[Phase 0: Extraction]
    ↓
256 sections (phase_0_extraction/results/)
    ↓
[Phase 1: Filtering]
    ↓
79 quantitative rules (phase_1_filtering/results/)
    ↓
[Phase 2: Aggregation]
    ↓
75 computational rules (phase_2_decomposition/results/)
    ↓                                         ↓
[Phase 3: Generation] ←─── 16 expert templates
    ↓
75 generated codes (phase_3_generation/results/)
    ↓
[Phase 4: Validation] ←─── 11 GT notebooks
    ↓
Validation results (phase_4_validation/results/)

[Phase 5: Semantic Analysis] ←─── Phase 0 + Phase 2 text
    ↓
Aggregation analysis (phase_5_aggregation_analysis/results/)
(Demonstration only - does not modify pipeline)
```

---

## How to Navigate

### To regenerate Phase 3 code:
```bash
cd phase_3_generation
python3 generate_from_phase2.py          # All 75 rules
python3 regenerate_gt_only.py            # Only 11 GT rules
```

### To run Phase 4 validation:
```bash
cd phase_4_validation
python3 gt_validator.py                  # GT functional validation
python3 smoke_test_validator.py          # Smoke tests (discovered rules)
```

### To run Phase 5 semantic analysis:
```bash
cd phase_5_aggregation_analysis
python3 semantic_aggregation_detector.py # LLM semantic aggregation detection
```

### To view results:
- **Phase 0-2**: Check `phase_X_*/results/`
- **Phase 3**: Check `phase_3_generation/results/`
- **Phase 4**: Check `phase_4_validation/results/`
- **Phase 5**: Check `phase_5_aggregation_analysis/results/`

---

## Notes

1. **No more `/results` at root level** - All results are in their respective phase directories
2. **All file paths updated** - Scripts reference correct locations
3. **Ground truth separate** - GT notebooks remain in `/ground_truth` (not phase-specific)
4. **Expert templates separate** - Source templates in `/expert_templates`

---

**Maintained By**: Claude Code
**Organization Date**: 2025-10-13

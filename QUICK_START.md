# Quick Start Guide

Get up and running with KDS2Code in 5 minutes!

## 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/kds2code-template-based.git
cd kds2code-template-based
```

## 2. Set Up Python Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
# macOS/Linux:
source venv/bin/activate

# Windows:
# venv\Scripts\activate
```

## 3. Install Dependencies

```bash
pip install openai python-dotenv pdfplumber
```

## 4. Configure API Key

Create a `.env` file with your OpenAI API key:

```bash
echo "OPENAI_API_KEY=your_openai_key_here" > .env
```

Get your API key from: https://platform.openai.com/api-keys

## 5. Test the Pipeline

Run a quick test with ground truth rules only (faster):

```bash
cd phase_4_generation
python3 regenerate_gt_only.py
```

This will generate Python code for 11 ground truth rules.

## 6. Explore Results

Check the generated code:

```bash
ls results/phase_3_generated_code/
```

View a generated file:

```bash
cat results/phase_3_generated_code/generated_KDS_4_1_1_1__1.py
```

## Next Steps

- Read `README.md` for full documentation
- Check `DIRECTORY_ORGANIZATION.md` for pipeline details
- Explore other phases: filtering, validation, aggregation
- Run validation tests: `cd ../phase_5_validation && python3 gt_validator.py`

## Common Commands

```bash
# Generate all 75 rules (takes longer)
cd phase_4_generation
python3 generate_from_phase2.py

# Run ground truth validation
cd phase_5_validation
python3 gt_validator.py

# Run smoke tests
cd phase_5_validation
python3 smoke_test_validator.py

# Analyze semantic aggregation
cd phase_6_aggregation_analysis
python3 semantic_aggregation_detector.py
```

## Troubleshooting

**Import Error**: Make sure virtual environment is activated and dependencies are installed

**API Key Error**: Check that `.env` file exists and contains valid OPENAI_API_KEY

**Module Not Found**: Install missing package with `pip install <package-name>`

## Need Help?

- Check Issues tab on GitHub
- Read `README.md` for detailed documentation
- Contact your instructor

## Project Statistics

- **256** sections extracted from PDF
- **79** quantitative rules filtered
- **75** computational rules finalized
- **73** valid Python implementations generated (97.3% success)
- **11** ground truth rules for validation
- **5** perfect matches (45.5% functional correctness)

Happy coding!

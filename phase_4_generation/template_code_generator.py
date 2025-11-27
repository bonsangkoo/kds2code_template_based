#!/usr/bin/env python3
"""
Template-Based Code Generator for KDS Rules
Uses expert notebook examples as few-shot templates to generate TOMOK code directly from enhanced PDF text
"""

import sys
import json
from openai import OpenAI
from pathlib import Path
from typing import List, Dict, Any, Optional
from dataclasses import dataclass

# Add enhanced extraction utilities to path
sys.path.append(str(Path(__file__).parent.parent / "phase_1_extraction"))

from enhanced_kds_extractor import EnhancedKDSExtractor
from quantitative_rule_filter import QuantitativeRuleFilter

@dataclass
class TemplateExample:
    """Represents an expert template notebook example"""
    file_name: str
    ref_code: str
    title: str
    python_code: str
    pattern_type: str  # min_max_calculation, boolean_validation, sum_calculation, etc.
    content: str = ""  # Korean text description
    description: str = ""  # Hierarchical description
    flowchart: str = ""  # Flowchart with formulas

class TemplateCodeGenerator:
    """
    Template-based code generator that uses expert examples as few-shot templates
    """

    def __init__(self, templates_dir: Optional[Path] = None, api_key: Optional[str] = None):
        self.templates_dir = templates_dir or Path(__file__).parent.parent / "expert_templates"

        # Initialize OpenAI client (new API)
        self.client = OpenAI(api_key=api_key) if api_key else None

        # Load expert template examples
        self.template_examples = self._load_template_examples()

        # Initialize extraction system
        self.extractor = EnhancedKDSExtractor()

        print(f"📚 Loaded {len(self.template_examples)} expert template examples")

    def _load_template_examples(self) -> List[TemplateExample]:
        """Load and parse expert template notebooks"""
        examples = []

        # Key expert examples to use as templates
        key_templates = [
            {
                "file": "예시 1 (return Output).ipynb",
                "pattern": "min_max_calculation",
                "ref_code": "KDS 11 50 15 4.1.1.1 (1)",
                "title": "말뚝기초의 축방향 허용지지력"
            },
            {
                "file": "예시 2 (return true_false).ipynb",
                "pattern": "boolean_validation",
                "ref_code": "KDS 11 50 15 4.1.1.1 (2)",
                "title": "말뚝기초의 축방향 허용변위"
            },
            {
                "file": "예시 3 (사용자 선택 1).ipynb",
                "pattern": "conditional_logic",
                "ref_code": "KDS 24 14 21 4.5.7.1 (3)",
                "title": "가상 철근의 등가지름"
            },
            {
                "file": "예시 6 (sum 함수 처리 방법).ipynb",
                "pattern": "sum_calculation",
                "ref_code": "KDS 24 90 11 4.2.3.12 (1) ①",
                "title": "직사각형 받침의 회전 안전성"
            }
        ]

        for template_info in key_templates:
            template_path = self.templates_dir / template_info["file"]

            if template_path.exists():
                try:
                    # Extract Python code AND metadata from notebook
                    notebook_data = self._extract_from_notebook(template_path)

                    example = TemplateExample(
                        file_name=template_info["file"],
                        ref_code=template_info["ref_code"],
                        title=template_info["title"],
                        python_code=notebook_data['python_code'],
                        pattern_type=template_info["pattern"],
                        content=notebook_data.get('content', ''),
                        description=notebook_data.get('description', ''),
                        flowchart=notebook_data.get('flowchart', '')
                    )
                    examples.append(example)

                except Exception as e:
                    print(f"Warning: Could not load template {template_info['file']}: {e}")

        return examples

    def _extract_from_notebook(self, notebook_path: Path) -> dict:
        """Extract Python code AND metadata (content, description, flowchart) from Jupyter notebook"""
        try:
            with open(notebook_path, 'r', encoding='utf-8') as f:
                notebook_content = f.read()

            result = {
                'python_code': '',
                'content': '',
                'description': '',
                'flowchart': ''
            }

            # Extract class definition section
            import re

            # Find the complete class definition
            class_match = re.search(r'class\s+\w+.*?(?=<cell id|$)', notebook_content, re.DOTALL)
            if class_match:
                class_text = class_match.group(0)

                # Extract content field
                content_match = re.search(r'content\s*=\s*"""(.*?)"""', class_text, re.DOTALL)
                if content_match:
                    result['content'] = content_match.group(1).strip()

                # Extract description field
                desc_match = re.search(r'description\s*=\s*"""(.*?)"""', class_text, re.DOTALL)
                if desc_match:
                    result['description'] = desc_match.group(1).strip()

                # Extract flowchart field
                flow_match = re.search(r'flowchart\s*=\s*"""(.*?)"""', class_text, re.DOTALL)
                if flow_match:
                    result['flowchart'] = flow_match.group(1).strip()

                # Extract Python code (full class)
                result['python_code'] = class_text.strip()

            return result

        except Exception as e:
            print(f"Error extracting from {notebook_path}: {e}")
            return {'python_code': '', 'content': '', 'description': '', 'flowchart': ''}

    def generate_code_for_rules(self, pdf_path: Path, output_dir: Path) -> Dict[str, Any]:
        """
        Generate TOMOK code for all valid quantitative rules from PDF

        Args:
            pdf_path: Path to KDS PDF file
            output_dir: Directory to save generated code

        Returns:
            Generation results with statistics and generated code
        """
        print(f"🎯 GENERATING TOMOK CODE FROM {pdf_path.name}")
        print("=" * 70)

        generation_results = {
            'source_pdf': str(pdf_path),
            'total_rules_processed': 0,
            'successful_generations': 0,
            'failed_generations': 0,
            'generated_code_files': [],
            'generation_statistics': {},
            'error_log': []
        }

        try:
            # Step 1: Extract and filter quantitative rules
            print("📄 Step 1: Extracting and filtering quantitative rules...")
            extraction_results = self.extractor.extract_kds_24_14_51_rules(pdf_path)

            valid_rules = extraction_results['valid_quantitative_rules']
            generation_results['total_rules_processed'] = len(valid_rules)

            print(f"   Found {len(valid_rules)} valid quantitative rules to process")

            # Step 2: Generate code for each valid rule
            print("🏗️  Step 2: Generating TOMOK code using template examples...")

            for i, rule in enumerate(valid_rules, 1):
                print(f"   Processing rule {i}/{len(valid_rules)}: {rule['section_id']}")

                try:
                    generated_code = self._generate_code_for_single_rule(rule)

                    if generated_code:
                        # Save generated code
                        code_filename = f"generated_{rule['section_id'].replace(' ', '_')}.py"
                        code_path = output_dir / code_filename

                        self._save_generated_code(generated_code, rule, code_path)

                        generation_results['generated_code_files'].append({
                            'rule_id': rule['section_id'],
                            'filename': code_filename,
                            'confidence': rule['analysis']['confidence_score'],
                            'template_pattern': rule.get('template_hints', 'general_calculation')
                        })

                        generation_results['successful_generations'] += 1
                    else:
                        generation_results['failed_generations'] += 1
                        generation_results['error_log'].append(f"Failed to generate code for {rule['section_id']}")

                except Exception as e:
                    generation_results['failed_generations'] += 1
                    error_msg = f"Error generating code for {rule['section_id']}: {str(e)}"
                    generation_results['error_log'].append(error_msg)
                    print(f"   ❌ {error_msg}")

            # Step 3: Calculate statistics
            total_processed = generation_results['total_rules_processed']
            successful = generation_results['successful_generations']

            generation_results['generation_statistics'] = {
                'success_rate': successful / total_processed if total_processed > 0 else 0.0,
                'avg_confidence': sum(r['confidence'] for r in generation_results['generated_code_files']) / successful if successful > 0 else 0.0,
                'pattern_distribution': self._calculate_pattern_distribution(generation_results['generated_code_files'])
            }

            print(f"✅ Generation complete: {successful}/{total_processed} rules successfully processed")
            print(f"📊 Success rate: {generation_results['generation_statistics']['success_rate']:.1%}")

        except Exception as e:
            error_msg = f"Code generation failed: {str(e)}"
            generation_results['error_log'].append(error_msg)
            print(f"❌ {error_msg}")

        return generation_results

    def _generate_code_for_single_rule(self, rule: Dict[str, Any]) -> Optional[str]:
        """Generate TOMOK code for a single rule using GPT-4 with template examples"""

        # Select best matching template
        suggested_pattern = rule.get('template_hints', 'general_calculation')
        matching_templates = [t for t in self.template_examples if t.pattern_type == suggested_pattern]

        if not matching_templates:
            matching_templates = self.template_examples[:2]  # Use first 2 as fallback

        # Build few-shot prompt
        prompt = self._build_generation_prompt(rule, matching_templates)

        try:
            if not self.client:
                print(f"   Error: OpenAI client not initialized")
                return None

            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",  # Use turbo for larger context
                messages=[
                    {
                        "role": "system",
                        "content": """You are an expert Korean structural engineering code generator.

Generate complete, executable TOMOK RuleUnit classes from Korean engineering text using the provided expert examples as templates.

CRITICAL INSTRUCTIONS:
1. Extract EXACT formulas, thresholds, and numerical values from the Korean text
2. Study the flowcharts carefully - they contain the computational logic in visual form
3. Map Korean mathematical terms to Python operations (최소값→min, 최대값→max, 합→sum, etc.)
4. Include proper input parameters based on the formula variables
5. Implement the ACTUAL calculation, not placeholder/generic code
6. Follow the exact TOMOK structure from examples"""
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.2,
                max_tokens=2000
            )

            generated_code = response.choices[0].message.content.strip()

            # Validate that we got a proper Python class
            if 'class ' in generated_code and '@tomok.rule_method' in generated_code:
                return generated_code
            else:
                print(f"   Warning: Generated code doesn't contain expected TOMOK structure")
                return None

        except Exception as e:
            print(f"   Error calling OpenAI API: {e}")
            return None

    def _build_generation_prompt(self, rule: Dict[str, Any], templates: List[TemplateExample]) -> str:
        """Build few-shot prompt for code generation"""

        prompt_parts = [
            "Generate a complete TOMOK RuleUnit class for the following Korean engineering rule.",
            "Use the expert examples below as templates to understand the expected structure and patterns.",
            "",
            "=== EXPERT TEMPLATE EXAMPLES ==="
        ]

        # Add template examples with full context
        for i, template in enumerate(templates, 1):
            prompt_parts.extend([
                f"",
                f"Example {i} ({template.pattern_type}):",
                f"Reference: {template.ref_code}",
                f"Title: {template.title}",
                f"",
                f"Korean Content:",
                template.content if template.content else "(no content)",
                f"",
                f"Flowchart (contains formulas):",
                template.flowchart if template.flowchart else "(no flowchart)",
                f"",
                f"Generated Python Code:",
                f"```python",
                template.python_code,
                f"```"
            ])

        # Add the target rule
        prompt_parts.extend([
            "",
            "=== TARGET RULE TO IMPLEMENT ===",
            f"Korean Text: {rule['enhanced_text'] or rule['full_text']}",
            f"Reference Code: {rule['section_id']}",
            f"Mathematical Patterns Found: {rule['analysis']['mathematical_patterns_found']}",
            f"Confidence Score: {rule['analysis']['confidence_score']:.2f}",
            "",
            "REQUIREMENTS:",
            "1. Generate a complete TOMOK RuleUnit class with proper metadata",
            "2. Include @tomok.rule_method decorator for the main computation",
            "3. Use descriptive Korean function and variable names where appropriate",
            "4. Include proper type assertions and return RuleUnitResult",
            "5. Handle all mathematical operations found in the text",
            "6. Follow the exact structure and patterns from the expert examples",
            "",
            "Generate only the Python class code, no explanations:"
        ])

        return "\n".join(prompt_parts)

    def _save_generated_code(self, code: str, rule: Dict[str, Any], output_path: Path) -> None:
        """Save generated code to file with metadata"""
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # Add metadata header
        header = f'''"""
Generated TOMOK RuleUnit for: {rule['section_id']}
Source Text: {rule['full_text'][:100]}...
Generated by Template-Based Code Generator
Confidence Score: {rule['analysis']['confidence_score']:.2f}
Mathematical Patterns: {rule['analysis']['mathematical_patterns_found']}
"""

'''

        full_code = header + code

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(full_code)

    def _calculate_pattern_distribution(self, generated_files: List[Dict[str, Any]]) -> Dict[str, int]:
        """Calculate distribution of template patterns used"""
        distribution = {}
        for file_info in generated_files:
            pattern = file_info.get('template_pattern', 'unknown')
            distribution[pattern] = distribution.get(pattern, 0) + 1
        return distribution

    def save_generation_results(self, results: Dict[str, Any], output_path: Path) -> None:
        """Save generation results to JSON file"""
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)

        print(f"💾 Generation results saved to {output_path}")

def main():
    """Test the template-based code generator"""
    # Initialize generator
    generator = TemplateCodeGenerator()

    # Test with KDS 24 14 51 PDF
    test_pdf_path = Path("/Users/bonsangkoo/My projects 2025/kds2code/few_shot_learning_v3/Phase_0_Data_Preprocessing/manual_rules/all_64_rules/KDS241451_교량하부구조설계기준(한계상태설계법).pdf")

    if not test_pdf_path.exists():
        print(f"Test PDF not found at {test_pdf_path}")
        print("Testing with simplified extraction...")
        test_pdf_path = Path("test_kds.pdf")  # Will use simplified extraction

    # Generate code
    output_dir = Path(__file__).parent.parent / "results" / "generated_code"
    generation_results = generator.generate_code_for_rules(test_pdf_path, output_dir)

    # Save results
    results_path = Path(__file__).parent.parent / "results" / "template_generation_results.json"
    generator.save_generation_results(generation_results, results_path)

if __name__ == "__main__":
    main()
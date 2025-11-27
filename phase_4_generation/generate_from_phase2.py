#!/usr/bin/env python3
"""
Phase 3: Template-Based Code Generation

Loads 75 computational rules from Phase 2 and generates TOMOK code using
LLM-based template matching with all 16 fixed expert templates.

No pre-classification - LLM autonomously selects appropriate templates.
"""

import os
import json
import ast
from pathlib import Path
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from openai import OpenAI

@dataclass
class TemplateExample:
    """Expert template from manual implementations"""
    ref_code: str
    title: str
    content_text: str
    python_code: str = ""
    description_hierarchy: List[str] = None

class Phase3CodeGenerator:
    """
    Template-based code generator using LLM to select from 16 fixed templates
    """

    def __init__(self, api_key: Optional[str] = None):
        self.client = OpenAI(api_key=api_key or os.getenv('OPENAI_API_KEY'))

        # Load 16 fixed templates
        self.templates = self._load_templates()

        # Load Phase 2 computational rules
        self.computational_rules = self._load_phase2_rules()

        # Track template usage
        self.template_usage = {}

        print(f"📚 Loaded {len(self.templates)} expert templates")
        print(f"📋 Loaded {len(self.computational_rules)} computational rules")

    def _load_templates(self) -> List[TemplateExample]:
        """Load 16 fixed expert templates"""
        templates_path = Path(__file__).parent / 'expert_templates_with_content.json'

        with open(templates_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        templates = []
        for rule in data['rules']:
            templates.append(TemplateExample(
                ref_code=rule['ref_code'],
                title=rule['title'],
                content_text=rule['content_text'],
                description_hierarchy=rule.get('description_hierarchy', [])
            ))

        return templates

    def _load_phase2_rules(self) -> List[Dict[str, Any]]:
        """Load 75 computational rules from Phase 2"""
        phase2_path = Path(__file__).parent.parent / 'phase_3_decomposition' / 'results' / 'phase_3_finalized.json'

        with open(phase2_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        return data['computational_rules']

    def _normalize_section_id(self, section_id: str) -> str:
        """Convert section_id to valid Python class name"""
        # 4.1.1.1 (1) → KDS_4_1_1_1_1
        # KDS prefix ensures class doesn't start with number
        if not section_id.startswith('KDS'):
            normalized = 'KDS_' + section_id
        else:
            normalized = section_id.replace('KDS ', 'KDS_')

        normalized = normalized.replace('.', '_')
        normalized = normalized.replace(' ', '_')
        normalized = normalized.replace('(', '_')
        normalized = normalized.replace(')', '')
        # Handle all Korean circle numbers ①-⑩
        for i, char in enumerate(['①', '②', '③', '④', '⑤', '⑥', '⑦', '⑧', '⑨', '⑩'], 1):
            normalized = normalized.replace(char, f'_{i}')

        return normalized

    def _build_few_shot_prompt(self, rule: Dict[str, Any]) -> str:
        """
        Build few-shot prompt with all 16 templates
        LLM must autonomously select appropriate template(s)
        """

        # Build template examples section
        template_examples = []
        for i, template in enumerate(self.templates, 1):
            example = f"""
### Example {i}:
Reference: {template.ref_code}
Title: {template.title}
Korean Text: {template.content_text}

Expected Pattern: Analyze the Korean text to understand:
- What inputs are needed?
- What computation is performed?
- What is returned (value, boolean, etc.)?
"""
            template_examples.append(example)

        templates_text = "\n".join(template_examples)

        # Build prompt
        prompt = f"""You are an expert at converting Korean building code regulations to Python TOMOK framework code.

You are given 16 expert template examples showing different computational patterns. Analyze the new Korean rule text and generate TOMOK code following the most appropriate template pattern(s).

{templates_text}

---

## NEW RULE TO CONVERT:

Section: {rule['section_id']}
Korean Text: {rule['full_text']}

---

## INSTRUCTIONS:

1. Analyze the Korean text to understand:
   - What computational logic is described?
   - What inputs are needed?
   - What operation is performed (min/max, comparison, calculation, etc.)?
   - What should be returned?

2. IDENTIFY RULE TYPE - Korean building codes typically fall into these categories:

   **A. CALCULATION RULES** (계산 규칙):
   - Keywords: "값으로 한다", "곱한 값", "나눈 값", "작은 값", "큰 값"
   - Pattern: Takes inputs → Calculates result → Returns value
   - Example: "A에 B를 곱한 값으로 한다" → multiply(A, B) → returns result

   **B. VALIDATION/CONSTRAINT RULES** (검증/제약 규칙):
   - Keywords: "이내로 한다", "이상으로 한다", "이하로 한다"
   - Pattern: Takes value + limit → Checks constraint → Returns boolean or constrained value
   - Example: "X는 Y 이내로 한다" → Takes (X, Y) → Returns boolean (X <= Y)

   **C. CONDITIONAL/BRANCHING RULES** (조건부 규칙):
   - Keywords: "경우는", "경우에는", "또는"
   - Pattern: Takes inputs → Checks condition → Returns value based on condition
   - Example: "A인 경우는 X, B인 경우는 Y" → if-else logic

3. PARAMETER COUNT DETERMINATION:
   - Count ALL variables/values mentioned in Korean text
   - For validation rules ("이내로", "이상으로"): Need BOTH the value to check AND the limit
   - For calculation rules: Need all input values explicitly mentioned
   - Don't embed constants as hardcoded values if they appear as parameters in text

4. Select the most similar template(s) from the 16 examples above

5. Generate TOMOK Python code following this EXACT structure:

```python
import tomok

class {self._normalize_section_id(rule['section_id'])}(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 11 50 15 {rule['section_id']}'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '<extract Korean title from rule text>'

    @tomok.rule_method
    def <descriptive_function_name>(self, <param1>: float, <param2>: float, ...) -> tomok.RuleUnitResult:
        '''<Korean description>

        Args:
            <param1> (float): <Korean description>
            <param2> (float): <Korean description>

        Returns:
            <output_var> (float): <Korean description>
        '''
        assert isinstance(<param1>, float)
        assert isinstance(<param2>, float)

        # Implement the computational logic from the Korean text
        <output_var> = <computation based on Korean text>

        return tomok.RuleUnitResult(
            result_variables={{{{
                "<output_var>": <output_var>
            }}}}
        )
```

6. CRITICAL Requirements:
   - Class name MUST be: {self._normalize_section_id(rule['section_id'])}
   - MUST include all metadata (priority, acc_able, author, ref_code, ref_date, doc_date, title)
   - MUST have full docstring with Args and Returns sections
   - MUST use descriptive function name (NOT generic 'rule')
   - MUST include isinstance assertions for all parameters
   - MUST return tomok.RuleUnitResult with result_variables dict
   - Parameter names should be descriptive English
   - Add Korean comments where helpful

7. VALIDATION RULE EXAMPLES (for rules with "이내로", "이상으로", "이하로"):

```python
# Example 1: "X는 Y 이내로 한다" (X shall be within Y)
def check_displacement(self, actual_displacement: float, allowable_displacement: float):
    # Check if actual is within allowable
    is_valid = actual_displacement <= allowable_displacement
    return tomok.RuleUnitResult(result_variables={{"is_valid": is_valid}})

# Example 2: "강도는 35 MPa 이상으로 하고..." (Strength shall be ≥ 35 MPa and...)
def check_and_calculate(self, design_strength: float, cross_section: float):
    # Validation: Check if strength meets minimum
    meets_requirement = design_strength >= 35.0

    # Calculation: Calculate load using given strength (not modified)
    allowable_load = design_strength * cross_section

    return tomok.RuleUnitResult(result_variables={{
        "allowable_load": allowable_load,
        "meets_requirement": meets_requirement
    }})
```

8. PERCENTAGE CONSTRAINT EXAMPLES (CRITICAL - for rules with "X의 Y% 이하/이상"):

```python
# Example 1: "허용응력은 설계강도의 20% 이하로 한다"
# (Allowable stress shall be ≤ 20% of design strength)
def check_allowable_stress(self, allowable_stress: float, design_strength: float):
    # CORRECT: Compare allowable_stress to (design_strength * percentage)
    is_valid = allowable_stress <= design_strength * 0.2
    return tomok.RuleUnitResult(result_variables={{"is_valid": is_valid}})
    # WRONG: design_strength <= 0.2  (comparing to absolute value!)
    # WRONG: allowable_stress <= 0.2 * allowable_stress  (circular logic!)

# Example 2: "장기 허용응력은 강도의 25% 또는 8.5 MPa 이하"
# (Long-term allowable stress ≤ 25% of strength OR ≤ 8.5 MPa)
def check_long_term_stress(self, allowable_stress: float, design_strength: float):
    # CORRECT: Two-parameter validation with min()
    max_allowed = min(design_strength * 0.25, 8.5)
    is_valid = allowable_stress <= max_allowed
    return tomok.RuleUnitResult(result_variables={{"is_valid": is_valid}})
    # WRONG: design_strength <= min(0.25 * design_strength, 8.5)  (circular!)
```

9. CRITICAL RULES FOR PERCENTAGE CONSTRAINTS:
   - "X의 Y% 이하" → ALWAYS needs TWO parameters: (value_to_check, reference_value)
   - Formula: value_to_check <= reference_value * (Y/100)
   - NEVER compare a value to a percentage of itself: X <= 0.2 * X is always true for X > 0!
   - NEVER use absolute comparison: design_strength <= 0.2 is wrong for percentages

Generate ONLY the Python code for the target rule, no explanations:"""

        return prompt

    def generate_code(self, rule: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate TOMOK code for a single rule using LLM + templates
        """
        section_id = rule['section_id']

        print(f"\n🔧 Generating code for {section_id}...")

        # Build few-shot prompt with all 16 templates
        prompt = self._build_few_shot_prompt(rule)

        try:
            # Call GPT-4 for code generation
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert Python code generator for building code regulations. Generate clean, correct TOMOK framework code."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,  # Lower temperature for more deterministic output
                max_tokens=1500
            )

            generated_code = response.choices[0].message.content.strip()

            # Extract code from markdown blocks if present
            if '```python' in generated_code:
                generated_code = generated_code.split('```python')[1].split('```')[0].strip()
            elif '```' in generated_code:
                generated_code = generated_code.split('```')[1].split('```')[0].strip()

            # Validate syntax
            try:
                ast.parse(generated_code)
                syntax_valid = True
                syntax_error = None
            except SyntaxError as e:
                syntax_valid = False
                syntax_error = str(e)
                print(f"   ⚠️  Syntax error: {syntax_error}")

            # Check structure
            has_class = 'class ' in generated_code and '(tomok.RuleUnit)' in generated_code
            has_decorator = '@tomok.rule_method' in generated_code
            has_import = 'import tomok' in generated_code

            structure_valid = has_class and has_decorator and has_import

            if syntax_valid and structure_valid:
                print(f"   ✅ Generated successfully")
            else:
                print(f"   ⚠️  Generated with issues (syntax: {syntax_valid}, structure: {structure_valid})")

            return {
                'section_id': section_id,
                'rule_text': rule['full_text'],
                'generated_code': generated_code,
                'syntax_valid': syntax_valid,
                'syntax_error': syntax_error,
                'structure_valid': structure_valid,
                'has_import': has_import,
                'has_class': has_class,
                'has_decorator': has_decorator,
                'model': 'gpt-4'
            }

        except Exception as e:
            print(f"   ❌ Generation failed: {e}")
            return {
                'section_id': section_id,
                'rule_text': rule['full_text'],
                'generated_code': None,
                'syntax_valid': False,
                'syntax_error': str(e),
                'structure_valid': False,
                'has_import': False,
                'has_class': False,
                'has_decorator': False,
                'model': 'gpt-4'
            }

    def save_generated_code(self, result: Dict[str, Any], output_dir: Path) -> None:
        """Save generated code to file"""
        if not result['generated_code']:
            return

        # Generate filename from section_id
        normalized = self._normalize_section_id(result['section_id'])
        filename = f"generated_{normalized}.py"

        output_path = output_dir / filename

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(result['generated_code'])

        print(f"   💾 Saved to {filename}")

    def generate_all(self) -> Dict[str, Any]:
        """
        Generate code for all 75 computational rules
        """
        print("\n" + "="*80)
        print("PHASE 3: TEMPLATE-BASED CODE GENERATION")
        print("="*80)

        # Create output directory
        output_dir = Path(__file__).parent / 'results' / 'phase_3_generated_code'
        output_dir.mkdir(parents=True, exist_ok=True)

        # Generate code for each rule
        results = []
        for i, rule in enumerate(self.computational_rules, 1):
            print(f"\n[{i}/{len(self.computational_rules)}] Processing {rule['section_id']}")

            result = self.generate_code(rule)
            results.append(result)

            # Save generated code
            if result['generated_code']:
                self.save_generated_code(result, output_dir)

        # Calculate statistics
        total_rules = len(results)
        syntax_valid_count = sum(1 for r in results if r['syntax_valid'])
        structure_valid_count = sum(1 for r in results if r['structure_valid'])
        fully_valid_count = sum(1 for r in results if r['syntax_valid'] and r['structure_valid'])

        # Check GT coverage
        gt_section_ids = {
            '4.1.1.1 (1)', '4.1.1.1 (2)', '4.1.1.8 (1)', '4.1.4.1 (1)',
            '4.1.4.2 (1)', '4.1.4.2 (2)', '4.1.4.3 (1) ①', '4.1.4.3 (1) ②',
            '4.1.5.2 (2)', '4.2.3.2 (1)', '4.2.3.2 (3)'
        }

        gt_results = [r for r in results if r['section_id'] in gt_section_ids]
        gt_valid_count = sum(1 for r in gt_results if r['syntax_valid'] and r['structure_valid'])

        # Build summary
        summary = {
            'total_rules': total_rules,
            'syntax_valid': syntax_valid_count,
            'structure_valid': structure_valid_count,
            'fully_valid': fully_valid_count,
            'gt_total': len(gt_section_ids),
            'gt_valid': gt_valid_count,
            'gt_recall': gt_valid_count / len(gt_section_ids) if gt_section_ids else 0,
            'individual_results': results
        }

        # Save summary
        summary_path = Path(__file__).parent / 'results' / 'phase_4_generation_summary.json'
        with open(summary_path, 'w', encoding='utf-8') as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)

        # Print summary
        print("\n" + "="*80)
        print("✅ PHASE 3 COMPLETE")
        print("="*80)
        print(f"\n📊 Generation Statistics:")
        print(f"   Total rules:        {total_rules}")
        print(f"   Syntax valid:       {syntax_valid_count} ({syntax_valid_count/total_rules*100:.1f}%)")
        print(f"   Structure valid:    {structure_valid_count} ({structure_valid_count/total_rules*100:.1f}%)")
        print(f"   Fully valid:        {fully_valid_count} ({fully_valid_count/total_rules*100:.1f}%)")
        print(f"\n🎯 Ground Truth Coverage:")
        print(f"   GT rules:           {len(gt_section_ids)}")
        print(f"   GT valid:           {gt_valid_count}")
        print(f"   GT recall:          {summary['gt_recall']:.1%}")

        print(f"\n💾 Results saved to:")
        print(f"   Generated code:     {output_dir}")
        print(f"   Summary:            {summary_path}")

        return summary


def main():
    """Run Phase 3 code generation"""

    # Check for API key
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ Error: OPENAI_API_KEY not found in environment")
        print("   Please set it in .env file or environment variables")
        return

    # Initialize generator
    generator = Phase3CodeGenerator(api_key=api_key)

    # Generate code for all rules
    summary = generator.generate_all()

    # Success message
    print(f"\n🎯 Next Step: Phase 4 - Validate generated code against manual implementations")


if __name__ == "__main__":
    main()

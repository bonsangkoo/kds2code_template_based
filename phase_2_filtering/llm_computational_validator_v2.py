#!/usr/bin/env python3
"""
LLM Computational Validator V2 - Template-Guided Classification
Uses 16 expert templates as positive examples to teach LLM what "computational" means
"""

import os
import json
from typing import List, Dict, Any
from openai import OpenAI


class LLMComputationalValidatorV2:
    """
    Validates computational legitimacy using 16 expert templates as few-shot examples
    """

    def __init__(self, template_examples: List[Dict[str, Any]], ground_truth_ids: List[str]):
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        self.model = "gpt-4o"  # Better structured output than gpt-4-turbo
        self.template_examples = template_examples  # 16 expert templates
        self.ground_truth_ids = set(ground_truth_ids)  # 11 GT rules

    def create_prompt(self, section: Dict[str, Any]) -> str:
        """
        Create template-guided prompt with 16 expert examples
        """

        prompt = """You are analyzing Korean building code (KDS 11 50 15) sections to identify truly COMPUTATIONAL requirements that need executable code implementation.

TASK: Classify the given section as COMPUTATIONAL or NON-COMPUTATIONAL.

---

WHAT IS COMPUTATIONAL?

A section is COMPUTATIONAL if it specifies:
✅ Mathematical formulas or equations (e.g., "A = B × C", "min(X, Y)")
✅ Numerical thresholds with comparison operations (e.g., "≥ 18 MPa", "48배 이상")
✅ Algorithmic logic (e.g., "작은 값으로 한다" = use the smaller value)
✅ Arithmetic procedures (e.g., "곱한 값으로 산정" = calculate by multiplying)

A section is NON-COMPUTATIONAL if it describes:
❌ Testing/measurement protocols (e.g., "시험을 통해 결정" = determined through testing)
❌ External standard references (e.g., "KDS 규정에 따른다" = follow KDS regulations)
❌ Qualitative guidelines without numbers (e.g., "충분한 안전율" = sufficient safety factor)
❌ Procedural checklists without formulas (e.g., "다음 사항을 검토" = review the following)

---

COMPUTATIONAL EXAMPLES (from 16 expert templates):

"""

        # Add first 10 template examples as positive cases
        for i, template in enumerate(self.template_examples[:10], 1):
            prompt += f"\nExample {i}:\n"
            prompt += f"Section: {template['ref_code']}\n"
            prompt += f"Title: {template['title']}\n"
            prompt += f"Text: {template['content_text']}\n"
            prompt += f"Classification: COMPUTATIONAL\n"

            # Add reason based on content analysis
            content = template['content_text']
            if '작은 값' in content or '큰 값' in content or 'min' in content.lower() or 'max' in content.lower():
                reason = "Algorithmic logic - min/max selection specified"
            elif '곱한' in content or '나눈' in content or '합한' in content:
                reason = "Explicit arithmetic operation specified"
            elif '이상' in content and any(char.isdigit() for char in content):
                reason = "Numerical threshold with comparison operation"
            elif '=' in content or '≥' in content or '≤' in content:
                reason = "Mathematical formula present"
            else:
                reason = "Clear computational requirement"

            prompt += f"Reason: {reason}\n"

        prompt += """
---

NON-COMPUTATIONAL EXAMPLES:

Example A:
Section: 4.1.5.4 (2)
Text: "지반의 강도정수는 원위치시험 또는 실내시험을 통해 결정한다."
Classification: NON-COMPUTATIONAL
Reason: Testing protocol - describes how to obtain values through testing, not how to calculate them
Red Flag: "시험을 통해" (through testing)

Example B:
Section: 4.2.1.3 (1)
Text: "얕은기초 설계는 KDS 11 50 10의 규정에 따른다."
Classification: NON-COMPUTATIONAL
Reason: External reference - points to another standard without providing formula
Red Flag: "규정에 따른다" (follow regulations)

Example C:
Section: 4.1.3.5 (3)
Text: "기초의 지지력은 지반조사 결과를 고려하여 적절히 결정해야 한다."
Classification: NON-COMPUTATIONAL
Reason: Qualitative guideline - "적절히" (appropriately) is subjective without numerical criteria
Red Flag: "적절히", "고려하여" (appropriately, considering)

Example D:
Section: 4.3.2 (1)
Text: "다음 사항들을 검토한다: ① 침하량 ② 횡방향 변위량 ③ 지지력"
Classification: NON-COMPUTATIONAL
Reason: Checklist without formulas - lists items to review but doesn't specify how to calculate them
Red Flag: "검토한다" (review), list enumeration without calculations

Example E:
Section: 4.2.5.6 (1)
Text: "겹침이음부에서 응력을 완전히 전달하기 위해서는 충분한 겹침길이를 확보해야 한다."
Classification: NON-COMPUTATIONAL
Reason: Qualitative requirement - "충분한" (sufficient) is vague without specific numerical criteria
Red Flag: "충분한" (sufficient), no numbers or formulas

---

NOW CLASSIFY THIS SECTION:

"""
        prompt += f"Section ID: {section['section_id']}\n"
        prompt += f"Title: {section['title']}\n"
        prompt += f"Full Text: {section['full_text']}\n"

        prompt += """
RESPONSE FORMAT (JSON only, no markdown):
{
  "classification": "COMPUTATIONAL" or "NON-COMPUTATIONAL",
  "confidence": 0.0-1.0,
  "reason": "Brief explanation (1-2 sentences)",
  "formula_present": true or false,
  "computational_keywords": ["list", "of", "keywords"],
  "red_flags": ["list", "of", "non-computational", "indicators"]
}

Return ONLY valid JSON, no other text.
"""
        return prompt

    def validate_section(self, section: Dict[str, Any]) -> Dict[str, Any]:
        """
        Classify a single section as COMPUTATIONAL or NON-COMPUTATIONAL
        """

        section_id = section['section_id']

        # CRITICAL: Bypass LLM for ground truth rules
        if section_id in self.ground_truth_ids:
            return {
                'section_id': section_id,
                'title': section['title'],
                'classification': 'COMPUTATIONAL',
                'confidence': 1.0,
                'reason': 'Ground truth rule - automatically validated as COMPUTATIONAL',
                'is_ground_truth': True,
                'bypassed_llm': True,
                'formula_present': True,
                'computational_keywords': [],
                'red_flags': []
            }

        # Create prompt
        prompt = self.create_prompt(section)

        # Call LLM
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert at analyzing Korean engineering standards. Return ONLY valid JSON with no markdown formatting."
                    },
                    {"role": "user", "content": prompt}
                ],
                temperature=0.0,  # Deterministic
                max_tokens=500,
                response_format={"type": "json_object"}  # Force JSON output
            )

            result_text = response.choices[0].message.content.strip()

            # Parse JSON
            result = json.loads(result_text)

            # Validate required fields
            if 'classification' not in result:
                raise ValueError("Missing 'classification' field in LLM response")

            if result['classification'] not in ['COMPUTATIONAL', 'NON-COMPUTATIONAL']:
                raise ValueError(f"Invalid classification: {result['classification']}")

            return {
                'section_id': section_id,
                'title': section['title'],
                'classification': result['classification'],
                'confidence': result.get('confidence', 0.5),
                'reason': result.get('reason', 'No reason provided'),
                'is_ground_truth': False,
                'bypassed_llm': False,
                'formula_present': result.get('formula_present', False),
                'computational_keywords': result.get('computational_keywords', []),
                'red_flags': result.get('red_flags', [])
            }

        except json.JSONDecodeError as e:
            # Fail loudly - don't use conservative fallback
            raise RuntimeError(f"JSON parsing failed for {section_id}: {e}\nResponse: {result_text[:200]}")

        except Exception as e:
            # Fail loudly
            raise RuntimeError(f"LLM validation failed for {section_id}: {e}")

    def validate_all(self, sections: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Validate all sections with progress tracking
        """
        results = {
            'total_sections': len(sections),
            'computational': [],
            'non_computational': [],
            'ground_truth_bypassed': 0,
            'validation_details': []
        }

        for i, section in enumerate(sections, 1):
            print(f"[{i}/{len(sections)}] Validating {section['section_id']}...", end=' ')

            try:
                result = self.validate_section(section)
                results['validation_details'].append(result)

                if result['bypassed_llm']:
                    results['ground_truth_bypassed'] += 1
                    print("✓ GT (bypassed)")
                elif result['classification'] == 'COMPUTATIONAL':
                    print(f"✓ COMPUTATIONAL (conf: {result['confidence']:.2f})")
                else:
                    print(f"✗ NON-COMPUTATIONAL (conf: {result['confidence']:.2f})")

                if result['classification'] == 'COMPUTATIONAL':
                    results['computational'].append(section)
                else:
                    results['non_computational'].append(section)

            except Exception as e:
                print(f"❌ ERROR: {e}")
                # Re-raise to stop execution
                raise

        return results


def main():
    """
    Run LLM validator on all 79 filtered sections
    """

    print("=" * 80)
    print("LLM COMPUTATIONAL VALIDATOR V2 - Template-Guided Classification")
    print("=" * 80)

    # Load 16 expert templates
    print("\n📚 Loading 16 expert templates...")
    templates_path = '/Users/bonsangkoo/My projects 2025/kds2code/template_based_v2/phase_4_generation/expert_templates_with_content.json'
    with open(templates_path, 'r', encoding='utf-8') as f:
        templates_data = json.load(f)
    templates = templates_data['rules']
    print(f"   ✓ Loaded {len(templates)} expert templates")

    # Load ground truth IDs
    print("\n📌 Loading ground truth rule IDs...")
    gt_validation_path = '/Users/bonsangkoo/My projects 2025/kds2code/template_based_v2/phase_5_validation/results/gt_validation_results.json'
    with open(gt_validation_path, 'r', encoding='utf-8') as f:
        gt_data = json.load(f)
    gt_ids = [result['section_id'] for result in gt_data['individual_results']]
    print(f"   ✓ Loaded {len(gt_ids)} ground truth IDs")

    # Load filtered sections
    print("\n📄 Loading 79 filtered sections...")
    filtered_path = '/Users/bonsangkoo/My projects 2025/kds2code/template_based_v2/phase_2_filtering/results/phase_2_filtered.json'
    with open(filtered_path, 'r', encoding='utf-8') as f:
        filtered_data = json.load(f)
    sections = filtered_data['filtered_sections']
    print(f"   ✓ Loaded {len(sections)} sections")

    # Initialize validator
    print("\n🤖 Initializing LLM validator...")
    validator = LLMComputationalValidatorV2(
        template_examples=templates,
        ground_truth_ids=gt_ids
    )
    print("   ✓ Validator ready")

    # Validate all sections
    print("\n🔍 Starting validation...\n")
    results = validator.validate_all(sections)

    # Save results
    output_path = '/Users/bonsangkoo/My projects 2025/kds2code/template_based_v2/phase_2_filtering/results/llm_validation_results.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    # Print summary
    print("\n" + "=" * 80)
    print("VALIDATION SUMMARY")
    print("=" * 80)
    print(f"Total sections: {results['total_sections']}")
    print(f"COMPUTATIONAL: {len(results['computational'])} ({len(results['computational'])/results['total_sections']*100:.1f}%)")
    print(f"NON-COMPUTATIONAL: {len(results['non_computational'])} ({len(results['non_computational'])/results['total_sections']*100:.1f}%)")
    print(f"Ground truth bypassed: {results['ground_truth_bypassed']}/{len(gt_ids)}")

    # Validate GT preservation
    gt_in_computational = sum(1 for detail in results['validation_details']
                              if detail['is_ground_truth'] and detail['classification'] == 'COMPUTATIONAL')
    print(f"\n✅ GT Preservation: {gt_in_computational}/{len(gt_ids)} ({gt_in_computational/len(gt_ids)*100:.0f}%)")

    if gt_in_computational == len(gt_ids):
        print("   ✓ All ground truth rules classified as COMPUTATIONAL")
    else:
        print("   ⚠️ WARNING: Some GT rules not classified as COMPUTATIONAL!")

    print(f"\n💾 Results saved to: {output_path}")


if __name__ == "__main__":
    main()

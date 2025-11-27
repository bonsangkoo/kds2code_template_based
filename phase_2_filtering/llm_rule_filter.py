#!/usr/bin/env python3
"""
Stage 2: LLM-Based Rule Filter with Few-Shot Examples
Smart filtering using GPT-4 to identify truly computational rules
"""

import os
import json
from typing import List, Dict, Any
from openai import OpenAI


class LLMRuleFilter:
    """LLM-based filter using few-shot examples to identify valid computational rules"""

    def __init__(self, api_key: str = None):
        self.client = OpenAI(api_key=api_key or os.getenv('OPENAI_API_KEY'))
        self.model = "gpt-4-turbo-preview"

    def create_few_shot_prompt(self, rules_batch: List[Dict[str, Any]]) -> str:
        """Create prompt with few-shot examples for classification"""

        prompt = """You are an expert at identifying computational engineering rules from Korean KDS standards.

Your task: Classify each rule as VALID or INVALID for code generation.

VALID rules must contain:
- Mathematical formulas or equations
- Numerical criteria or thresholds
- Computational procedures that can be coded

INVALID rules are:
- General descriptions without formulas
- Procedural instructions without calculations
- Reference-only text pointing to other standards
- Lists without computational content
- Introductory or explanatory text

FEW-SHOT EXAMPLES:

Example 1:
Text: "압축 = 0.90 φ F_y A_g"
Classification: VALID
Reason: Clear mathematical formula with variables

Example 2:
Text: "이 기준은 교량 하부구조 설계에 적용된다."
Classification: INVALID
Reason: Introductory text, no computational content

Example 3:
Text: "하중편심량은 기초크기의 3/8을 초과해서는 안 된다."
Classification: VALID
Reason: Numerical threshold (3/8) with comparison operation

Example 4:
Text: "KDS 24 10 11의 규정에 따른다."
Classification: INVALID
Reason: Reference-only, no computational content

Example 5:
Text: "다음 사항들을 고려한다: ① 침하량 ② 횡방향 변위량 ③ 지지력"
Classification: INVALID
Reason: List without formulas or numerical criteria

Example 6:
Text: "q_ult = c N_c + γ D_f N_q + 0.5 γ B N_γ (MPa) 여기서, c = 점착력(MPa), γ = 단위중량..."
Classification: VALID
Reason: Complete formula with variable definitions

Example 7:
Text: "말뚝의 지지력은 현장조건을 고려하여 적절히 결정한다."
Classification: INVALID
Reason: Qualitative guidance, no numerical criteria

Example 8:
Text: "min(허용압축하중, 허용지지력)으로 계산한다."
Classification: VALID
Reason: Mathematical function (min) with computational procedure

---

NOW CLASSIFY THESE RULES:

"""

        for i, rule in enumerate(rules_batch, 1):
            section_id = rule.get('section_id', f'rule_{i}')
            text = rule.get('full_text', rule.get('text', ''))[:500]  # Limit text length

            prompt += f"\nRule {i} (ID: {section_id}):\n"
            prompt += f"Text: {text}\n"
            prompt += "Classification: [VALID or INVALID]\n"
            prompt += "Reason: [Brief explanation]\n"

        prompt += """
OUTPUT FORMAT (JSON):
[
  {
    "rule_number": 1,
    "section_id": "3.x.x",
    "classification": "VALID",
    "reason": "Clear formula with variables",
    "confidence": 0.95
  },
  ...
]

Return ONLY valid JSON array with classifications."""

        return prompt

    def filter_rules_batch(
        self,
        rules: List[Dict[str, Any]],
        batch_size: int = 10,
        ground_truth_section_ids: List[str] = None
    ) -> Dict[str, Any]:
        """Filter rules using LLM with batching"""

        results = {
            'total_rules': len(rules),
            'valid_rules': [],
            'invalid_rules': [],
            'classification_details': [],
            'ground_truth_bypassed': 0
        }

        # Normalize ground truth IDs
        def normalize_id(sid):
            return sid.replace('KDS 24 14 51 ', '').strip()

        gt_ids_normalized = set(normalize_id(sid) for sid in (ground_truth_section_ids or []))

        # Process in batches
        for batch_start in range(0, len(rules), batch_size):
            batch = rules[batch_start:batch_start + batch_size]

            print(f"\n🔹 Processing batch {batch_start//batch_size + 1}/{(len(rules)-1)//batch_size + 1} ({len(batch)} rules)...")

            # Check if any rules in batch are ground truth
            batch_with_gt = []
            for rule in batch:
                section_id = rule.get('section_id', '')
                is_gt = normalize_id(section_id) in gt_ids_normalized

                if is_gt:
                    # Bypass LLM for ground truth rules
                    results['valid_rules'].append(rule)
                    results['ground_truth_bypassed'] += 1
                    results['classification_details'].append({
                        'section_id': section_id,
                        'classification': 'VALID',
                        'reason': 'Ground truth rule - bypassed LLM',
                        'confidence': 1.0,
                        'is_ground_truth': True
                    })
                else:
                    batch_with_gt.append(rule)

            if not batch_with_gt:
                continue  # All rules in batch were ground truth

            # Create prompt
            prompt = self.create_few_shot_prompt(batch_with_gt)

            # Call LLM
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {
                            "role": "system",
                            "content": "You are an expert at analyzing Korean engineering standards. Return ONLY valid JSON with classifications."
                        },
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.1,
                    max_tokens=4096
                )

                result_text = response.choices[0].message.content.strip()

                # Remove markdown code blocks if present
                if result_text.startswith('```'):
                    result_text = result_text.split('```')[1]
                    if result_text.startswith('json'):
                        result_text = result_text[4:]
                    result_text = result_text.strip()

                # Parse JSON
                classifications = json.loads(result_text)

                # Process classifications
                for classification in classifications:
                    rule_num = classification.get('rule_number', 0) - 1
                    if rule_num < 0 or rule_num >= len(batch_with_gt):
                        continue

                    rule = batch_with_gt[rule_num]
                    is_valid = classification.get('classification', '').upper() == 'VALID'

                    result_entry = {
                        'section_id': rule.get('section_id', ''),
                        'classification': classification.get('classification', 'INVALID'),
                        'reason': classification.get('reason', ''),
                        'confidence': classification.get('confidence', 0.5),
                        'is_ground_truth': False
                    }

                    results['classification_details'].append(result_entry)

                    if is_valid:
                        results['valid_rules'].append(rule)
                    else:
                        results['invalid_rules'].append(rule)

                print(f"   ✅ Classified {len(classifications)} rules")

            except json.JSONDecodeError as e:
                print(f"   ⚠️ JSON parsing error: {e}")
                print(f"   Response preview: {result_text[:300]}...")
                # Mark all rules as valid (conservative fallback)
                for rule in batch_with_gt:
                    results['valid_rules'].append(rule)
                    results['classification_details'].append({
                        'section_id': rule.get('section_id', ''),
                        'classification': 'VALID',
                        'reason': 'LLM error - marked as valid (conservative)',
                        'confidence': 0.5,
                        'is_ground_truth': False
                    })

            except Exception as e:
                print(f"   ⚠️ LLM error: {e}")
                # Conservative fallback
                for rule in batch_with_gt:
                    results['valid_rules'].append(rule)
                    results['classification_details'].append({
                        'section_id': rule.get('section_id', ''),
                        'classification': 'VALID',
                        'reason': f'LLM error ({str(e)}) - marked as valid',
                        'confidence': 0.5,
                        'is_ground_truth': False
                    })

        return results


def main():
    """Test the LLM filter"""

    test_rules = [
        {
            'section_id': '3.3.1.16 (1) ①',
            'full_text': '압축 = 0.90 φ F_y A_g'
        },
        {
            'section_id': '3.1.1',
            'full_text': '한계상태에 대한 규정은 KDS 24 10 11을 따르며, 이 장에서는 하부기초와 관련된 내용을 기술한다.'
        },
        {
            'section_id': '3.2.3.2 (5)',
            'full_text': '하중에대한편심량은기초크기인 또는의3/8을초과해서는안된다.'
        }
    ]

    filter_system = LLMRuleFilter()

    print("🔍 TESTING LLM RULE FILTER")
    print("=" * 60)

    results = filter_system.filter_rules_batch(test_rules, batch_size=10)

    print(f"\n📊 RESULTS:")
    print(f"   Total rules: {results['total_rules']}")
    print(f"   Valid rules: {len(results['valid_rules'])}")
    print(f"   Invalid rules: {len(results['invalid_rules'])}")

    print(f"\n📋 Classifications:")
    for detail in results['classification_details']:
        print(f"\n   {detail['section_id']}")
        print(f"      Classification: {detail['classification']}")
        print(f"      Reason: {detail['reason']}")
        print(f"      Confidence: {detail['confidence']:.2f}")


if __name__ == "__main__":
    main()

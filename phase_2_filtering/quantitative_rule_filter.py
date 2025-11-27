#!/usr/bin/env python3
"""
Quantitative Rule Filter for Template-Based System
Intelligently filters KDS PDF text to identify valid, computable engineering rules
"""

import re
import json
from typing import List, Dict, Any, Tuple
from pathlib import Path
import statistics

class QuantitativeRuleFilter:
    """Filter for identifying valid, computable rules from KDS PDF text"""

    def __init__(self):
        self.quantitative_indicators = [
            # Mathematical operators
            '=', '≤', '≥', '<', '>', '±', '∑', '∏',
            # Mathematical functions
            'min', 'max', 'sqrt', 'sin', 'cos', 'tan',
            # Calculation terms
            '계산', '산정', '구하', '결정', '판단',
            # Numerical expressions
            r'\d+\.?\d*', r'\d+/\d+', r'\d+%'
        ]

        self.exclusion_patterns = [
            # Non-quantitative content (reduced - removed table/figure patterns)
            r'^[가-힣\s]*이\s*기준은',  # "이 기준은..."
            r'^[가-힣\s]*참고',        # Reference sections
            r'^[가-힣\s]*적용.*범위',  # Application range sections only
            r'페이지\s*\d+', r'Page\s*\d+',  # Page numbers
            # Procedural instructions
            r'다음.*순서로\s*수행', r'절차는\s*다음과\s*같다',  # More specific
            # Qualitative guidelines (more specific)
            r'적절히.*선택', r'충분히.*확인',
            # Reference-only text patterns
            r'KDS\s+\d+\s+\d+\s+\d+.*규정.*따른다',  # References to other standards
            r'표\s+\d+\.\d+-\d+.*따른다',  # References to tables only
            r'^다음.*고려한다\s*[:：]?\s*[①②③④⑤⑥]',  # Lists without formulas
            r'^다음.*사항.*고려한다',  # Consideration lists
            # List-only patterns (no computational content)
            r'^[①②③④⑤⑥]\s*[가-힣\s]+\s*$',  # Single circle items with just Korean text
        ]

        self.mathematical_patterns = [
            r'[=≤≥<>]',  # Comparison operators
            r'\d+\.?\d*\s*[×\*\/]\s*\d+',  # Multiplication/division
            r'\d+\.?\d*\s*[±+\-]\s*\d+',   # Addition/subtraction
            r'min\s*\(', r'max\s*\(',       # Min/max functions
            r'\(\s*\d+\.?\d*\s*\)',         # Parenthetical numbers
            r'\d+\.?\d*\s*mm', r'\d+\.?\d*\s*m',  # Units
            r'\d+\.?\d*\s*kN', r'\d+\.?\d*\s*MPa'  # Engineering units
        ]

        # Load 64 manual rules as reference for valid rules
        self.reference_rules = self._load_reference_rules()

    def _load_reference_rules(self) -> List[Dict[str, Any]]:
        """Load 64 manual rules as reference for valid rule patterns"""
        try:
            # Try to load from existing datasets
            datasets_path = Path(__file__).parent.parent.parent / "few_shot_learning_v3/Phase_0_Data_Preprocessing/datasets/stratified"
            train_path = datasets_path / "train_enhanced_64_rules.json"

            if train_path.exists():
                with open(train_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return data.get('rules', [])
        except Exception as e:
            print(f"Warning: Could not load reference rules: {e}")

        return []

    def is_quantitative_rule(self, text: str, section_id: str = '', is_ground_truth: bool = False) -> Tuple[bool, Dict[str, Any]]:
        """
        Determine if text represents a valid quantitative rule

        Args:
            text: Text to analyze
            section_id: Section ID for fixing malformed entries
            is_ground_truth: If True, bypass filtering (trusted ground truth)

        Returns:
            (is_quantitative, analysis_details)
        """
        analysis = {
            'text_length': len(text),
            'has_mathematical_content': False,
            'has_quantitative_indicators': False,
            'exclusion_triggered': False,
            'mathematical_patterns_found': [],
            'quantitative_indicators_found': [],
            'exclusion_reasons': [],
            'confidence_score': 0.0,
            'has_clear_formula': False,
            'is_ground_truth': is_ground_truth
        }

        # Bypass filtering for ground truth rules
        if is_ground_truth:
            analysis['confidence_score'] = 1.0
            analysis['exclusion_reasons'].append('Ground truth rule - bypassed filtering')
            return True, analysis

        # Fix malformed section IDs (e.g., "3	1.13" → "3.1.13")
        if section_id and '\t' in section_id:
            analysis['exclusion_reasons'].append(f'Malformed section ID: {repr(section_id)}')
            return False, analysis

        # Check for clear mathematical formulas first (before length check)
        has_equals = bool(re.search(r'=', text))
        has_numbers = bool(re.search(r'\d+\.?\d*', text))
        has_multiplication = bool(re.search(r'[×\*]', text))
        has_variable_assignment = bool(re.search(r'[a-zA-Z_]\w*\s*=\s*', text))
        has_greek_or_variables = bool(re.search(r'[φψΦΨαβγδεζηθλμνξπρστυχω]|[A-Z]_[a-z]', text))

        # STRICTER: Formula = has equals sign AND at least 2 mathematical components
        # (numbers, variables, operators)
        math_component_count = sum([
            has_numbers,
            has_greek_or_variables,
            has_multiplication,
            bool(re.search(r'[+\-÷/]', text))  # Other operators
        ])

        is_clear_formula = has_equals and math_component_count >= 2
        analysis['has_clear_formula'] = is_clear_formula

        # Check minimum length - BUT allow if it's a clear formula
        if len(text) < 10:
            # Too short to be anything useful
            analysis['exclusion_reasons'].append('Text too short (< 10 chars)')
            return False, analysis

        # Short text (10-80 chars) - ONLY allow if clear formula
        if len(text) < 80:
            if not is_clear_formula:
                analysis['exclusion_reasons'].append(f'Short text ({len(text)} chars) without clear formula')
                return False, analysis
            # else: allow - it has a clear formula

        if len(text) > 8000:
            # Very long sections are likely entire chapters, not individual rules
            analysis['exclusion_reasons'].append('Text too long (> 8000 chars, likely multi-rule section)')
            return False, analysis

        # Check exclusion patterns
        for pattern in self.exclusion_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                analysis['exclusion_triggered'] = True
                analysis['exclusion_reasons'].append(f'Exclusion pattern: {pattern}')

        # Check for mathematical patterns
        for pattern in self.mathematical_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                analysis['has_mathematical_content'] = True
                analysis['mathematical_patterns_found'].extend(matches)

        # Check for quantitative indicators
        for indicator in self.quantitative_indicators:
            if re.search(indicator, text, re.IGNORECASE):
                analysis['has_quantitative_indicators'] = True
                analysis['quantitative_indicators_found'].append(indicator)

        # Calculate confidence score
        score = 0.0

        # Positive indicators
        if analysis['has_mathematical_content']:
            score += 0.4
        if analysis['has_quantitative_indicators']:
            score += 0.3
        if is_clear_formula:
            score += 0.5  # STRONG BONUS for clear formulas
        if len(analysis['mathematical_patterns_found']) >= 3:
            score += 0.2  # Require 3+ patterns
        if 80 <= len(text) <= 2000:  # Optimal length range
            score += 0.1
        # Short formulas are OK - don't penalize if clear formula
        if len(text) < 80 and is_clear_formula:
            score += 0.3  # Bonus for concise formulas

        # Negative indicators
        if analysis['exclusion_triggered']:
            score -= 0.6  # More aggressive penalty for exclusion patterns
        if len(text) < 80 and not is_clear_formula:
            # Already filtered out above, but just in case
            score -= 0.5
        if len(text) > 8000:
            score -= 0.6  # Penalize very long sections

        # Reference-only content detection
        if re.search(r'KDS\s+\d+.*따른다', text) and not is_clear_formula:
            score -= 0.5
            analysis['exclusion_reasons'].append('Reference-only text (no formula)')

        analysis['confidence_score'] = max(0.0, min(1.0, score))

        # Decision logic: need EITHER high confidence OR clear formula
        is_quantitative = (
            (analysis['confidence_score'] >= 0.6 or is_clear_formula) and
            (analysis['has_mathematical_content'] or is_clear_formula) and
            not analysis['exclusion_triggered']
        )

        return is_quantitative, analysis

    def filter_pdf_sections(self, pdf_sections: List[Dict[str, Any]], ground_truth_section_ids: List[str] = None) -> Dict[str, Any]:
        """
        Filter PDF sections to identify valid quantitative rules

        Args:
            pdf_sections: List of extracted PDF sections with text
            ground_truth_section_ids: List of section IDs that should bypass filtering

        Returns:
            Filtering results with valid rules and statistics
        """
        results = {
            'total_sections': len(pdf_sections),
            'valid_quantitative_rules': [],
            'rejected_sections': [],
            'filtering_statistics': {
                'valid_count': 0,
                'rejected_count': 0,
                'avg_confidence_valid': 0.0,
                'avg_confidence_rejected': 0.0,
                'common_rejection_reasons': {},
                'ground_truth_bypassed': 0
            }
        }

        valid_confidences = []
        rejected_confidences = []

        # Normalize ground truth IDs for comparison
        def normalize_id(sid):
            return sid.replace('KDS 24 14 51 ', '').strip()

        gt_ids_normalized = set(normalize_id(sid) for sid in (ground_truth_section_ids or []))

        for i, section in enumerate(pdf_sections):
            # Get text from various possible fields
            text = section.get('full_text', section.get('text', section.get('pdf_text', '')))
            enhanced_text = section.get('enhanced_text', text)  # Get enhanced_text or fall back to text
            # Preserve hierarchical section_id (e.g., "3.3.1.16 (2) ①")
            section_id = section.get('section_id', section.get('ref_code', f'section_{i}'))

            # Check if this is a ground truth rule
            is_ground_truth = normalize_id(section_id) in gt_ids_normalized

            is_valid, analysis = self.is_quantitative_rule(text, section_id, is_ground_truth)

            if is_ground_truth and is_valid:
                results['filtering_statistics']['ground_truth_bypassed'] += 1

            section_result = {
                'section_id': section_id,
                'text': text[:200] + "..." if len(text) > 200 else text,
                'full_text': text,
                'enhanced_text': enhanced_text,  # Include enhanced_text field
                'analysis': analysis,
                'is_valid': is_valid
            }

            if is_valid:
                results['valid_quantitative_rules'].append(section_result)
                valid_confidences.append(analysis['confidence_score'])
            else:
                results['rejected_sections'].append(section_result)
                rejected_confidences.append(analysis['confidence_score'])

                # Count rejection reasons
                for reason in analysis['exclusion_reasons']:
                    if reason not in results['filtering_statistics']['common_rejection_reasons']:
                        results['filtering_statistics']['common_rejection_reasons'][reason] = 0
                    results['filtering_statistics']['common_rejection_reasons'][reason] += 1

        # Calculate statistics
        results['filtering_statistics']['valid_count'] = len(results['valid_quantitative_rules'])
        results['filtering_statistics']['rejected_count'] = len(results['rejected_sections'])

        if valid_confidences:
            results['filtering_statistics']['avg_confidence_valid'] = statistics.mean(valid_confidences)

        if rejected_confidences:
            results['filtering_statistics']['avg_confidence_rejected'] = statistics.mean(rejected_confidences)

        return results

    def compare_with_reference_rules(self, filtered_rules: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Compare filtered rules with the 64 reference manual rules

        Args:
            filtered_rules: Rules identified by filtering

        Returns:
            Comparison analysis
        """
        comparison = {
            'reference_rule_count': len(self.reference_rules),
            'filtered_rule_count': len(filtered_rules),
            'potential_matches': [],
            'coverage_analysis': {
                'estimated_coverage': 0.0,
                'potential_new_discoveries': 0,
                'quality_assessment': 'Unknown'
            }
        }

        if not self.reference_rules:
            comparison['coverage_analysis']['quality_assessment'] = 'Cannot assess - no reference rules loaded'
            return comparison

        # Simple text similarity check for potential matches
        for filtered_rule in filtered_rules:
            filtered_text = filtered_rule['full_text'].lower()

            best_match = None
            best_similarity = 0.0

            for ref_rule in self.reference_rules:
                ref_text = ref_rule.get('title', '').lower()

                # Simple word overlap similarity
                filtered_words = set(filtered_text.split())
                ref_words = set(ref_text.split())

                if len(filtered_words) > 0 and len(ref_words) > 0:
                    overlap = len(filtered_words.intersection(ref_words))
                    similarity = overlap / min(len(filtered_words), len(ref_words))

                    if similarity > best_similarity:
                        best_similarity = similarity
                        best_match = ref_rule

            if best_similarity > 0.3:  # Potential match threshold
                comparison['potential_matches'].append({
                    'filtered_rule': filtered_rule['section_id'],
                    'reference_rule': best_match.get('ref_code', 'Unknown'),
                    'similarity_score': best_similarity,
                    'reference_title': best_match.get('title', 'Unknown')
                })

        # Estimate coverage
        unique_matches = len(set(match['reference_rule'] for match in comparison['potential_matches']))
        if len(self.reference_rules) > 0:
            comparison['coverage_analysis']['estimated_coverage'] = unique_matches / len(self.reference_rules)

        # Assess quality
        coverage = comparison['coverage_analysis']['estimated_coverage']
        if coverage >= 0.8:
            comparison['coverage_analysis']['quality_assessment'] = 'Excellent'
        elif coverage >= 0.6:
            comparison['coverage_analysis']['quality_assessment'] = 'Good'
        elif coverage >= 0.4:
            comparison['coverage_analysis']['quality_assessment'] = 'Fair'
        else:
            comparison['coverage_analysis']['quality_assessment'] = 'Poor'

        # Potential new discoveries
        comparison['coverage_analysis']['potential_new_discoveries'] = (
            len(filtered_rules) - len(comparison['potential_matches'])
        )

        return comparison

    def save_filtering_results(self, results: Dict[str, Any], output_path: Path) -> None:
        """Save filtering results to JSON file"""
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # Prepare results for JSON serialization
        serializable_results = {
            'filtering_metadata': {
                'filter_version': '1.0',
                'total_sections_processed': results['total_sections'],
                'valid_rules_found': results['filtering_statistics']['valid_count'],
                'rejection_rate': results['filtering_statistics']['rejected_count'] / results['total_sections'] if results['total_sections'] > 0 else 0
            },
            'valid_quantitative_rules': results['valid_quantitative_rules'],
            'filtering_statistics': results['filtering_statistics'],
            'sample_rejected_sections': results['rejected_sections'][:10]  # Save first 10 for review
        }

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(serializable_results, f, ensure_ascii=False, indent=2)

        print(f"Filtering results saved to {output_path}")

def main():
    """Test the quantitative rule filter"""
    filter_system = QuantitativeRuleFilter()

    # Test with sample text
    test_texts = [
        "말뚝기초의 축방향 허용지지력은 min(허용압축하중, 허용지지력)으로 계산한다.",  # Valid
        "이 기준은 교량 하부구조 설계에 적용된다.",  # Invalid - introductory
        "하중편심량은 기초크기의 3/8을 초과해서는 안 된다.",  # Valid
        "적절한 공사비로 말뚝을 사용할 수 있다.",  # Invalid - qualitative
        "∑ v_zd - (a' × α_a,d + b' × α_b,d)/3 ≥ 0",  # Valid - mathematical
    ]

    print("🔍 TESTING QUANTITATIVE RULE FILTER")
    print("=" * 60)

    for i, text in enumerate(test_texts, 1):
        is_valid, analysis = filter_system.is_quantitative_rule(text)

        print(f"\nTest {i}: {text[:50]}...")
        print(f"Valid: {is_valid}")
        print(f"Confidence: {analysis['confidence_score']:.2f}")
        print(f"Mathematical content: {analysis['has_mathematical_content']}")
        print(f"Exclusions: {analysis['exclusion_reasons']}")

if __name__ == "__main__":
    main()
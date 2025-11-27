#!/usr/bin/env python3
"""
Rule Validator: Quality checks for extracted rules

Implements lessons learned from template_based to avoid:
- Boundary bleeding (content mixing)
- Truncated text (incomplete extraction)
- Orphaned subclauses (missing parent relationships)
- Suspicious length rules (too long/too short)
"""

import re
from typing import List, Dict, Any, Tuple
from collections import defaultdict


class RuleValidator:
    """Validate extraction quality"""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.warnings = []
        self.errors = []

        # Quality thresholds
        self.min_text_length = config.get('extraction', {}).get('validation', {}).get('min_text_length', 10)
        self.max_text_length = config.get('extraction', {}).get('validation', {}).get('max_text_length', 3000)
        self.allow_short_if_has_numbers = config.get('extraction', {}).get('validation', {}).get('allow_short_if_has_numbers', True)

    def validate_all(self, rules: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Run all validation checks

        Returns:
            {
                'valid': bool,
                'total_rules': int,
                'warnings': List[str],
                'errors': List[str],
                'quality_score': float  # 0.0 to 1.0
            }
        """
        self.warnings = []
        self.errors = []

        print("=" * 80)
        print("PHASE 0 EXTRACTION QUALITY VALIDATION")
        print("=" * 80)
        print(f"\nTotal rules extracted: {len(rules)}")
        print("\nRunning quality checks...\n")

        # Check 1: Hierarchical consistency (no orphans)
        print("✓ Check 1: Hierarchical consistency (no orphaned subclauses)")
        orphan_count = self._check_no_orphans(rules)

        # Check 2: Length sanity checks
        print("✓ Check 2: Length sanity checks (too short/too long)")
        length_issues = self._check_length_sanity(rules)

        # Check 3: Content mixing detection
        print("✓ Check 3: Content mixing detection (boundary bleeding)")
        mixing_issues = self._check_content_mixing(rules)

        # Check 4: Truncation detection
        print("✓ Check 4: Truncation detection (incomplete extraction)")
        truncation_issues = self._check_truncation(rules)

        # Check 5: Duplicate detection
        print("✓ Check 5: Duplicate section IDs")
        duplicate_count = self._check_duplicates(rules)

        # Calculate quality score
        total_issues = len(self.errors) + len(self.warnings)
        quality_score = max(0.0, 1.0 - (total_issues / len(rules))) if rules else 0.0

        # Print summary
        print("\n" + "=" * 80)
        print("VALIDATION SUMMARY")
        print("=" * 80)
        print(f"Total rules: {len(rules)}")
        print(f"Errors: {len(self.errors)}")
        print(f"Warnings: {len(self.warnings)}")
        print(f"Quality score: {quality_score:.1%}")
        print()

        if self.errors:
            print("ERRORS:")
            for error in self.errors:
                print(f"  ✗ {error}")
            print()

        if self.warnings:
            print("WARNINGS:")
            for warning in self.warnings[:10]:  # Show first 10
                print(f"  ⚠ {warning}")
            if len(self.warnings) > 10:
                print(f"  ... and {len(self.warnings) - 10} more warnings")
            print()

        return {
            'valid': len(self.errors) == 0,
            'total_rules': len(rules),
            'warnings': self.warnings,
            'errors': self.errors,
            'quality_score': quality_score,
            'checks': {
                'orphan_count': orphan_count,
                'length_issues': length_issues,
                'mixing_issues': mixing_issues,
                'truncation_issues': truncation_issues,
                'duplicate_count': duplicate_count
            }
        }

    def _check_no_orphans(self, rules: List[Dict[str, Any]]) -> int:
        """
        Check all children have parents in hierarchy

        Hierarchy: 4.1.1 → 4.1.1.1 → (1) → ① → 가
        """
        rule_ids = set(r['section_id'] for r in rules)
        orphan_count = 0

        for rule in rules:
            section_id = rule['section_id']
            parent_id = self._get_parent_section_id(section_id)

            if parent_id and parent_id not in rule_ids:
                self.warnings.append(
                    f"Orphan rule: {section_id} (parent {parent_id} missing)"
                )
                orphan_count += 1

        if orphan_count == 0:
            print(f"  ✓ No orphaned subclauses found")
        else:
            print(f"  ⚠ Found {orphan_count} orphaned subclauses")

        return orphan_count

    def _check_length_sanity(self, rules: List[Dict[str, Any]]) -> int:
        """Check for suspiciously short or long rules"""
        issue_count = 0

        for rule in rules:
            section_id = rule['section_id']
            text = rule['full_text']
            text_len = len(text)

            # Too short?
            if text_len < self.min_text_length:
                self.warnings.append(
                    f"Too short: {section_id} ({text_len} chars)"
                )
                issue_count += 1

            # Too short but might be valid if has numbers
            elif text_len < 50:
                if self.allow_short_if_has_numbers:
                    has_numbers = bool(re.search(r'\d', text))
                    if not has_numbers:
                        self.warnings.append(
                            f"Short without numbers: {section_id} ({text_len} chars)"
                        )
                        issue_count += 1

            # Too long? (potential boundary bleeding)
            if text_len > self.max_text_length:
                self.warnings.append(
                    f"Suspiciously long: {section_id} ({text_len} chars) - possible boundary bleeding"
                )
                issue_count += 1

        if issue_count == 0:
            print(f"  ✓ All rules have reasonable length")
        else:
            print(f"  ⚠ Found {issue_count} length issues")

        return issue_count

    def _check_content_mixing(self, rules: List[Dict[str, Any]]) -> int:
        """
        Detect potential content mixing

        Heuristics:
        - Rule > 3000 chars (likely multiple sections)
        - Title contains multiple section markers
        """
        issue_count = 0

        for rule in rules:
            section_id = rule['section_id']
            title = rule.get('title', '')
            text = rule['full_text']

            # Check for multiple section markers in text (excluding the main one)
            # This might indicate content from other sections leaked in
            section_markers = re.findall(r'\d+\.\d+\.\d+\.\d+', text)
            if len(section_markers) > 3:  # Allow some mentions, but too many is suspicious
                self.warnings.append(
                    f"Multiple section IDs in text: {section_id} ({len(section_markers)} markers)"
                )
                issue_count += 1

        if issue_count == 0:
            print(f"  ✓ No content mixing detected")
        else:
            print(f"  ⚠ Found {issue_count} potential content mixing issues")

        return issue_count

    def _check_truncation(self, rules: List[Dict[str, Any]]) -> int:
        """
        Detect potential truncation

        Heuristics:
        - Text ends mid-sentence (no period, no closing marker)
        - Text suspiciously short for a complex section
        """
        issue_count = 0

        for rule in rules:
            section_id = rule['section_id']
            text = rule['full_text'].strip()

            # Check if ends abruptly (not with period, colon, or closing parenthesis)
            if len(text) > 20:  # Only check reasonably long text
                if not re.search(r'[.:\)]$', text):
                    self.warnings.append(
                        f"Possible truncation: {section_id} (ends with '{text[-10:]}')"
                    )
                    issue_count += 1

        if issue_count == 0:
            print(f"  ✓ No truncation detected")
        else:
            print(f"  ⚠ Found {issue_count} potential truncation issues")

        return issue_count

    def _check_duplicates(self, rules: List[Dict[str, Any]]) -> int:
        """Check for duplicate section IDs"""
        section_ids = [r['section_id'] for r in rules]
        duplicates = [sid for sid in section_ids if section_ids.count(sid) > 1]
        unique_duplicates = set(duplicates)

        for dup_id in unique_duplicates:
            self.errors.append(f"Duplicate section ID: {dup_id}")

        if len(unique_duplicates) == 0:
            print(f"  ✓ No duplicate section IDs")
        else:
            print(f"  ✗ Found {len(unique_duplicates)} duplicate section IDs")

        return len(unique_duplicates)

    def _get_parent_section_id(self, section_id: str) -> str:
        """
        Get parent section ID in hierarchy

        Examples:
            4.1.1.1 (1) ① 가 → 4.1.1.1 (1) ①
            4.1.1.1 (1) ① → 4.1.1.1 (1)
            4.1.1.1 (1) → 4.1.1.1
            4.1.1.1 → 4.1.1
        """
        # Remove trailing subclauses (가/나/다)
        if re.search(r'[가-힣]$', section_id):
            return section_id.rsplit(' ', 1)[0]

        # Remove trailing circles (①-⑳)
        if re.search(r'[①-⑳]$', section_id):
            return section_id.rsplit(' ', 1)[0]

        # Remove trailing paragraphs ((1), (2), etc)
        if re.search(r'\(\d+\)$', section_id):
            return section_id.rsplit(' ', 1)[0]

        # Remove last numeric segment (4.1.1.1 → 4.1.1)
        parts = section_id.split('.')
        if len(parts) > 2:
            return '.'.join(parts[:-1])

        return None  # Top-level section has no parent

    def check_ground_truth_recall(
        self,
        extracted_rules: List[Dict[str, Any]],
        gt_section_ids: List[str]
    ) -> Dict[str, Any]:
        """
        Check how many GT rules were extracted

        Args:
            extracted_rules: List of extracted rule dicts
            gt_section_ids: List of expected section IDs from config

        Returns:
            {
                'recall': float,  # 0.0 to 1.0
                'found': List[str],  # GT rules found
                'missing': List[str],  # GT rules missing
                'total_gt': int
            }
        """
        extracted_ids = set(r['section_id'] for r in extracted_rules)

        found = []
        missing = []

        for gt_id in gt_section_ids:
            if gt_id in extracted_ids:
                found.append(gt_id)
            else:
                missing.append(gt_id)

        recall = len(found) / len(gt_section_ids) if gt_section_ids else 0.0

        print("\n" + "=" * 80)
        print("GROUND TRUTH RECALL")
        print("=" * 80)
        print(f"Total GT rules: {len(gt_section_ids)}")
        print(f"Found: {len(found)} ({recall:.1%})")
        print(f"Missing: {len(missing)}")

        if missing:
            print("\nMissing GT rules:")
            for mid in missing:
                print(f"  ✗ {mid}")
        else:
            print("\n✓ All GT rules found!")

        print()

        return {
            'recall': recall,
            'found': found,
            'missing': missing,
            'total_gt': len(gt_section_ids)
        }


if __name__ == "__main__":
    # Test with sample data
    sample_rules = [
        {
            'section_id': '4.1.1',
            'title': 'Test section',
            'full_text': 'This is a test rule with sufficient length.',
            'level': 'subsection'
        },
        {
            'section_id': '4.1.1.1 (1)',
            'title': 'Child section',
            'full_text': 'Valid child with parent 4.1.1',
            'level': 'paragraph'
        }
    ]

    config = {
        'extraction': {
            'validation': {
                'min_text_length': 10,
                'max_text_length': 3000,
                'allow_short_if_has_numbers': True
            }
        }
    }

    validator = RuleValidator(config)
    result = validator.validate_all(sample_rules)

    print(f"\nValidation result: {result}")

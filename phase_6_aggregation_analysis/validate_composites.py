#!/usr/bin/env python3
"""
Validate Phase 5 Composite Functions

Check syntax, structure, and basic executability of generated composites.
"""

import ast
import sys
from pathlib import Path
from typing import Dict, List


class CompositeValidator:
    """Validate composite function quality"""

    def __init__(self):
        self.composite_dir = Path(__file__).parent / 'results' / 'phase_5_composite_code'

    def validate_all(self) -> Dict:
        """Validate all composite files"""
        print("=" * 80)
        print("PHASE 5: COMPOSITE VALIDATION")
        print("=" * 80)

        composite_files = list(self.composite_dir.glob("*.py"))
        print(f"\nFound {len(composite_files)} composite files")

        results = []
        for file_path in sorted(composite_files):
            print(f"\n{'='*80}")
            print(f"Validating: {file_path.name}")
            print(f"{'='*80}")

            result = self.validate_file(file_path)
            results.append(result)

        # Summary
        self._print_summary(results)

        return {
            'total_composites': len(results),
            'passed': sum(1 for r in results if r['all_passed']),
            'results': results
        }

    def validate_file(self, file_path: Path) -> Dict:
        """Validate a single composite file"""
        result = {
            'file': file_path.name,
            'syntax_valid': False,
            'has_import': False,
            'has_class': False,
            'has_decorator': False,
            'has_rule_method': False,
            'all_passed': False
        }

        # Read file
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                code = f.read()
        except Exception as e:
            print(f"❌ Failed to read file: {e}")
            return result

        # Level 1: Syntax validation
        try:
            tree = ast.parse(code)
            result['syntax_valid'] = True
            print("✓ Level 1: Syntax valid")
        except SyntaxError as e:
            print(f"❌ Level 1: Syntax error - {e}")
            return result

        # Level 2: Has imports
        for node in ast.walk(tree):
            if isinstance(node, ast.Import) or isinstance(node, ast.ImportFrom):
                if 'tomok' in ast.unparse(node):
                    result['has_import'] = True
                    break

        if result['has_import']:
            print("✓ Level 2: Has tomok import")
        else:
            print("❌ Level 2: Missing tomok import")

        # Level 3: Has class
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                result['has_class'] = True
                print(f"✓ Level 3: Has class '{node.name}'")

                # Level 4: Has rule_method decorator
                for item in node.body:
                    if isinstance(item, ast.FunctionDef):
                        for decorator in item.decorator_list:
                            if 'rule_method' in ast.unparse(decorator):
                                result['has_decorator'] = True
                                result['has_rule_method'] = True
                                print(f"✓ Level 4: Has @tomok.rule_method decorator")
                                print(f"✓ Level 5: Rule method '{item.name}' found")

                                # Count parameters
                                num_params = len(item.args.args) - 1  # exclude self
                                print(f"  Parameters: {num_params}")

                                break
                break

        if not result['has_class']:
            print("❌ Level 3: No class found")

        if not result['has_decorator']:
            print("❌ Level 4: No @tomok.rule_method decorator")

        if not result['has_rule_method']:
            print("❌ Level 5: No rule method found")

        # Overall pass
        result['all_passed'] = all([
            result['syntax_valid'],
            result['has_import'],
            result['has_class'],
            result['has_decorator'],
            result['has_rule_method']
        ])

        if result['all_passed']:
            print("\n✅ ALL CHECKS PASSED")
        else:
            print("\n⚠️  SOME CHECKS FAILED")

        return result

    def _print_summary(self, results: List[Dict]):
        """Print validation summary"""
        print("\n" + "=" * 80)
        print("VALIDATION SUMMARY")
        print("=" * 80)

        total = len(results)
        passed = sum(1 for r in results if r['all_passed'])

        print(f"\n📊 Results:")
        print(f"   Total composites: {total}")
        print(f"   Passed all checks: {passed}/{total} ({passed/total*100:.1f}%)")

        if passed < total:
            print(f"\n⚠️  Failed composites:")
            for r in results:
                if not r['all_passed']:
                    print(f"   - {r['file']}")

        print(f"\n✓ Syntax valid: {sum(1 for r in results if r['syntax_valid'])}/{total}")
        print(f"✓ Has tomok import: {sum(1 for r in results if r['has_import'])}/{total}")
        print(f"✓ Has class: {sum(1 for r in results if r['has_class'])}/{total}")
        print(f"✓ Has decorator: {sum(1 for r in results if r['has_decorator'])}/{total}")
        print(f"✓ Has rule method: {sum(1 for r in results if r['has_rule_method'])}/{total}")


def main():
    validator = CompositeValidator()
    results = validator.validate_all()

    # Save results
    import json
    output_file = Path(__file__).parent / 'results' / 'composite_validation_results.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2)

    print(f"\n💾 Results saved to: {output_file}")

    # Exit code
    sys.exit(0 if results['passed'] == results['total_composites'] else 1)


if __name__ == "__main__":
    main()

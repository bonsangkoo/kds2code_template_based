#!/usr/bin/env python3
"""
Phase 4: 5-Level Smoke Test Validator for Discovered Rules

Validates 61 discovered rules with comprehensive smoke tests since no manual reference exists.

5 Test Levels:
1. Syntax & Import: Can import, has decorators
2. Structure: Metadata, docstrings, type hints
3. Execution: Runs without errors
4. Boundary Values: Edge cases (zero, negative, large)
5. Output Sanity: Logical correctness
"""

import os
import sys
import ast
import importlib.util
import json
from pathlib import Path
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, asdict
import inspect

@dataclass
class SmokeTestResult:
    """Results from 5-level smoke test"""
    section_id: str
    rule_file: str

    # Level 1: Syntax & Import
    level1_syntax_valid: bool = False
    level1_import_success: bool = False
    level1_has_decorator: bool = False
    level1_error: Optional[str] = None

    # Level 2: Structure
    level2_has_metadata: bool = False
    level2_has_docstring: bool = False
    level2_has_type_hints: bool = False
    level2_has_assertions: bool = False
    level2_returns_result: bool = False
    level2_missing_fields: List[str] = None

    # Level 3: Execution
    level3_runs_without_error: bool = False
    level3_runtime_error: Optional[str] = None

    # Level 4: Boundary Values
    level4_handles_zero: bool = False
    level4_handles_negative: bool = False
    level4_handles_large: bool = False
    level4_boundary_errors: List[str] = None

    # Level 5: Output Sanity
    level5_output_type_correct: bool = False
    level5_output_range_reasonable: bool = False
    level5_sanity_issues: List[str] = None

    # Overall
    passed_all_levels: bool = False
    highest_level_passed: int = 0

    def __post_init__(self):
        if self.level2_missing_fields is None:
            self.level2_missing_fields = []
        if self.level4_boundary_errors is None:
            self.level4_boundary_errors = []
        if self.level5_sanity_issues is None:
            self.level5_sanity_issues = []


class SmokeTestValidator:
    """5-level smoke test validator for discovered rules"""

    def __init__(self, generated_code_dir: Path):
        self.generated_code_dir = generated_code_dir

        # Load GT section IDs to exclude
        self.gt_section_ids = {
            '4.1.1.1 (1)', '4.1.1.1 (2)', '4.1.1.8 (1)', '4.1.4.1 (1)',
            '4.1.4.2 (1)', '4.1.4.2 (2)', '4.1.4.3 (1) ①', '4.1.4.3 (1) ②',
            '4.1.5.2 (2)', '4.2.3.2 (1)', '4.2.3.2 (3)'
        }

        # Load known failed rules to exclude
        self.failed_section_ids = {
            '4.1.5.4 (2)',      # False positive - definition
            '4.1.5.6 (1) ⑩',    # False positive - header
            '4.1.5.6 (1) ⑩ 다'  # Encoding issue
        }

        print(f"📚 Initialized SmokeTestValidator")
        print(f"   Excluding {len(self.gt_section_ids)} GT rules")
        print(f"   Excluding {len(self.failed_section_ids)} known failed rules")

    def _section_id_from_filename(self, filename: str) -> Optional[str]:
        """Extract section_id from generated filename"""
        # generated_KDS_4_1_1_1__1.py → 4.1.1.1 (1)
        # generated_KDS_4_1_1_2__1__1.py → 4.1.1.2 (1) ①

        if not filename.startswith('generated_KDS_'):
            return None

        # Remove prefix and .py
        normalized = filename.replace('generated_KDS_', '').replace('.py', '')

        # Reverse normalization
        parts = normalized.split('_')

        # Simple heuristic: first 4 parts are section number
        if len(parts) >= 5:
            section_num = '.'.join(parts[:4])

            # Handle paragraph number
            paragraph = f"({parts[4]})"

            # Handle circle number if exists
            if len(parts) > 5 and parts[5].isdigit():
                circle_map = {'1': '①', '2': '②', '3': '③', '4': '④', '5': '⑤'}
                circle = circle_map.get(parts[5], '')
                if circle:
                    if len(parts) > 6:
                        # Has subclause (다, 라, etc.)
                        return f"{section_num} {paragraph} {circle} {parts[6]}"
                    else:
                        return f"{section_num} {paragraph} {circle}"

            return f"{section_num} {paragraph}"

        return None

    def level1_syntax_and_import(self, file_path: Path, result: SmokeTestResult) -> bool:
        """Level 1: Syntax & Import Check"""

        try:
            # Read source code
            with open(file_path, 'r', encoding='utf-8') as f:
                source_code = f.read()

            # Check syntax
            try:
                ast.parse(source_code)
                result.level1_syntax_valid = True
            except SyntaxError as e:
                result.level1_error = f"Syntax error: {str(e)}"
                return False

            # Check for decorator
            result.level1_has_decorator = '@tomok.rule_method' in source_code

            # Try importing
            spec = importlib.util.spec_from_file_location("test_module", file_path)
            if spec and spec.loader:
                module = importlib.util.module_from_spec(spec)
                sys.modules["test_module"] = module
                spec.loader.exec_module(module)
                result.level1_import_success = True
            else:
                result.level1_error = "Could not load module spec"
                return False

            return result.level1_syntax_valid and result.level1_import_success and result.level1_has_decorator

        except Exception as e:
            result.level1_error = str(e)
            return False

    def level2_structure_check(self, file_path: Path, result: SmokeTestResult) -> bool:
        """Level 2: TOMOK Structure Check"""

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                source_code = f.read()

            tree = ast.parse(source_code)

            # Find RuleUnit class
            rule_class = None
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    for base in node.bases:
                        if isinstance(base, ast.Attribute) and base.attr == 'RuleUnit':
                            rule_class = node
                            break

            if not rule_class:
                result.level2_missing_fields.append("No RuleUnit class found")
                return False

            # Check metadata
            required_metadata = {'priority', 'acc_able', 'author', 'ref_code', 'ref_date', 'doc_date', 'title'}
            found_metadata = set()

            for node in rule_class.body:
                if isinstance(node, ast.Assign):
                    for target in node.targets:
                        if isinstance(target, ast.Name):
                            found_metadata.add(target.id)

            missing_metadata = required_metadata - found_metadata
            if missing_metadata:
                result.level2_missing_fields.extend(list(missing_metadata))

            result.level2_has_metadata = len(missing_metadata) == 0

            # Check for rule_method function
            rule_method = None
            for node in rule_class.body:
                if isinstance(node, ast.FunctionDef):
                    for decorator in node.decorator_list:
                        if isinstance(decorator, ast.Attribute) and decorator.attr == 'rule_method':
                            rule_method = node
                            break

            if not rule_method:
                result.level2_missing_fields.append("No @tomok.rule_method function")
                return False

            # Check docstring
            result.level2_has_docstring = ast.get_docstring(rule_method) is not None

            # Check type hints
            result.level2_has_type_hints = rule_method.returns is not None

            # Check assertions
            has_assertions = False
            for node in ast.walk(rule_method):
                if isinstance(node, ast.Assert):
                    has_assertions = True
                    break
            result.level2_has_assertions = has_assertions

            # Check return statement returns RuleUnitResult
            returns_result = False
            for node in ast.walk(rule_method):
                if isinstance(node, ast.Return) and node.value:
                    if isinstance(node.value, ast.Call):
                        if isinstance(node.value.func, ast.Attribute) and node.value.func.attr == 'RuleUnitResult':
                            returns_result = True
                            break
            result.level2_returns_result = returns_result

            all_checks = (
                result.level2_has_metadata and
                result.level2_has_docstring and
                result.level2_has_type_hints and
                result.level2_has_assertions and
                result.level2_returns_result
            )

            return all_checks

        except Exception as e:
            result.level2_missing_fields.append(f"Structure check error: {str(e)}")
            return False

    def level3_execution_check(self, file_path: Path, result: SmokeTestResult) -> bool:
        """Level 3: Basic Execution Check"""

        try:
            # Import module
            spec = importlib.util.spec_from_file_location("test_exec_module", file_path)
            if not spec or not spec.loader:
                result.level3_runtime_error = "Could not load module"
                return False

            module = importlib.util.module_from_spec(spec)
            sys.modules["test_exec_module"] = module
            spec.loader.exec_module(module)

            # Find RuleUnit class
            rule_class = None
            for name, obj in inspect.getmembers(module):
                if inspect.isclass(obj) and hasattr(obj, '__bases__'):
                    for base in obj.__bases__:
                        if base.__name__ == 'RuleUnit':
                            rule_class = obj
                            break

            if not rule_class:
                result.level3_runtime_error = "No RuleUnit class found in module"
                return False

            # Find rule_method
            rule_method = None
            for name, method in inspect.getmembers(rule_class, inspect.isfunction):
                if hasattr(method, '__name__') and name != '__init__':
                    rule_method = method
                    break

            if not rule_method:
                result.level3_runtime_error = "No rule method found"
                return False

            # Get function signature
            sig = inspect.signature(rule_method)
            params = [p for p in sig.parameters.values() if p.name != 'self']

            # Create test instance
            instance = rule_class()

            # Try calling with basic positive values
            test_args = [1.0] * len(params)

            try:
                rule_result = rule_method(instance, *test_args)
                result.level3_runs_without_error = True
                return True
            except Exception as e:
                result.level3_runtime_error = f"Execution error with args {test_args}: {str(e)}"
                return False

        except Exception as e:
            result.level3_runtime_error = str(e)
            return False

    def level4_boundary_values(self, file_path: Path, result: SmokeTestResult) -> bool:
        """Level 4: Boundary Value Testing"""

        try:
            # Import module
            spec = importlib.util.spec_from_file_location("test_boundary_module", file_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            # Find RuleUnit class and method (same as level 3)
            rule_class = None
            for name, obj in inspect.getmembers(module):
                if inspect.isclass(obj) and hasattr(obj, '__bases__'):
                    for base in obj.__bases__:
                        if base.__name__ == 'RuleUnit':
                            rule_class = obj
                            break

            rule_method = None
            for name, method in inspect.getmembers(rule_class, inspect.isfunction):
                if name != '__init__':
                    rule_method = method
                    break

            sig = inspect.signature(rule_method)
            params = [p for p in sig.parameters.values() if p.name != 'self']
            instance = rule_class()

            # Test with zeros
            try:
                test_args = [0.0] * len(params)
                rule_method(instance, *test_args)
                result.level4_handles_zero = True
            except Exception as e:
                result.level4_boundary_errors.append(f"Zero values: {str(e)}")

            # Test with negative (if applicable - skip assertions)
            try:
                test_args = [-1.0] * len(params)
                rule_method(instance, *test_args)
                result.level4_handles_negative = True
            except AssertionError:
                # Assertions are expected for negative values
                result.level4_handles_negative = True
            except Exception as e:
                result.level4_boundary_errors.append(f"Negative values: {str(e)}")

            # Test with large values
            try:
                test_args = [1e10] * len(params)
                rule_method(instance, *test_args)
                result.level4_handles_large = True
            except Exception as e:
                result.level4_boundary_errors.append(f"Large values: {str(e)}")

            all_passed = (
                result.level4_handles_zero and
                result.level4_handles_negative and
                result.level4_handles_large
            )

            return all_passed

        except Exception as e:
            result.level4_boundary_errors.append(f"Boundary test setup error: {str(e)}")
            return False

    def level5_output_sanity(self, file_path: Path, result: SmokeTestResult) -> bool:
        """Level 5: Output Sanity Check"""

        try:
            # Import and execute (same as level 3/4)
            spec = importlib.util.spec_from_file_location("test_sanity_module", file_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            rule_class = None
            for name, obj in inspect.getmembers(module):
                if inspect.isclass(obj) and hasattr(obj, '__bases__'):
                    for base in obj.__bases__:
                        if base.__name__ == 'RuleUnit':
                            rule_class = obj
                            break

            rule_method = None
            for name, method in inspect.getmembers(rule_class, inspect.isfunction):
                if name != '__init__':
                    rule_method = method
                    break

            sig = inspect.signature(rule_method)
            params = [p for p in sig.parameters.values() if p.name != 'self']
            instance = rule_class()

            # Test with reasonable values
            test_args = [10.0] * len(params)
            rule_result = rule_method(instance, *test_args)

            # Check output type (should be RuleUnitResult)
            if hasattr(rule_result, 'result_variables'):
                result.level5_output_type_correct = True

                # Check result_variables is a dict
                if isinstance(rule_result.result_variables, dict):
                    # Check values are reasonable (numeric)
                    all_reasonable = True
                    for key, value in rule_result.result_variables.items():
                        if not isinstance(value, (int, float, bool)):
                            result.level5_sanity_issues.append(f"Non-numeric output: {key}={value}")
                            all_reasonable = False
                        elif isinstance(value, (int, float)):
                            # Check range is reasonable (not NaN, not infinite)
                            import math
                            if math.isnan(value) or math.isinf(value):
                                result.level5_sanity_issues.append(f"Invalid numeric value: {key}={value}")
                                all_reasonable = False

                    result.level5_output_range_reasonable = all_reasonable
                else:
                    result.level5_sanity_issues.append("result_variables is not a dict")
            else:
                result.level5_sanity_issues.append("Output is not RuleUnitResult")

            return result.level5_output_type_correct and result.level5_output_range_reasonable

        except Exception as e:
            result.level5_sanity_issues.append(f"Sanity check error: {str(e)}")
            return False

    def test_rule(self, file_path: Path, section_id: str) -> SmokeTestResult:
        """Run all 5 levels of smoke tests"""

        result = SmokeTestResult(
            section_id=section_id,
            rule_file=file_path.name
        )

        print(f"\n🧪 Testing {section_id}...")

        # Level 1: Syntax & Import
        level1_pass = self.level1_syntax_and_import(file_path, result)
        print(f"   L1 [Syntax & Import]:  {'✅' if level1_pass else '❌'}")

        if not level1_pass:
            result.highest_level_passed = 0
            return result

        result.highest_level_passed = 1

        # Level 2: Structure
        level2_pass = self.level2_structure_check(file_path, result)
        print(f"   L2 [Structure]:        {'✅' if level2_pass else '❌'}")

        if not level2_pass:
            return result

        result.highest_level_passed = 2

        # Level 3: Execution
        level3_pass = self.level3_execution_check(file_path, result)
        print(f"   L3 [Execution]:        {'✅' if level3_pass else '❌'}")

        if not level3_pass:
            return result

        result.highest_level_passed = 3

        # Level 4: Boundary Values
        level4_pass = self.level4_boundary_values(file_path, result)
        print(f"   L4 [Boundary Values]:  {'✅' if level4_pass else '❌'}")

        if not level4_pass:
            return result

        result.highest_level_passed = 4

        # Level 5: Output Sanity
        level5_pass = self.level5_output_sanity(file_path, result)
        print(f"   L5 [Output Sanity]:    {'✅' if level5_pass else '❌'}")

        if level5_pass:
            result.highest_level_passed = 5
            result.passed_all_levels = True

        return result

    def validate_all_discovered_rules(self) -> Dict[str, Any]:
        """Validate all discovered rules (excluding GT and known failures)"""

        print("\n" + "="*80)
        print("PHASE 4: SMOKE TEST VALIDATION (DISCOVERED RULES)")
        print("="*80)

        # Get all generated files
        all_files = sorted(self.generated_code_dir.glob("generated_KDS_*.py"))

        # Filter to discovered rules only
        discovered_files = []
        for file_path in all_files:
            section_id = self._section_id_from_filename(file_path.name)
            if section_id and section_id not in self.gt_section_ids and section_id not in self.failed_section_ids:
                discovered_files.append((file_path, section_id))

        print(f"\n📊 Found {len(discovered_files)} discovered rules to test")
        print(f"   (Excluded {len(self.gt_section_ids)} GT + {len(self.failed_section_ids)} failed)")

        # Run tests
        results = []
        for file_path, section_id in discovered_files:
            result = self.test_rule(file_path, section_id)
            results.append(result)

        # Calculate statistics
        total = len(results)
        level_counts = {i: sum(1 for r in results if r.highest_level_passed >= i) for i in range(1, 6)}
        passed_all = sum(1 for r in results if r.passed_all_levels)

        summary = {
            'total_discovered_rules': total,
            'level1_passed': level_counts[1],
            'level2_passed': level_counts[2],
            'level3_passed': level_counts[3],
            'level4_passed': level_counts[4],
            'level5_passed': level_counts[5],
            'passed_all_levels': passed_all,
            'individual_results': [asdict(r) for r in results]
        }

        # Print summary
        print("\n" + "="*80)
        print("✅ SMOKE TEST VALIDATION COMPLETE")
        print("="*80)
        print(f"\n📊 Results Summary:")
        print(f"   Total discovered rules: {total}")
        print(f"   Level 1 passed:         {level_counts[1]} ({level_counts[1]/total*100:.1f}%)")
        print(f"   Level 2 passed:         {level_counts[2]} ({level_counts[2]/total*100:.1f}%)")
        print(f"   Level 3 passed:         {level_counts[3]} ({level_counts[3]/total*100:.1f}%)")
        print(f"   Level 4 passed:         {level_counts[4]} ({level_counts[4]/total*100:.1f}%)")
        print(f"   Level 5 passed:         {level_counts[5]} ({level_counts[5]/total*100:.1f}%)")
        print(f"   Passed all levels:      {passed_all} ({passed_all/total*100:.1f}%)")

        return summary


def main():
    """Run smoke test validation"""

    # Setup paths
    base_dir = Path(__file__).parent.parent
    generated_code_dir = base_dir / 'phase_4_generation' / 'results' / 'phase_3_generated_code'
    output_dir = Path(__file__).parent / 'results'
    output_dir.mkdir(parents=True, exist_ok=True)

    # Initialize validator
    validator = SmokeTestValidator(generated_code_dir)

    # Run validation
    summary = validator.validate_all_discovered_rules()

    # Save results
    output_file = output_dir / 'smoke_test_results.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"\n💾 Results saved to: {output_file}")


if __name__ == "__main__":
    main()

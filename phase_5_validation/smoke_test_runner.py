#!/usr/bin/env python3
"""
Phase 4: Smoke Test Runner

Runs 5-level smoke tests on all non-GT generated rules (64 rules).

Smoke Test Levels:
1. SYNTAX: Can the file be parsed as valid Python?
2. STRUCTURE: Does it have proper TOMOK structure (import, class, decorator)?
3. IMPORT: Can the module be imported without errors?
4. INSTANTIATION: Can the RuleUnit class be instantiated?
5. EXECUTION: Can the method be called with dummy inputs and return RuleUnitResult?
"""

import os
import sys
import json
import ast
import importlib.util
import inspect
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass, asdict


@dataclass
class SmokeTestResult:
    """Results from smoke testing a single rule"""
    section_id: str
    file_name: str

    # Level 1: Syntax
    level_1_syntax: bool = False
    syntax_error: Optional[str] = None

    # Level 2: Structure
    level_2_structure: bool = False
    has_import: bool = False
    has_class: bool = False
    has_decorator: bool = False

    # Level 3: Import
    level_3_import: bool = False
    import_error: Optional[str] = None

    # Level 4: Instantiation
    level_4_instantiation: bool = False
    instantiation_error: Optional[str] = None
    class_name: Optional[str] = None

    # Level 5: Execution
    level_5_execution: bool = False
    execution_error: Optional[str] = None
    method_name: Optional[str] = None
    param_count: int = 0
    returns_rule_unit_result: bool = False

    # Overall
    max_level_passed: int = 0
    fully_passed: bool = False


class SmokeTestRunner:
    """Smoke test runner for generated TOMOK code"""

    def __init__(self, generated_code_dir: Path):
        self.generated_code_dir = generated_code_dir

        # GT section IDs to exclude
        self.gt_section_ids = {
            '4.1.1.1 (1)', '4.1.1.1 (2)', '4.1.1.8 (1)', '4.1.4.1 (1)',
            '4.1.4.2 (1)', '4.1.4.2 (2)', '4.1.4.3 (1) ①', '4.1.4.3 (1) ②',
            '4.1.5.2 (2)', '4.2.3.2 (1)', '4.2.3.2 (3)'
        }

        print(f"🧪 Initialized SmokeTestRunner")
        print(f"   Generated code dir: {generated_code_dir}")
        print(f"   Excluding {len(self.gt_section_ids)} GT rules")

    def _normalize_section_id_to_filename(self, section_id: str) -> str:
        """Convert section_id to generated filename"""
        normalized = 'KDS_' + section_id
        normalized = normalized.replace('.', '_')
        normalized = normalized.replace(' ', '_')
        normalized = normalized.replace('(', '_')
        normalized = normalized.replace(')', '')
        # Handle all Korean circle numbers
        for i, char in enumerate(['①', '②', '③', '④', '⑤', '⑥', '⑦', '⑧', '⑨', '⑩'], 1):
            normalized = normalized.replace(char, f'_{i}')

        return f"generated_{normalized}.py"

    def _filename_to_section_id(self, filename: str) -> str:
        """Convert filename back to section_id (best effort)"""
        # generated_KDS_4_1_1_1__1.py → 4.1.1.1 (1)
        name = filename.replace('generated_KDS_', '').replace('.py', '')

        # Split by underscore
        parts = name.split('_')

        # Rebuild section_id
        section = '.'.join(parts[:4])  # 4.1.1.1

        # Handle parentheses
        if len(parts) > 4:
            paren = ' '.join(parts[4:])
            paren = paren.replace('_', '')
            section_id = f"{section} ({paren})"
        else:
            section_id = section

        return section_id

    def level_1_syntax_check(self, file_path: Path, result: SmokeTestResult) -> bool:
        """Level 1: Check if file has valid Python syntax"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                code = f.read()

            ast.parse(code)
            result.level_1_syntax = True
            result.max_level_passed = 1
            return True

        except SyntaxError as e:
            result.syntax_error = str(e)
            return False
        except Exception as e:
            result.syntax_error = f"Unexpected error: {str(e)}"
            return False

    def level_2_structure_check(self, file_path: Path, result: SmokeTestResult) -> bool:
        """Level 2: Check if file has proper TOMOK structure"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                code = f.read()

            # Check for required components
            result.has_import = 'import tomok' in code
            result.has_class = 'class ' in code and '(tomok.RuleUnit)' in code
            result.has_decorator = '@tomok.rule_method' in code

            result.level_2_structure = (result.has_import and
                                       result.has_class and
                                       result.has_decorator)

            if result.level_2_structure:
                result.max_level_passed = 2

            return result.level_2_structure

        except Exception as e:
            return False

    def level_3_import_check(self, file_path: Path, result: SmokeTestResult) -> Tuple[bool, Any]:
        """Level 3: Check if module can be imported"""
        try:
            # Import module
            spec = importlib.util.spec_from_file_location("test_module", file_path)
            if not spec or not spec.loader:
                result.import_error = "Could not load module spec"
                return False, None

            module = importlib.util.module_from_spec(spec)
            sys.modules["test_module"] = module
            spec.loader.exec_module(module)

            result.level_3_import = True
            result.max_level_passed = 3
            return True, module

        except Exception as e:
            result.import_error = str(e)
            return False, None

    def level_4_instantiation_check(self, module: Any, result: SmokeTestResult) -> Tuple[bool, Any, Any]:
        """Level 4: Check if RuleUnit class can be instantiated"""
        try:
            # Find RuleUnit class
            rule_class = None
            for name, obj in inspect.getmembers(module):
                if inspect.isclass(obj) and hasattr(obj, '__bases__'):
                    for base in obj.__bases__:
                        if base.__name__ == 'RuleUnit':
                            rule_class = obj
                            result.class_name = name
                            break

            if not rule_class:
                result.instantiation_error = "No RuleUnit class found"
                return False, None, None

            # Find rule method
            rule_method = None
            for name, method in inspect.getmembers(rule_class, inspect.isfunction):
                if name != '__init__' and not name.startswith('_'):
                    rule_method = method
                    result.method_name = name
                    break

            if not rule_method:
                result.instantiation_error = "No rule method found"
                return False, None, None

            # Instantiate class
            instance = rule_class()

            # Get parameter info
            sig = inspect.signature(rule_method)
            params = [p for p in sig.parameters.values() if p.name != 'self']
            result.param_count = len(params)

            result.level_4_instantiation = True
            result.max_level_passed = 4
            return True, instance, rule_method

        except Exception as e:
            result.instantiation_error = str(e)
            return False, None, None

    def _generate_smart_dummy_input(self, param_name: str, param_type: type) -> Any:
        """Generate context-aware dummy input based on parameter name and type"""
        param_lower = param_name.lower()

        # Handle boolean types
        if param_type == bool or param_type == 'bool':
            return True

        # Handle list types
        elif param_type == list or param_type == 'list':
            return [1.0, 2.0, 3.0]

        # Handle dict types
        elif param_type == dict or param_type == 'dict':
            return {"key": 1.0}

        # Handle string types with context-aware values
        elif param_type == str or param_type == 'str':
            # Check for common enum patterns in Korean building codes
            if 'soil' in param_lower or '토' in param_lower:
                return '사질토'  # Sandy soil
            elif 'tree' in param_lower or 'wood' in param_lower or '나무' in param_lower:
                return '소나무'  # Pine
            elif 'pile' in param_lower or '말뚝' in param_lower:
                return '강말뚝'  # Steel pile
            elif 'material' in param_lower or '재료' in param_lower:
                return '콘크리트'  # Concrete
            elif 'type' in param_lower:
                return '일반'  # General type
            elif 'method' in param_lower or '방법' in param_lower:
                return '일반공법'  # General method
            else:
                return "test"  # Default string

        # Default to 1.0 for numeric types (int, float)
        else:
            return 1.0

    def level_5_execution_check(self, instance: Any, method: Any,
                               param_count: int, result: SmokeTestResult) -> bool:
        """Level 5: Check if method can be executed with dummy inputs"""
        try:
            # Create smart dummy inputs
            sig = inspect.signature(method)
            dummy_inputs = []

            for param in sig.parameters.values():
                if param.name == 'self':
                    continue

                # Extract type from annotation
                param_type = param.annotation

                # Handle inspect.Parameter.empty (no annotation)
                if param_type == inspect.Parameter.empty:
                    param_type = float  # Default to float if no annotation

                # Generate context-aware dummy input
                dummy_input = self._generate_smart_dummy_input(param.name, param_type)
                dummy_inputs.append(dummy_input)

            # Execute method
            output = method(instance, *dummy_inputs)

            # Check if returns RuleUnitResult
            result.returns_rule_unit_result = (
                hasattr(output, 'result_variables') and
                isinstance(output.result_variables, dict)
            )

            result.level_5_execution = True
            result.max_level_passed = 5
            result.fully_passed = result.returns_rule_unit_result

            return True

        except Exception as e:
            result.execution_error = str(e)
            return False

    def smoke_test_file(self, file_path: Path) -> SmokeTestResult:
        """Run all 5 smoke test levels on a single file"""

        # Extract section_id from filename
        section_id = self._filename_to_section_id(file_path.name)

        result = SmokeTestResult(
            section_id=section_id,
            file_name=file_path.name
        )

        # Level 1: Syntax
        if not self.level_1_syntax_check(file_path, result):
            return result

        # Level 2: Structure
        if not self.level_2_structure_check(file_path, result):
            return result

        # Level 3: Import
        success, module = self.level_3_import_check(file_path, result)
        if not success:
            return result

        # Level 4: Instantiation
        success, instance, method = self.level_4_instantiation_check(module, result)
        if not success:
            return result

        # Level 5: Execution
        self.level_5_execution_check(instance, method, result.param_count, result)

        return result

    def run_all_smoke_tests(self) -> Dict[str, Any]:
        """Run smoke tests on all non-GT generated files"""

        print("\n" + "="*80)
        print("PHASE 4: SMOKE TESTS ON DISCOVERED RULES")
        print("="*80)

        # Find all generated files
        all_files = sorted(self.generated_code_dir.glob("generated_KDS_*.py"))

        # Generate GT filenames to exclude
        gt_filenames = {self._normalize_section_id_to_filename(section_id)
                       for section_id in self.gt_section_ids}

        # Filter out GT files by filename
        test_files = []
        for file in all_files:
            if file.name not in gt_filenames:
                test_files.append(file)

        print(f"\n📋 Found {len(all_files)} total generated files")
        print(f"   {len(self.gt_section_ids)} GT files (excluded)")
        print(f"   {len(test_files)} non-GT files to smoke test")

        # Run smoke tests
        results = []
        for i, file_path in enumerate(test_files, 1):
            print(f"\n[{i}/{len(test_files)}] Testing {file_path.name}...")
            result = self.smoke_test_file(file_path)
            results.append(result)

            # Print result
            status = "✅" if result.fully_passed else "⚠️"
            print(f"   {status} Level {result.max_level_passed}/5 passed")
            if not result.fully_passed:
                if result.syntax_error:
                    print(f"      Syntax: {result.syntax_error}")
                elif result.import_error:
                    print(f"      Import: {result.import_error}")
                elif result.instantiation_error:
                    print(f"      Instantiation: {result.instantiation_error}")
                elif result.execution_error:
                    print(f"      Execution: {result.execution_error}")

        # Calculate statistics
        total = len(results)
        level_1_pass = sum(1 for r in results if r.level_1_syntax)
        level_2_pass = sum(1 for r in results if r.level_2_structure)
        level_3_pass = sum(1 for r in results if r.level_3_import)
        level_4_pass = sum(1 for r in results if r.level_4_instantiation)
        level_5_pass = sum(1 for r in results if r.level_5_execution)
        fully_passed = sum(1 for r in results if r.fully_passed)

        summary = {
            'total_files': total,
            'level_1_syntax_pass': level_1_pass,
            'level_2_structure_pass': level_2_pass,
            'level_3_import_pass': level_3_pass,
            'level_4_instantiation_pass': level_4_pass,
            'level_5_execution_pass': level_5_pass,
            'fully_passed': fully_passed,
            'pass_rate': fully_passed / total if total > 0 else 0,
            'individual_results': [asdict(r) for r in results]
        }

        # Print summary
        print("\n" + "="*80)
        print("✅ SMOKE TESTS COMPLETE")
        print("="*80)
        print(f"\n📊 Results Summary:")
        print(f"   Total files tested:       {total}")
        print(f"   Level 1 (Syntax):         {level_1_pass}/{total} ({level_1_pass/total*100:.1f}%)")
        print(f"   Level 2 (Structure):      {level_2_pass}/{total} ({level_2_pass/total*100:.1f}%)")
        print(f"   Level 3 (Import):         {level_3_pass}/{total} ({level_3_pass/total*100:.1f}%)")
        print(f"   Level 4 (Instantiation):  {level_4_pass}/{total} ({level_4_pass/total*100:.1f}%)")
        print(f"   Level 5 (Execution):      {level_5_pass}/{total} ({level_5_pass/total*100:.1f}%)")
        print(f"   Fully passed (all 5):     {fully_passed}/{total} ({fully_passed/total*100:.1f}%)")

        return summary


def main():
    """Run smoke tests"""

    # Setup paths
    base_dir = Path(__file__).parent.parent
    generated_code_dir = base_dir / 'phase_4_generation' / 'results' / 'phase_3_generated_code'
    output_dir = Path(__file__).parent / 'results'
    output_dir.mkdir(parents=True, exist_ok=True)

    # Initialize runner
    runner = SmokeTestRunner(generated_code_dir)

    # Run smoke tests
    summary = runner.run_all_smoke_tests()

    # Save results
    output_file = output_dir / 'smoke_test_results.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"\n💾 Results saved to: {output_file}")

    # Return exit code based on pass rate
    pass_rate = summary['pass_rate']
    if pass_rate >= 0.95:
        print(f"\n🎉 Excellent! {pass_rate*100:.1f}% pass rate")
        return 0
    elif pass_rate >= 0.80:
        print(f"\n✅ Good! {pass_rate*100:.1f}% pass rate")
        return 0
    else:
        print(f"\n⚠️  Warning: Only {pass_rate*100:.1f}% pass rate")
        return 1


if __name__ == "__main__":
    sys.exit(main())

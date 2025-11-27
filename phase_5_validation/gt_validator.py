#!/usr/bin/env python3
"""
Phase 4: Ground Truth Validator

Validates 11 GT rules by comparing generated code against manual notebook implementations.

Validation approach:
1. Load manual implementation from Jupyter notebook
2. Load generated implementation
3. Extract test cases from notebook (if available)
4. Compare outputs for identical inputs
5. Report functional correctness
"""

import os
import sys
import json
import importlib.util
import inspect
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass, asdict


@dataclass
class GTValidationResult:
    """Results from GT validation"""
    section_id: str
    notebook_file: str
    generated_file: str

    # Loading
    manual_loaded: bool = False
    generated_loaded: bool = False
    load_error: Optional[str] = None

    # Structure comparison
    same_function_name: bool = False
    same_param_count: bool = False
    manual_function_name: Optional[str] = None
    generated_function_name: Optional[str] = None
    manual_param_count: int = 0
    generated_param_count: int = 0

    # Functional testing
    test_cases_run: int = 0
    test_cases_passed: int = 0
    test_case_details: List[Dict[str, Any]] = None

    # Overall
    functional_correctness: float = 0.0  # 0.0 to 1.0
    validation_passed: bool = False

    def __post_init__(self):
        if self.test_case_details is None:
            self.test_case_details = []


class GTValidator:
    """Ground Truth validator using manual notebook implementations"""

    def __init__(self, notebooks_dir: Path, generated_code_dir: Path):
        self.notebooks_dir = notebooks_dir
        self.generated_code_dir = generated_code_dir

        # GT section IDs and their notebook mappings
        self.gt_mappings = {
            '4.1.1.1 (1)': 'KDS115015_04010101_01.ipynb',
            '4.1.1.1 (2)': 'KDS115015_04010101_02.ipynb',
            '4.1.1.8 (1)': 'KDS115015_04010108_01.ipynb',
            '4.1.4.1 (1)': 'KDS115015_04010401_01.ipynb',
            '4.1.4.2 (1)': 'KDS115015_04010402_01.ipynb',
            '4.1.4.2 (2)': 'KDS115015_04010402_02.ipynb',
            '4.1.4.3 (1) ①': 'KDS115015_04010403_01_01.ipynb',
            '4.1.4.3 (1) ②': 'KDS115015_04010403_01_02.ipynb',
            '4.1.5.2 (2)': 'KDS115015_04010502_02.ipynb',
            '4.2.3.2 (1)': 'KDS115015_04020302_01.ipynb',
            '4.2.3.2 (3)': 'KDS115015_04020302_03.ipynb'
        }

        print(f"📚 Initialized GTValidator")
        print(f"   Notebooks dir: {notebooks_dir}")
        print(f"   Generated dir: {generated_code_dir}")
        print(f"   GT rules: {len(self.gt_mappings)}")

    def _normalize_section_id_to_filename(self, section_id: str) -> str:
        """Convert section_id to generated filename"""
        # 4.1.1.1 (1) → generated_KDS_4_1_1_1__1.py
        normalized = 'KDS_' + section_id
        normalized = normalized.replace('.', '_')
        normalized = normalized.replace(' ', '_')
        normalized = normalized.replace('(', '_')
        normalized = normalized.replace(')', '')
        normalized = normalized.replace('①', '_1')
        normalized = normalized.replace('②', '_2')
        normalized = normalized.replace('③', '_3')

        return f"generated_{normalized}.py"

    def _load_manual_implementation(self, notebook_file: str) -> Optional[Tuple[Any, Any]]:
        """Load manual implementation from Jupyter notebook"""

        notebook_path = self.notebooks_dir / notebook_file

        if not notebook_path.exists():
            print(f"   ⚠️  Notebook not found: {notebook_file}")
            return None

        try:
            # Load notebook as JSON
            with open(notebook_path, 'r', encoding='utf-8') as f:
                nb = json.load(f)

            # Find code cell with class definition (usually cell 2)
            class_code = None
            for cell in nb.get('cells', []):
                if cell.get('cell_type') == 'code':
                    source = cell.get('source', [])
                    # Source can be a list of strings or a single string
                    if isinstance(source, list):
                        source = ''.join(source)

                    if 'class ' in source and 'tomok.RuleUnit' in source:
                        class_code = source
                        break

            if not class_code:
                print(f"   ⚠️  No RuleUnit class found in {notebook_file}")
                return None

            # Execute code to load class
            exec_globals = {}
            exec(class_code, exec_globals)

            # Find the RuleUnit class
            rule_class = None
            for name, obj in exec_globals.items():
                if inspect.isclass(obj) and hasattr(obj, '__bases__'):
                    for base in obj.__bases__:
                        if 'RuleUnit' in str(base):
                            rule_class = obj
                            break

            if not rule_class:
                print(f"   ⚠️  Could not instantiate RuleUnit from {notebook_file}")
                return None

            # Find rule method
            rule_method = None
            for name, method in inspect.getmembers(rule_class, inspect.isfunction):
                if name != '__init__' and not name.startswith('_'):
                    rule_method = method
                    break

            return rule_class, rule_method

        except Exception as e:
            print(f"   ❌ Error loading {notebook_file}: {e}")
            return None

    def _load_generated_implementation(self, generated_file: str) -> Optional[Tuple[Any, Any]]:
        """Load generated implementation"""

        file_path = self.generated_code_dir / generated_file

        if not file_path.exists():
            print(f"   ⚠️  Generated file not found: {generated_file}")
            return None

        try:
            # Import module
            spec = importlib.util.spec_from_file_location("generated_module", file_path)
            if not spec or not spec.loader:
                print(f"   ⚠️  Could not load module from {generated_file}")
                return None

            module = importlib.util.module_from_spec(spec)
            sys.modules["generated_module"] = module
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
                print(f"   ⚠️  No RuleUnit class in {generated_file}")
                return None

            # Find rule method
            rule_method = None
            for name, method in inspect.getmembers(rule_class, inspect.isfunction):
                if name != '__init__' and not name.startswith('_'):
                    rule_method = method
                    break

            return rule_class, rule_method

        except Exception as e:
            print(f"   ❌ Error loading {generated_file}: {e}")
            return None

    def _generate_test_cases(self, param_count: int) -> List[List[float]]:
        """Generate test cases for functional validation"""

        # Generate diverse test cases
        test_cases = [
            [1.0] * param_count,          # All 1.0
            [10.0] * param_count,         # All 10.0
            [100.0] * param_count,        # All 100.0
            [0.5] * param_count,          # All 0.5
        ]

        # Add mixed values
        if param_count == 2:
            test_cases.extend([
                [5.0, 10.0],
                [10.0, 5.0],
                [100.0, 50.0],
                [50.0, 100.0],
            ])
        elif param_count == 3:
            test_cases.extend([
                [5.0, 10.0, 15.0],
                [15.0, 10.0, 5.0],
                [100.0, 50.0, 25.0],
            ])

        return test_cases

    def _safe_sort_values(self, values: List[Any]) -> List[Any]:
        """Sort values with fallback for unhashable types"""
        try:
            # Try to sort normally (bools first, then by value)
            return sorted(values, key=lambda x: (isinstance(x, bool), x))
        except TypeError:
            # Fallback: sort by type name, then by string representation
            return sorted(values, key=lambda x: (type(x).__name__, str(x)))

    def _compare_outputs(self, manual_output: Any, generated_output: Any, tolerance: float = 1e-6) -> bool:
        """Compare outputs from manual and generated implementations"""

        # Both should be RuleUnitResult with result_variables dict
        if not hasattr(manual_output, 'result_variables'):
            return False

        if not hasattr(generated_output, 'result_variables'):
            return False

        manual_vars = manual_output.result_variables
        generated_vars = generated_output.result_variables

        # Variable names might differ, so compare values
        manual_values = self._safe_sort_values(list(manual_vars.values()))
        generated_values = self._safe_sort_values(list(generated_vars.values()))

        if len(manual_values) != len(generated_values):
            return False

        # Compare each value with tolerance
        for m_val, g_val in zip(manual_values, generated_values):
            if isinstance(m_val, bool) and isinstance(g_val, bool):
                if m_val != g_val:
                    return False
            elif isinstance(m_val, (int, float)) and isinstance(g_val, (int, float)):
                if abs(m_val - g_val) > tolerance:
                    return False
            else:
                if m_val != g_val:
                    return False

        return True

    def validate_gt_rule(self, section_id: str) -> GTValidationResult:
        """Validate a single GT rule"""

        notebook_file = self.gt_mappings[section_id]
        generated_file = self._normalize_section_id_to_filename(section_id)

        result = GTValidationResult(
            section_id=section_id,
            notebook_file=notebook_file,
            generated_file=generated_file
        )

        print(f"\n🎯 Validating GT: {section_id}")
        print(f"   Notebook: {notebook_file}")
        print(f"   Generated: {generated_file}")

        # Load manual implementation
        manual_impl = self._load_manual_implementation(notebook_file)
        if not manual_impl:
            result.load_error = f"Failed to load manual implementation from {notebook_file}"
            return result

        manual_class, manual_method = manual_impl
        result.manual_loaded = True

        # Load generated implementation
        generated_impl = self._load_generated_implementation(generated_file)
        if not generated_impl:
            result.load_error = f"Failed to load generated implementation from {generated_file}"
            return result

        generated_class, generated_method = generated_impl
        result.generated_loaded = True

        # Compare structure
        manual_sig = inspect.signature(manual_method)
        generated_sig = inspect.signature(generated_method)

        result.manual_function_name = manual_method.__name__
        result.generated_function_name = generated_method.__name__
        result.same_function_name = (result.manual_function_name == result.generated_function_name)

        manual_params = [p for p in manual_sig.parameters.values() if p.name != 'self']
        generated_params = [p for p in generated_sig.parameters.values() if p.name != 'self']

        result.manual_param_count = len(manual_params)
        result.generated_param_count = len(generated_params)
        result.same_param_count = (result.manual_param_count == result.generated_param_count)

        print(f"   Manual: {result.manual_function_name}({result.manual_param_count} params)")
        print(f"   Generated: {result.generated_function_name}({result.generated_param_count} params)")

        if not result.same_param_count:
            result.load_error = "Parameter count mismatch"
            return result

        # Generate test cases
        test_cases = self._generate_test_cases(result.manual_param_count)

        # Run functional tests
        manual_instance = manual_class()
        generated_instance = generated_class()

        for test_args in test_cases:
            try:
                # Execute both implementations
                # Manual notebooks don't use 'self', generated code does
                manual_output = manual_method(*test_args)  # No self for manual
                generated_output = generated_method(generated_instance, *test_args)  # With self for generated

                # Compare outputs
                outputs_match = self._compare_outputs(manual_output, generated_output)

                result.test_case_details.append({
                    'inputs': test_args,
                    'manual_output': str(manual_output.result_variables) if hasattr(manual_output, 'result_variables') else str(manual_output),
                    'generated_output': str(generated_output.result_variables) if hasattr(generated_output, 'result_variables') else str(generated_output),
                    'passed': outputs_match
                })

                result.test_cases_run += 1
                if outputs_match:
                    result.test_cases_passed += 1

            except Exception as e:
                result.test_case_details.append({
                    'inputs': test_args,
                    'error': str(e),
                    'passed': False
                })
                result.test_cases_run += 1

        # Calculate functional correctness
        if result.test_cases_run > 0:
            result.functional_correctness = result.test_cases_passed / result.test_cases_run
            result.validation_passed = (result.functional_correctness >= 0.8)  # 80% threshold

        print(f"   ✅ Tests passed: {result.test_cases_passed}/{result.test_cases_run} ({result.functional_correctness:.1%})")

        return result

    def validate_all_gt_rules(self) -> Dict[str, Any]:
        """Validate all 11 GT rules"""

        print("\n" + "="*80)
        print("PHASE 4: GROUND TRUTH VALIDATION")
        print("="*80)

        results = []
        for section_id in sorted(self.gt_mappings.keys()):
            result = self.validate_gt_rule(section_id)
            results.append(result)

        # Calculate statistics
        total = len(results)
        loaded_both = sum(1 for r in results if r.manual_loaded and r.generated_loaded)
        passed_validation = sum(1 for r in results if r.validation_passed)
        avg_correctness = sum(r.functional_correctness for r in results) / total if total > 0 else 0

        summary = {
            'total_gt_rules': total,
            'loaded_successfully': loaded_both,
            'passed_validation': passed_validation,
            'average_correctness': avg_correctness,
            'individual_results': [asdict(r) for r in results]
        }

        # Print summary
        print("\n" + "="*80)
        print("✅ GT VALIDATION COMPLETE")
        print("="*80)
        print(f"\n📊 Results Summary:")
        print(f"   Total GT rules:         {total}")
        print(f"   Loaded successfully:    {loaded_both} ({loaded_both/total*100:.1f}%)")
        print(f"   Passed validation (≥80%): {passed_validation} ({passed_validation/total*100:.1f}%)")
        print(f"   Average correctness:    {avg_correctness:.1%}")

        return summary


def main():
    """Run GT validation"""

    # Setup paths
    base_dir = Path(__file__).parent.parent
    notebooks_dir = base_dir / 'ground_truth' / 'KDS_11_50_15_manual_notebooks'
    generated_code_dir = base_dir / 'phase_4_generation' / 'results' / 'phase_3_generated_code'
    output_dir = Path(__file__).parent / 'results'
    output_dir.mkdir(parents=True, exist_ok=True)

    # Initialize validator
    validator = GTValidator(notebooks_dir, generated_code_dir)

    # Run validation
    summary = validator.validate_all_gt_rules()

    # Save results
    output_file = output_dir / 'gt_validation_results.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"\n💾 Results saved to: {output_file}")


if __name__ == "__main__":
    main()

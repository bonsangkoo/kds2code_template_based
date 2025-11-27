#!/usr/bin/env python3
"""
Code Stitcher for Phase 5: Post-Validation Semantic Aggregation

Reads validated atomic Python code and stitches them into composite functions
using AST parsing and dependency analysis.
"""

import ast
import re
from pathlib import Path
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from collections import defaultdict


@dataclass
class MethodInfo:
    """Extracted information about a rule method"""
    rule_id: str
    function_name: str
    class_name: str
    parameters: List[Tuple[str, str]]  # [(name, type), ...]
    body_lines: List[str]
    return_variable: Optional[str]  # The main output variable name
    docstring: str
    korean_text: str


class CodeStitcher:
    """Stitch validated atomic code into composite functions"""

    def __init__(self):
        self.base_dir = Path(__file__).parent.parent / 'phase_4_generation' / 'results' / 'phase_3_generated_code'

    def read_atomic_code(self, rule_id: str) -> Optional[str]:
        """Read a validated atomic code file"""
        # Convert rule_id to filename
        # E.g., "4.1.1.2 (3) ①" -> "generated_KDS_4_1_1_2__3__1.py"
        filename = self._rule_id_to_filename(rule_id)
        file_path = self.base_dir / filename

        if not file_path.exists():
            print(f"⚠️  File not found: {file_path}")
            return None

        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()

    def _rule_id_to_filename(self, rule_id: str) -> str:
        """Convert rule ID to generated filename"""
        # "4.1.1.2 (3) ①" -> "4_1_1_2__3__1"
        # Remove spaces
        cleaned = rule_id.replace(' ', '')

        # Replace dots with underscores
        cleaned = cleaned.replace('.', '_')

        # Replace parentheses with double underscores
        cleaned = cleaned.replace('(', '__').replace(')', '')

        # Replace circles with numbers
        circle_map = {
            '①': '__1', '②': '__2', '③': '__3', '④': '__4',
            '⑤': '__5', '⑥': '__6', '⑦': '__7', '⑧': '__8',
            '⑨': '__9', '⑩': '__10'
        }
        for circle, num in circle_map.items():
            cleaned = cleaned.replace(circle, num)

        # Replace Korean subclauses
        subclause_map = {
            '가': '__가', '나': '__나', '다': '__다', '라': '__라'
        }
        for korean, suffix in subclause_map.items():
            cleaned = cleaned.replace(korean, suffix)

        return f"generated_KDS_{cleaned}.py"

    def parse_method(self, code: str, rule_id: str) -> Optional[MethodInfo]:
        """Parse Python code and extract method information using AST"""
        try:
            tree = ast.parse(code)
        except SyntaxError as e:
            print(f"❌ Syntax error parsing {rule_id}: {e}")
            return None

        # Find the class definition
        class_node = None
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                class_node = node
                break

        if not class_node:
            print(f"❌ No class found in {rule_id}")
            return None

        # Extract Korean text from class docstring
        korean_text = ast.get_docstring(class_node) or ""

        # Find the @tomok.rule_method function
        method_node = None
        for item in class_node.body:
            if isinstance(item, ast.FunctionDef):
                # Check for @tomok.rule_method decorator
                for decorator in item.decorator_list:
                    decorator_name = ast.unparse(decorator)
                    if 'rule_method' in decorator_name:
                        method_node = item
                        break

        if not method_node:
            print(f"❌ No rule_method found in {rule_id}")
            return None

        # Extract parameters (skip 'self')
        parameters = []
        for arg in method_node.args.args:
            if arg.arg == 'self':
                continue

            # Get type annotation
            type_annotation = 'float'  # default
            if arg.annotation:
                type_annotation = ast.unparse(arg.annotation)

            parameters.append((arg.arg, type_annotation))

        # Extract method docstring
        docstring = ast.get_docstring(method_node) or ""

        # Extract body (skip docstring if present)
        body_nodes = method_node.body
        if body_nodes and isinstance(body_nodes[0], ast.Expr) and isinstance(body_nodes[0].value, ast.Constant):
            # First statement is docstring, skip it
            body_nodes = body_nodes[1:]

        # Convert body to source code
        body_lines = []
        return_variable = None

        for node in body_nodes:
            # Check if this is the return statement
            if isinstance(node, ast.Return):
                # Try to extract the main output variable from RuleUnitResult
                return_variable = self._extract_return_variable(node)
            else:
                # Convert to source code
                line = ast.unparse(node)
                body_lines.append(line)

        return MethodInfo(
            rule_id=rule_id,
            function_name=method_node.name,
            class_name=class_node.name,
            parameters=parameters,
            body_lines=body_lines,
            return_variable=return_variable,
            docstring=docstring,
            korean_text=korean_text
        )

    def _extract_return_variable(self, return_node: ast.Return) -> Optional[str]:
        """Extract the main output variable name from RuleUnitResult"""
        # Look for pattern: RuleUnitResult(result_variables={"var_name": value})
        if not return_node.value:
            return None

        try:
            # Navigate AST to find the dict key
            if isinstance(return_node.value, ast.Call):
                for keyword in return_node.value.keywords:
                    if keyword.arg == 'result_variables':
                        if isinstance(keyword.value, ast.Dict):
                            # Get first key
                            if keyword.value.keys:
                                first_key = keyword.value.keys[0]
                                if isinstance(first_key, ast.Constant):
                                    var_name = first_key.value
                                    # Remove unit suffixes like "_kN", "_MPa", "_mm"
                                    var_name = re.sub(r'_(kN|MPa|mm|m|Pa|percent)$', '', var_name)
                                    return var_name
        except Exception as e:
            print(f"⚠️  Could not extract return variable: {e}")

        return None

    def build_dependency_graph(self, methods: List[MethodInfo]) -> Dict[str, List[str]]:
        """
        Build dependency graph showing which methods depend on others.

        Returns: {dependent_rule_id: [dependency_rule_id, ...]}
        """
        graph = defaultdict(list)

        for method in methods:
            # Get all parameter names for this method
            param_names = {param[0] for param in method.parameters}

            # Check if any other method's output matches our input
            for other_method in methods:
                if other_method.rule_id == method.rule_id:
                    continue

                if other_method.return_variable:
                    # Check for name matches (with fuzzy matching for unit suffixes)
                    other_output = other_method.return_variable

                    for param_name in param_names:
                        # Direct match or match after removing underscores
                        if (other_output == param_name or
                            other_output.replace('_', '') == param_name.replace('_', '')):
                            graph[method.rule_id].append(other_method.rule_id)
                            break

        return graph

    def topological_sort(self, graph: Dict[str, List[str]], all_rules: List[str]) -> List[str]:
        """
        Topological sort to determine execution order.

        Returns list of rule_ids in dependency order (dependencies first).
        """
        # Build in-degree map
        in_degree = {rule: 0 for rule in all_rules}

        for dependent, dependencies in graph.items():
            for dep in dependencies:
                in_degree[dependent] = in_degree.get(dependent, 0) + 1

        # Queue of rules with no dependencies
        queue = [rule for rule in all_rules if in_degree[rule] == 0]
        result = []

        while queue:
            rule = queue.pop(0)
            result.append(rule)

            # Find rules that depend on this one
            for dependent, dependencies in graph.items():
                if rule in dependencies:
                    in_degree[dependent] -= 1
                    if in_degree[dependent] == 0:
                        queue.append(dependent)

        # If result doesn't contain all rules, there's a cycle
        if len(result) != len(all_rules):
            print(f"⚠️  Warning: Dependency cycle detected. Using original order.")
            return all_rules

        return result

    def stitch_composite(
        self,
        parent_id: str,
        children_ids: List[str],
        korean_evidence: List[str],
        workflow_description: str
    ) -> str:
        """
        Main stitching function: combine validated atomic code into composite.
        """
        print(f"\n🔨 Stitching composite: {parent_id}")
        print(f"   Children: {children_ids}")

        # 1. Read and parse all atomic files
        methods = []
        for child_id in children_ids:
            code = self.read_atomic_code(child_id)
            if not code:
                print(f"   ⚠️  Skipping {child_id} (file not found)")
                continue

            method_info = self.parse_method(code, child_id)
            if method_info:
                methods.append(method_info)
                print(f"   ✓ Parsed: {child_id}")

        if not methods:
            print(f"   ❌ No methods parsed successfully")
            return ""

        # 2. Build dependency graph
        dep_graph = self.build_dependency_graph(methods)
        print(f"   Dependencies: {dict(dep_graph) if dep_graph else 'None (independent)'}")

        # 3. Sort by dependencies
        execution_order = self.topological_sort(dep_graph, [m.rule_id for m in methods])
        print(f"   Execution order: {execution_order}")

        # 4. Generate composite function
        composite_code = self._generate_composite_class(
            parent_id=parent_id,
            methods=methods,
            execution_order=execution_order,
            korean_evidence=korean_evidence,
            workflow_description=workflow_description
        )

        return composite_code

    def _generate_composite_class(
        self,
        parent_id: str,
        methods: List[MethodInfo],
        execution_order: List[str],
        korean_evidence: List[str],
        workflow_description: str
    ) -> str:
        """Generate the composite RuleUnit class"""

        # Create composite class name
        class_name = self._parent_id_to_classname(parent_id)

        # Collect all unique parameters
        all_params = []
        seen_params = set()

        # Add parameters in execution order to maintain logical flow
        method_dict = {m.rule_id: m for m in methods}
        for rule_id in execution_order:
            if rule_id in method_dict:
                for param_name, param_type in method_dict[rule_id].parameters:
                    if param_name not in seen_params:
                        all_params.append((param_name, param_type))
                        seen_params.add(param_name)

        # Format parameters
        param_list = ", ".join(f"{name}: {ptype}" for name, ptype in all_params)

        # Generate composite body
        body_lines = []
        body_lines.append('"""')
        body_lines.append("Composite workflow combining validated atomic calculations.")
        body_lines.append("")
        body_lines.append("Workflow:")
        for i, rule_id in enumerate(execution_order, 1):
            method = method_dict.get(rule_id)
            if method:
                body_lines.append(f"{i}. {rule_id}: {method.docstring.split('.')[0] if method.docstring else 'Calculate component'}")
        body_lines.append('"""')
        body_lines.append("")

        # Add calculations in execution order
        for rule_id in execution_order:
            method = method_dict.get(rule_id)
            if not method:
                continue

            body_lines.append(f"# Step {execution_order.index(rule_id) + 1}: {rule_id}")
            body_lines.append(f"# {method.docstring.split(chr(10))[0] if method.docstring else ''}")

            # Add the calculation lines
            for line in method.body_lines:
                body_lines.append(line)

            body_lines.append("")

        # Add return statement (use last method's return as template)
        last_method = method_dict.get(execution_order[-1])
        if last_method and last_method.return_variable:
            body_lines.append("return tomok.RuleUnitResult(")
            body_lines.append(f'    result_variables={{"{last_method.return_variable}": {last_method.return_variable}}}')
            body_lines.append(")")
        else:
            # Fallback
            body_lines.append("return tomok.RuleUnitResult(result_variables={})")

        # Indent body
        indented_body = "\n".join("        " + line if line else "" for line in body_lines)

        # Format Korean evidence
        evidence_text = "\n    ".join(korean_evidence)

        # Build complete class
        composite_code = f'''import tomok
from typing import Dict

class {class_name}(tomok.RuleUnit):
    """
    KDS 11 50 15 - Section {parent_id} - COMPOSITE

    This composite function aggregates multiple atomic rules into a single workflow,
    as detected by LLM semantic analysis (Phase 5).

    Korean Evidence:
    {evidence_text}

    Workflow Description:
    {workflow_description}
    """

    @tomok.rule_method
    def rule(self, {param_list}) -> tomok.RuleUnitResult:
{indented_body}
'''

        return composite_code

    def _parent_id_to_classname(self, parent_id: str) -> str:
        """Convert parent section ID to composite class name"""
        # "4.1.1.2 (3)" -> "KDS_4_1_1_2__3_COMPOSITE"
        cleaned = parent_id.replace(' ', '').replace('.', '_')
        cleaned = cleaned.replace('(', '__').replace(')', '')

        # Handle circles
        circle_map = {
            '①': '__1', '②': '__2', '③': '__3', '④': '__4',
            '⑤': '__5', '⑥': '__6', '⑦': '__7', '⑧': '__8',
            '⑨': '__9', '⑩': '__10'
        }
        for circle, num in circle_map.items():
            cleaned = cleaned.replace(circle, num)

        # Handle Korean subclauses
        for korean in ['가', '나', '다', '라']:
            cleaned = cleaned.replace(korean, f'_{korean}')

        return f"KDS_{cleaned}_COMPOSITE"


def test_stitcher():
    """Test the code stitcher with a simple example"""
    stitcher = CodeStitcher()

    # Test reading a file
    test_rule = "4.1.1.1 (1)"
    code = stitcher.read_atomic_code(test_rule)

    if code:
        print(f"✓ Successfully read {test_rule}")
        method = stitcher.parse_method(code, test_rule)
        if method:
            print(f"✓ Successfully parsed {test_rule}")
            print(f"  Class: {method.class_name}")
            print(f"  Parameters: {method.parameters}")
            print(f"  Return: {method.return_variable}")
    else:
        print(f"✗ Could not read {test_rule}")


if __name__ == "__main__":
    test_stitcher()

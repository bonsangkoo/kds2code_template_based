#!/usr/bin/env python3
"""
Extract rule logic from manual notebooks and populate manual implementations.

This script:
1. Reads the 11 manual notebooks
2. Extracts the rule logic (function implementation, parameters, validation)
3. Populates the manual implementation files with actual code
"""

import json
import re
from pathlib import Path
from typing import Dict, Any, List


def extract_rule_from_notebook(notebook_path: Path) -> Dict[str, Any]:
    """Extract rule information from a notebook file"""

    with open(notebook_path, 'r', encoding='utf-8') as f:
        notebook = json.load(f)

    rule_info = {
        'notebook_name': notebook_path.name,
        'ref_code': None,
        'title': None,
        'function_name': None,
        'parameters': [],
        'returns': [],
        'implementation': None,
        'description': None
    }

    # Find the cell with the class definition
    for cell in notebook.get('cells', []):
        if cell.get('cell_type') == 'code':
            source = ''.join(cell.get('source', []))

            # Extract ref_code
            ref_match = re.search(r"ref_code\s*=\s*'([^']+)'", source)
            if ref_match:
                rule_info['ref_code'] = ref_match.group(1)

            # Extract title
            title_match = re.search(r"title\s*=\s*'([^']+)'", source)
            if title_match:
                rule_info['title'] = title_match.group(1)

            # Extract description
            desc_match = re.search(r'description\s*=\s*"""(.*?)"""', source, re.DOTALL)
            if desc_match:
                rule_info['description'] = desc_match.group(1).strip()

            # Extract function definition
            func_match = re.search(r'def\s+(\w+)\((.*?)\)\s*->\s*tomok\.RuleUnitResult:', source)
            if func_match:
                rule_info['function_name'] = func_match.group(1)
                params_str = func_match.group(2)
                # Parse parameters (excluding 'self' if present)
                params = [p.strip() for p in params_str.split(',') if p.strip() and 'self' not in p.strip()]
                rule_info['parameters'] = params

            # Extract docstring (contains parameter descriptions and return info)
            docstring_match = re.search(r'def\s+\w+.*?\n\s*"""(.*?)"""', source, re.DOTALL)
            if docstring_match:
                docstring = docstring_match.group(1)

                # Extract Args section
                args_match = re.search(r'Args:\s*(.*?)(?=Returns:|$)', docstring, re.DOTALL)
                if args_match:
                    args_text = args_match.group(1)
                    for line in args_text.split('\n'):
                        line = line.strip()
                        if line and ':' in line:
                            param_match = re.match(r'(\w+)\s*\((\w+)\):\s*(.+)', line)
                            if param_match:
                                rule_info['parameters'].append({
                                    'name': param_match.group(1),
                                    'type': param_match.group(2),
                                    'description': param_match.group(3)
                                })

                # Extract Returns section
                returns_match = re.search(r'Returns:\s*(.*?)(?=\n\s*"""|\Z)', docstring, re.DOTALL)
                if returns_match:
                    returns_text = returns_match.group(1)
                    for line in returns_text.split('\n'):
                        line = line.strip()
                        if line and ':' in line:
                            rule_info['returns'].append(line)

            # Extract implementation (the function body)
            # Look for the @tomok.rule_method decorated function
            func_pattern = r'@tomok\.rule_method\s+def\s+(\w+)\([^)]*\)\s*->\s*tomok\.RuleUnitResult:\s*"""[^"]*"""(.*?)(?=\n(?:    \w+|$))'
            impl_match = re.search(func_pattern, source, re.DOTALL)

            if impl_match:
                implementation = impl_match.group(2).strip()
                # Clean up the implementation (remove excessive indentation)
                lines = implementation.split('\n')
                if lines:
                    # Find minimum indentation
                    non_empty_lines = [l for l in lines if l.strip()]
                    if non_empty_lines:
                        min_indent = min(len(l) - len(l.lstrip()) for l in non_empty_lines)
                        cleaned_lines = [l[min_indent:] if len(l) > min_indent else l for l in lines]
                        rule_info['implementation'] = '\n'.join(cleaned_lines)

            # Fallback: try to extract entire function body between def and return
            if not rule_info.get('implementation'):
                body_match = re.search(r'def\s+\w+.*?:\s*"""[^"]*"""(.*?)(?=return tomok\.RuleUnitResult)', source, re.DOTALL)
                if body_match:
                    implementation = body_match.group(1).strip()
                    lines = implementation.split('\n')
                    if lines:
                        non_empty_lines = [l for l in lines if l.strip()]
                        if non_empty_lines:
                            min_indent = min(len(l) - len(l.lstrip()) for l in non_empty_lines)
                            cleaned_lines = [l[min_indent:] if len(l) > min_indent else l for l in lines]
                            rule_info['implementation'] = '\n'.join(cleaned_lines)

    return rule_info


def map_notebook_to_rule_file(notebook_name: str) -> str:
    """Map notebook filename to rule implementation filename"""

    # Mapping based on ref_code patterns
    mapping = {
        'KDS115015_04010101_01.ipynb': 'rule_01_4_1_1_1_1.py',
        'KDS115015_04010101_02.ipynb': 'rule_02_4_1_1_1_2.py',
        'KDS115015_04010108_01.ipynb': 'rule_03_4_1_1_8_1.py',
        'KDS115015_04010401_01.ipynb': 'rule_04_4_1_4_1_1.py',
        'KDS115015_04010402_01.ipynb': 'rule_05_4_1_4_2_1.py',
        'KDS115015_04010402_02.ipynb': 'rule_06_4_1_4_2_2.py',
        'KDS115015_04010403_01_01.ipynb': 'rule_07_4_1_4_3_1_1.py',
        'KDS115015_04010403_01_02.ipynb': 'rule_08_4_1_4_3_1_2.py',
        'KDS115015_04010502_02.ipynb': 'rule_09_4_1_5_2_2.py',
        'KDS115015_04020302_01.ipynb': 'rule_10_4_2_3_2_1.py',
        'KDS115015_04020302_03.ipynb': 'rule_11_4_2_3_2_3.py',
    }

    return mapping.get(notebook_name, None)


def generate_manual_implementation(rule_info: Dict[str, Any], output_file: Path):
    """Generate a manual implementation file from extracted rule info"""

    # Parse ref_code to extract section info
    ref_code = rule_info.get('ref_code', 'UNKNOWN')
    section_match = re.search(r'KDS\s+[\d\s]+(.+)', ref_code)
    section_id = section_match.group(1).strip() if section_match else 'UNKNOWN'

    # Generate rule_id from output filename
    rule_id = output_file.stem.split('_')[0] + '_' + output_file.stem.split('_')[1]

    # Format parameters for function signature
    params = rule_info.get('parameters', [])
    if params and isinstance(params[0], dict):
        param_str = ', '.join([p['name'] for p in params])
        param_docs = '\n    '.join([f"{p['name']} ({p['type']}): {p['description']}" for p in params])
    elif params:
        # Handle mixed list of strings and dicts
        param_names = []
        param_doc_list = []
        for p in params:
            if isinstance(p, dict):
                param_names.append(p['name'])
                param_doc_list.append(f"{p['name']} ({p['type']}): {p['description']}")
            else:
                param_names.append(str(p))
                param_doc_list.append(f"{p}: TBD")
        param_str = ', '.join(param_names)
        param_docs = '\n    '.join(param_doc_list)
    else:
        param_str = ""
        param_docs = "No parameters"

    # Format return info
    returns = rule_info.get('returns', [])
    returns_str = '\n    '.join(returns) if returns else 'bool: Pass/Fail result'

    # Get implementation
    implementation = rule_info.get('implementation', '    # TO BE IMPLEMENTED\n    raise NotImplementedError("Manual implementation pending")')

    # Generate file content
    content = f'''#!/usr/bin/env python3
"""
Manual Implementation: {rule_id}
Section: {section_id}
Title: {rule_info.get('title', 'TBD')}

Extracted from: {rule_info.get('notebook_name', 'UNKNOWN')}
Reference: {ref_code}
"""

from typing import Dict, Any, Union


# Rule metadata
SECTION_ID = "{section_id}"
RULE_ID = "{rule_id}"
REF_CODE = "{ref_code}"
TITLE = "{rule_info.get('title', 'TBD')}"


def check_rule({param_str}) -> Dict[str, Any]:
    """
    {rule_info.get('title', 'Check if rule is satisfied')}

    Args:
    {param_docs}

    Returns:
    {returns_str}
    """
{implementation}


# Test cases for validation
TEST_CASES = [
    {{
        "description": "Basic test case",
        "inputs": {{}},  # TO BE DEFINED based on actual parameters
        "expected_output": True
    }},
]


if __name__ == "__main__":
    # Basic validation test
    print(f"Testing {{RULE_ID}}: {{TITLE}}")
    print(f"Section: {{SECTION_ID}}")
    print(f"Reference: {{REF_CODE}}")

    # Run test cases
    for idx, test in enumerate(TEST_CASES, 1):
        print(f"\\nTest {{idx}}: {{test['description']}}")
        try:
            result = check_rule(**test['inputs'])
            print(f"  Result: {{result}}")
            print(f"  Expected: {{test['expected_output']}}")
        except Exception as e:
            print(f"  Error: {{e}}")
'''

    # Write to file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"✓ Generated: {output_file.name}")


def main():
    """Main execution"""

    base_dir = Path(__file__).parent
    notebooks_dir = base_dir / 'KDS_11_50_15_manual_notebooks'
    implementations_dir = base_dir / 'KDS_11_50_15_manual_implementations'

    print("Extracting rule logic from notebooks...\n")

    # Process each notebook
    for notebook_path in sorted(notebooks_dir.glob('*.ipynb')):
        print(f"Processing: {notebook_path.name}")

        # Extract rule info
        rule_info = extract_rule_from_notebook(notebook_path)

        # Map to implementation file
        impl_filename = map_notebook_to_rule_file(notebook_path.name)
        if impl_filename:
            impl_path = implementations_dir / impl_filename

            # Generate implementation
            generate_manual_implementation(rule_info, impl_path)
        else:
            print(f"  ⚠ No mapping found for {notebook_path.name}")

        print()

    print("\n✓ All manual implementations generated!")
    print(f"\nGenerated files in: {implementations_dir}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Fix double-brace bugs in discovered rules generated code.
Replaces result_variables={{ with result_variables={
and }} with } at the end of dict declarations.
"""

import re
from pathlib import Path

# Files with double-brace bugs based on smoke test results
files_to_fix = [
    "generated_KDS_4_1_1_2__1__1.py",
    "generated_KDS_4_1_1_2__2__2.py",
    "generated_KDS_4_1_1_2__2__3_다.py",
    "generated_KDS_4_1_1_2__3__1_다.py",
    "generated_KDS_4_1_1_3__1.py",
    "generated_KDS_4_1_1_3__3__1_다.py",
    "generated_KDS_4_1_1_3__3__2.py",
    "generated_KDS_4_1_1_4__2.py",
    "generated_KDS_4_1_1_7__1__4_다.py",
    "generated_KDS_4_1_3_2__1.py",
    "generated_KDS_4_2_3_1__2.py",
    "generated_KDS_4_2_3_4__3.py",
]

code_dir = Path(__file__).parent.parent / "phase_4_generation" / "results" / "phase_3_generated_code"

fixed_count = 0
for filename in files_to_fix:
    filepath = code_dir / filename

    if not filepath.exists():
        print(f"⚠️  File not found: {filename}")
        continue

    content = filepath.read_text(encoding='utf-8')
    original_content = content

    # Fix double-brace pattern: result_variables={{ ... }}
    # Pattern 1: Fix opening double braces
    content = re.sub(r'result_variables=\{\{', 'result_variables={', content)

    # Pattern 2: Fix closing double braces at end of dict
    # Look for }} followed by ) which is the end of RuleUnitResult call
    content = re.sub(r'\}\}\s*\)', '})', content)

    if content != original_content:
        filepath.write_text(content, encoding='utf-8')
        fixed_count += 1
        print(f"✅ Fixed: {filename}")
    else:
        print(f"⚠️  No changes: {filename}")

print(f"\n{'='*70}")
print(f"Fixed {fixed_count}/{len(files_to_fix)} files")
print(f"{'='*70}")

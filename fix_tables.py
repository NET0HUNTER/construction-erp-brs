import os
import re

directory = r"C:\Users\le\OneDrive\Desktop\hanns docs"
files = [
    "MASTER_EXECUTIVE_BRS.md",
    "EXECUTIVE_BUSINESS_SUMMARY.md",
    "MASTER_BRS_PART_A.md",
    "MASTER_BRS_PART_B.md",
    "MASTER_BRS_PART_C.md"
]

def fix_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    fixed_lines = []
    for i, line in enumerate(lines):
        # If current line is a table row (starts with | or spaces then |)
        if re.match(r'^\s*\|', line):
            # If it's the first line or the previous line was NOT a table row, and previous line was NOT empty
            if i > 0 and not re.match(r'^\s*\|', lines[i-1]) and lines[i-1].strip() != '':
                # Inject a blank line before this table starts
                fixed_lines.append("\n")
                
        fixed_lines.append(line)
        
    with open(filepath, 'w', encoding='utf-8') as f:
        f.writelines(fixed_lines)

for f in files:
    md_path = os.path.join(directory, f)
    if os.path.exists(md_path):
        fix_file(md_path)
        print(f"Fixed tables in {f}")


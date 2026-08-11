import os
import re
import markdown

directory = r"C:\Users\le\OneDrive\Desktop\hanns docs"
files = [
    "MASTER_EXECUTIVE_BRS.md",
    "EXECUTIVE_BUSINESS_SUMMARY.md",
    "MASTER_BRS_PART_A.md",
    "MASTER_BRS_PART_B.md",
    "MASTER_BRS_PART_C.md"
]

executive_html_template = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Inter:wght@300;400;500;600;700&display=swap');

    @page {
        size: A4;
        margin: 0;
    }

    body {
        font-family: 'Inter', sans-serif;
        font-size: 10pt;
        color: #1f2937;
        line-height: 1.5;
        background-color: #ffffff;
        margin: 0;
        padding: 0;
    }

    /* Cover Page Styling */
    .cover-page {
        text-align: center;
        padding-top: 50px;
        padding-bottom: 50px;
        page-break-after: always;
    }
    
    .cover-page h1 {
        font-family: 'Playfair Display', serif;
        font-size: 32pt;
        color: #0f2e4a;
        border: none;
        margin-bottom: 20px;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .cover-page h2 {
        font-family: 'Inter', sans-serif;
        font-size: 16pt;
        color: #4b5563;
        font-weight: 300;
        border: none;
        margin-top: 0;
        letter-spacing: 1px;
        page-break-before: auto;
    }

    /* Executive Typography */
    h1:not(.cover-page h1) {
        font-family: 'Playfair Display', serif;
        font-size: 22pt;
        color: #0f2e4a;
        border-bottom: 3px solid #0f2e4a;
        padding-bottom: 10px;
        margin-top: 50px;
        margin-bottom: 25px;
        page-break-before: always;
    }

    h2:not(.cover-page h2) {
        font-family: 'Inter', sans-serif;
        font-size: 14pt;
        color: #1e3a8a;
        font-weight: 600;
        border-bottom: 1px solid #e5e7eb;
        padding-bottom: 8px;
        margin-top: 35px;
        margin-bottom: 15px;
        page-break-after: avoid;
    }
    
    /* Auto page break for sections */
    h2:not(.cover-page h2) { page-break-before: always; }
    h1 + h2 { page-break-before: auto !important; }

    h3 {
        font-family: 'Inter', sans-serif;
        font-size: 12pt;
        color: #374151;
        font-weight: 600;
        margin-top: 25px;
        margin-bottom: 12px;
        page-break-after: avoid;
    }

    p { margin-bottom: 15px; text-align: justify; }

    /* Tables */
    table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 20px;
        margin-bottom: 30px;
        font-size: 9pt;
        page-break-inside: avoid;
        border: 1.5px solid #0f2e4a; /* Strong outer border */
    }
    tr {
        page-break-inside: avoid;
    }
    th, td {
        padding: 10px 12px;
        border: 1px solid #9ca3af; /* Borders on ALL sides */
        text-align: left;
        vertical-align: top;
    }
    th {
        background-color: #0f2e4a;
        color: #ffffff;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        border: 1px solid #0f2e4a;
        -webkit-print-color-adjust: exact !important; /* Force background color in print */
        print-color-adjust: exact !important;
    }
    tr:nth-child(even) { 
        background-color: #f9fafb; 
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
    }
    
    /* Lists - Cleaned up */
    ul, ol {
        margin-top: 10px;
        margin-bottom: 20px;
        padding-left: 30px;
    }
    li {
        margin-bottom: 8px;
        padding-left: 5px;
    }
    /* Hide stray asterisks if they bleed through */
    li > p { margin: 0; }

    /* Code Blocks */
    pre {
        background-color: #f3f4f6;
        border-left: 4px solid #0f2e4a;
        padding: 15px;
        font-family: Consolas, monospace;
        font-size: 9pt;
        white-space: pre-wrap;
        page-break-inside: avoid;
    }
    code {
        font-family: Consolas, monospace;
        background-color: #f3f4f6;
        padding: 2px 4px;
        border-radius: 3px;
        font-size: 9pt;
        color: #991b1b;
    }

    /* Print Settings */
    @media print {
        body { padding: 0; max-width: 100%; }
        a { text-decoration: none; color: inherit; }
    }
</style>
</head>
<body>
{content}
</body>
</html>
"""

def preprocess_markdown(md_text):
    lines = md_text.split('\n')
    cleaned = []
    in_table = False
    
    for i, line in enumerate(lines):
        stripped = line.strip()
        
        # Detect lists (bullet or numbered)
        is_list = re.match(r'^(\*|\-|\+)\s', stripped) or re.match(r'^\d+\.\s', stripped)
        
        # Detect tables
        is_table = stripped.startswith('|')
        
        if is_list:
            # If previous line is not a list, empty, or header, insert newline
            if i > 0 and lines[i-1].strip() != '':
                prev_stripped = lines[i-1].strip()
                prev_is_list = re.match(r'^(\*|\-|\+)\s', prev_stripped) or re.match(r'^\d+\.\s', prev_stripped)
                if not prev_is_list and not prev_stripped.startswith('#'):
                    cleaned.append('')
        
        if is_table:
            if not in_table:
                # Starting a new table, ensure blank line before
                if i > 0 and lines[i-1].strip() != '':
                    cleaned.append('')
                in_table = True
        else:
            in_table = False
            
        cleaned.append(line)
        
    return '\n'.join(cleaned)

for f in files:
    md_path = os.path.join(directory, f)
    html_path = os.path.join(directory, f.replace(".md", ".html"))
    
    if os.path.exists(md_path):
        print(f"Cleaning & Styling {f}...")
        with open(md_path, "r", encoding="utf-8") as file:
            md_text = file.read()
            
        # 1. Preprocess to ensure blank lines before lists and tables
        clean_md = preprocess_markdown(md_text)
        
        # 2. Convert using 'extra' and 'sane_lists' for perfect parsing
        html_content = markdown.markdown(clean_md, extensions=['extra', 'sane_lists', 'nl2br'])
        
        # 3. Create Cover Page (Extract first H1 and H2)
        if "<h1>" in html_content:
            html_content = html_content.replace("<h1>", '<div class="cover-page"><h1>', 1)
            # Find the first h2 and close the div after it
            h2_start = html_content.find("<h2>")
            if h2_start != -1:
                h2_end = html_content.find("</h2>", h2_start) + 5
                html_content = html_content[:h2_end] + "</div>" + html_content[h2_end:]
            else:
                h1_end = html_content.find("</h1>") + 5
                html_content = html_content[:h1_end] + "</div>" + html_content[h1_end:]

        final_html = executive_html_template.replace("{content}", html_content)
        
        with open(html_path, "w", encoding="utf-8") as out_file:
            out_file.write(final_html)
    else:
        print(f"File not found: {md_path}")

print("Executive formatting complete.")

import os
import re
import markdown
import asyncio
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright

directory = r"C:\Users\le\OneDrive\Desktop\hanns docs"

# The documents to process
files = [
    "MASTER_EXECUTIVE_BRS.md",
    "EXECUTIVE_BUSINESS_SUMMARY.md",
    "MASTER_BRS_PART_A.md",
    "MASTER_BRS_PART_B.md",
    "MASTER_BRS_PART_C.md"
]

# The professional CSS styling (strictly for PDF rendering, no screen-only margins)
CSS_STYLE = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&display=swap');

    @page {
        size: A4;
        margin: 0;
    }

    body {
        font-family: 'Maiandra GD', sans-serif;
        font-size: 11pt;
        color: #1e293b;
        line-height: 1.6;
        background-color: #ffffff;
        margin: 0 auto;
        padding: 0 30px; /* Add side padding so it doesn't go end-to-end */
        max-width: 950px; /* Keep line length readable */
    }

    /* Cover Page Styling */
    .cover-page {
        text-align: center;
        padding-top: 30px;
        padding-bottom: 30px;
        page-break-after: always;
    }
    
    .cover-page h1 {
        font-family: 'Maiandra GD', serif;
        font-size: 34pt;
        color: #0f172a;
        margin-bottom: 10px;
        font-weight: bold;
    }

    .cover-page h2 {
        font-size: 18pt;
        color: #334155;
        margin-bottom: 5px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    .cover-page h3 {
        font-size: 14pt;
        color: #64748b;
        font-weight: 400;
    }

    /* Headings */
    h1 {
        font-family: 'Maiandra GD', serif;
        font-size: 24pt;
        color: #0f172a;
        border-bottom: 3px solid #0f172a;
        padding-bottom: 5px;
        margin-top: 30px;
        margin-bottom: 15px;
        page-break-after: avoid;
    }

    h2 {
        font-size: 16pt;
        color: #1e293b;
        margin-top: 25px;
        margin-bottom: 10px;
        padding-bottom: 2px;
        border-bottom: 1px solid #cbd5e1;
        page-break-after: avoid;
    }

    h3 {
        font-size: 13pt;
        color: #334155;
        margin-top: 15px;
        margin-bottom: 8px;
        page-break-after: avoid;
    }

    /* Lists */
    ul, ol {
        margin-top: 5px;
        margin-bottom: 10px;
        padding-left: 25px;
    }
    
    li {
        margin-bottom: 4px;
    }

    /* Tables (Executive Bordered Style) */
    table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 10px; /* Reduced to remove weird white spaces */
        margin-bottom: 20px; /* Reduced to remove weird white spaces */
    }

    tr {
        page-break-inside: avoid;
        page-break-after: auto;
    }

    th, td {
        border: 1px solid #94a3b8; /* Sharper, distinct borders */
        padding: 12px 15px;
        text-align: left;
    }

    th {
        background-color: #0f172a; /* Deep Executive Navy/Slate */
        color: #ffffff;
        font-weight: 700;
        font-size: 11pt;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        -webkit-print-color-adjust: exact;
        print-color-adjust: exact;
    }

    td {
        font-size: 10.5pt;
        color: #1e293b;
    }

    /* Zebra Striping */
    tbody tr:nth-child(even) {
        background-color: #f1f5f9; /* Richer grey for contrast */
        -webkit-print-color-adjust: exact;
        print-color-adjust: exact;
    }

    /* Highlight blocks */
    blockquote {
        border-left: 4px solid #0f172a;
        background-color: #f8fafc;
        margin: 15px 0;
        padding: 15px;
        font-style: italic;
        color: #334155;
        -webkit-print-color-adjust: exact;
        print-color-adjust: exact;
    }

    code {
        background-color: #f1f5f9;
        padding: 2px 5px;
        border-radius: 3px;
        font-family: monospace;
        font-size: 9.5pt;
        color: #b91c1c;
        -webkit-print-color-adjust: exact;
        print-color-adjust: exact;
    }
</style>
"""

def fix_markdown_tables_and_lists(content):
    """
    Ensures that tables and lists have a preceding blank line so that the Markdown
    parser processes them correctly.
    """
    lines = content.split('\n')
    fixed_lines = []
    
    for i in range(len(lines)):
        line = lines[i]
        
        # If this line starts a table or list, and the previous line is not empty and not a header/table/list
        if i > 0 and line.strip() != "":
            prev_line = lines[i-1].strip()
            
            # Detect Table start (starts with |)
            is_table = line.strip().startswith('|')
            # Detect List start (starts with *, -, or 1.)
            is_list = re.match(r'^(\*|-|\d+\.)\s+', line.strip())
            
            # Check if previous line is text (not empty, not table, not list, not header)
            if (is_table or is_list) and prev_line != "" and not prev_line.startswith('|') and not re.match(r'^(\*|-|\d+\.)\s+', prev_line) and not prev_line.startswith('#'):
                fixed_lines.append("")
                
        fixed_lines.append(line)
        
    return '\n'.join(fixed_lines)

def process_markdown_to_html(md_path):
    with open(md_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
        
    # Pre-process: fix markdown spacing so tables/lists always render correctly
    md_content = fix_markdown_tables_and_lists(md_content)
    
    # Convert to HTML
    html_body = markdown.markdown(md_content, extensions=['tables', 'fenced_code', 'nl2br'])
    
    # Use BeautifulSoup to structure the cover page
    soup = BeautifulSoup(html_body, 'html.parser')
    first_h1 = soup.find('h1')
    first_h2 = soup.find('h2')
    first_h3 = soup.find('h3')

    if first_h1 and first_h2 and first_h3:
        # Create a cover page div
        cover_div = soup.new_tag('div', attrs={'class': 'cover-page'})
        
        # Move the headers into the cover page div
        first_h1_copy = first_h1.extract()
        first_h2_copy = first_h2.extract()
        first_h3_copy = first_h3.extract()
        
        cover_div.append(first_h1_copy)
        cover_div.append(first_h2_copy)
        cover_div.append(first_h3_copy)
        
        # Look for the list immediately following the h3 to add to the cover page
        ul = soup.find('ul')
        if ul:
            ul_copy = ul.extract()
            # Style the cover page list specifically
            ul_copy['style'] = 'list-style: none; padding: 0; margin-top: 30px; font-size: 11pt; color: #4b5563; text-align: left; display: inline-block;'
            cover_div.append(ul_copy)
            
        soup.insert(0, cover_div)
        
    # Construct final HTML string
    final_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        {CSS_STYLE}
    </head>
    <body>
        {str(soup)}
    </body>
    </html>
    """
    
    # Write temporary HTML file
    temp_html_path = md_path.replace(".md", "_temp.html")
    with open(temp_html_path, 'w', encoding='utf-8') as f:
        f.write(final_html)
        
    return temp_html_path

async def generate_pdfs():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        
        for file in files:
            md_path = os.path.join(directory, file)
            pdf_path = os.path.join(directory, file.replace(".md", ".pdf"))
            
            if os.path.exists(md_path):
                print(f"Processing {file} directly to PDF...")
                
                # 1. Convert MD to Temp HTML
                temp_html_path = process_markdown_to_html(md_path)
                
                # 2. Render HTML to PDF via Playwright
                await page.goto(f"file:///{temp_html_path.replace(os.sep, '/')}", wait_until='load')
                
                # Give Google Fonts a moment to render
                await asyncio.sleep(2)
                
                # The margins are explicitly managed by Playwright, bypassing HTML body spacing issues
                await page.pdf(
                    path=pdf_path,
                    format="A4",
                    print_background=True,
                    margin={"top": "20mm", "right": "20mm", "bottom": "20mm", "left": "20mm"}
                )
                
                # 3. Clean up the temporary HTML file so the user never sees it
                os.remove(temp_html_path)
                
                print(f"Successfully generated clean PDF: {os.path.basename(pdf_path)}")
            else:
                print(f"Skipping {file} - File not found.")
                
        await browser.close()

if __name__ == "__main__":
    asyncio.run(generate_pdfs())
    print("\nAll PDFs generated successfully from Markdown!")

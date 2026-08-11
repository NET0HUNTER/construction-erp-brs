import os
import markdown
from xhtml2pdf import pisa

def convert_md_to_pdf(md_filepath, pdf_filepath):
    print(f"Reading {md_filepath}...")
    with open(md_filepath, "r", encoding="utf-8") as f:
        md_text = f.read()

    # Convert markdown to html
    # Use extensions for tables and fenced code blocks
    html_content = markdown.markdown(md_text, extensions=['tables', 'fenced_code'])
    
    # Wrap in basic HTML structure with styling for tables and layout
    styled_html = f"""
    <html>
    <head>
    <style>
        @page {{
            size: a4 portrait;
            @frame header_frame {{
                -pdf-frame-content: header_content;
                left: 50pt; width: 512pt; top: 50pt; height: 40pt;
            }}
            @frame content_frame {{
                left: 50pt; width: 512pt; top: 90pt; height: 632pt;
            }}
            @frame footer_frame {{
                -pdf-frame-content: footer_content;
                left: 50pt; width: 512pt; top: 772pt; height: 20pt;
            }}
        }}
        body {{
            font-family: Helvetica, Arial, sans-serif;
            font-size: 11px;
            color: #333333;
        }}
        h1 {{ color: #2c3e50; font-size: 20px; margin-bottom: 15px; border-bottom: 1px solid #ddd; padding-bottom: 5px; }}
        h2 {{ color: #34495e; font-size: 16px; margin-top: 15px; margin-bottom: 10px; }}
        h3 {{ color: #444; font-size: 14px; margin-top: 10px; margin-bottom: 5px; }}
        p {{ margin-bottom: 10px; line-height: 1.4; }}
        table {{ width: 100%; border-collapse: collapse; margin-bottom: 15px; }}
        th, td {{ border: 1px solid #dddddd; padding: 6px; text-align: left; }}
        th {{ background-color: #f2f2f2; font-weight: bold; }}
        pre {{ background-color: #f8f9fa; border: 1px solid #eaecf0; padding: 10px; border-radius: 4px; font-family: monospace; font-size: 10px; white-space: pre-wrap; }}
        code {{ font-family: monospace; background-color: #f8f9fa; padding: 2px 4px; border-radius: 3px; font-size: 10px; }}
    </style>
    </head>
    <body>
        <div id="header_content"></div>
        <div id="footer_content">
            <pdf:pagenumber>
        </div>
        {html_content}
    </body>
    </html>
    """

    print(f"Generating {pdf_filepath}...")
    with open(pdf_filepath, "w+b") as result_file:
        pisa_status = pisa.CreatePDF(
            styled_html,
            dest=result_file
        )
    
    if pisa_status.err:
        print(f"Error generating {pdf_filepath}")
        return False
    print(f"Successfully generated {pdf_filepath}")
    return True

if __name__ == "__main__":
    directory = r"C:\Users\le\OneDrive\Desktop\hanns docs"
    files = [
        "MASTER_BRS_PART_A.md",
        "MASTER_BRS_PART_B.md",
        "MASTER_BRS_PART_C.md"
    ]
    
    for f in files:
        md_path = os.path.join(directory, f)
        pdf_path = os.path.join(directory, f.replace(".md", ".pdf"))
        
        if os.path.exists(md_path):
            convert_md_to_pdf(md_path, pdf_path)
        else:
            print(f"File not found: {md_path}")

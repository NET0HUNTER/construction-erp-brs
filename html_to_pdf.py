import os
import asyncio
from playwright.async_api import async_playwright

directory = r"C:\Users\le\OneDrive\Desktop\hanns docs"
files = [
    "MASTER_EXECUTIVE_BRS.html",
    "EXECUTIVE_BUSINESS_SUMMARY.html",
    "MASTER_BRS_PART_A.html",
    "MASTER_BRS_PART_B.html",
    "MASTER_BRS_PART_C.html"
]

async def generate_pdfs():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        
        for file in files:
            html_path = os.path.join(directory, file)
            pdf_path = os.path.join(directory, file.replace(".html", ".pdf"))
            
            if os.path.exists(html_path):
                print(f"Converting {file} to PDF...")
                await page.goto(f"file:///{html_path.replace(os.sep, '/')}", wait_until='load')
                # Wait a brief moment to ensure Google Fonts (Inter, Playfair) are fully rendered
                await asyncio.sleep(3)
                
                await page.pdf(
                    path=pdf_path,
                    format="A4",
                    print_background=True,
                    margin={"top": "20mm", "right": "20mm", "bottom": "20mm", "left": "20mm"} 
                )
                print(f"Successfully generated: {os.path.basename(pdf_path)}")
            else:
                print(f"Skipping {file} - HTML not found.")
                
        await browser.close()

if __name__ == "__main__":
    asyncio.run(generate_pdfs())

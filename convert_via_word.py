import os
import win32com.client

directory = r"C:\Users\le\OneDrive\Desktop\hanns docs"
files = [
    "MASTER_BRS_PART_A",
    "MASTER_BRS_PART_B",
    "MASTER_BRS_PART_C"
]

def convert_html_to_pdf_via_word():
    # Start Word application
    try:
        word = win32com.client.Dispatch("Word.Application")
        word.Visible = False
        
        for f in files:
            html_path = os.path.join(directory, f"{f}.html")
            pdf_path = os.path.join(directory, f"{f}.pdf")
            
            if os.path.exists(html_path):
                print(f"Converting {f} via MS Word...")
                # Open the HTML document
                doc = word.Documents.Open(html_path)
                # Save as PDF (17 is wdFormatPDF)
                doc.SaveAs(pdf_path, FileFormat=17)
                doc.Close()
                print(f"Successfully generated {f}.pdf")
            else:
                print(f"File not found: {html_path}")
                
    except Exception as e:
        print(f"Error during Word conversion: {e}")
    finally:
        # Ensure Word is quit
        try:
            word.Quit()
        except:
            pass

if __name__ == "__main__":
    convert_html_to_pdf_via_word()

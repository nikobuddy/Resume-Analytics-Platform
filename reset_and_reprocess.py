#!/usr/bin/env python3
"""
Utility script to move PDFs back from 'scan pdf' folder to 'pdf' folder
for reprocessing, and optionally clear the CSV file.

Author: Nisarga Lokhande
GitHub: https://github.com/nikobuddy
LinkedIn: https://www.linkedin.com/in/nslokhande/
"""

import shutil
from pathlib import Path
import sys

def move_pdfs_back():
    """Move all PDFs from scan pdf folder back to pdf folder"""
    scan_folder = Path("scan pdf")
    pdf_folder = Path("pdf")
    
    if not scan_folder.exists():
        print(f"Error: '{scan_folder}' folder does not exist")
        return
    
    pdf_folder.mkdir(exist_ok=True)
    
    pdf_files = list(scan_folder.glob("*.pdf"))
    
    if not pdf_files:
        print(f"No PDF files found in '{scan_folder}' folder")
        return
    
    print(f"Found {len(pdf_files)} PDF file(s) to move back...")
    
    moved = 0
    for pdf_file in pdf_files:
        try:
            destination = pdf_folder / pdf_file.name
            # Handle duplicate names
            if destination.exists():
                # Add a suffix to avoid overwriting
                base_name = pdf_file.stem
                extension = pdf_file.suffix
                counter = 1
                while destination.exists():
                    destination = pdf_folder / f"{base_name}_copy{counter}{extension}"
                    counter += 1
            
            shutil.move(str(pdf_file), str(destination))
            moved += 1
        except Exception as e:
            print(f"Error moving {pdf_file.name}: {e}")
    
    print(f"Successfully moved {moved} PDF file(s) back to '{pdf_folder}' folder")

def clear_csv():
    """Clear the extracted_data.csv file"""
    csv_file = Path("extracted_data.csv")
    if csv_file.exists():
        csv_file.unlink()
        print(f"Cleared {csv_file}")
    else:
        print(f"{csv_file} does not exist")

def main():
    """Main function"""
    if len(sys.argv) > 1 and sys.argv[1] == "--clear-csv":
        clear_csv()
    
    move_pdfs_back()
    print("\nYou can now run: python3 resume_extractor.py")

if __name__ == "__main__":
    main()


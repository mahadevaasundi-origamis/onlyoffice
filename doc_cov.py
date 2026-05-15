#!/usr/bin/env python3
import sys
from pathlib import Path
from fpdf import FPDF

def to_real_path(p):
    p = Path(p).expanduser()
    return str(p.resolve())

def convert_txt_to_pdf(input_path, output_path):
    print(f"Converting {input_path} to {output_path}...")
    try:
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Helvetica", size=12)
        
        with open(input_path, "r", encoding="utf-8") as f:
            for line in f:
                pdf.cell(200, 10, text=line.strip(), ln=True)
        
        pdf.output(output_path)
        print(f"Success: {output_path}")
    except Exception as e:
        print(f"Failed to convert: {e}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python doc_cov.py <input_txt> [output_pdf]")
        sys.exit(1)

    input_path = to_real_path(sys.argv[1])
    if not Path(input_path).exists():
        print(f"Input file not found: {input_path}")
        sys.exit(1)

    if len(sys.argv) > 2:
        output_path = to_real_path(sys.argv[2])
    else:
        output_path = str(Path(input_path).with_suffix('.pdf'))

    convert_txt_to_pdf(input_path, output_path)

if __name__ == "__main__":
    main()
"""Turn the raw print page into the print-ready PDF: 6.25 x 4.25 in page with 0.125 in bleed, trim box 6 x 4 in.
usage: finish_pdf.py <print_raw.pdf> <out.pdf> <title>"""
import sys, pypdf
from pypdf.generic import RectangleObject
src,out,title=sys.argv[1:4]
p=pypdf.PdfReader(src).pages[0]
full=[0,0,450,306]
p.mediabox=RectangleObject(full); p.cropbox=RectangleObject(full); p.bleedbox=RectangleObject(full); p.artbox=RectangleObject(full)
p.trimbox=RectangleObject([9,9,441,297])
w=pypdf.PdfWriter(); w.add_page(p); w.add_metadata({'/Title':title}); w.write(out)

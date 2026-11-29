from pathlib import Path
import pypdfium2 as pdfium
from pypdf import PdfReader
p=Path('outputs/Learner-guide.pdf')
pdf=pdfium.PdfDocument(str(p))
for i in range(len(pdf)):
    pdf[i].render(scale=1.45).to_pil().save(f'work/guide-renders/page-{i+1:02d}.png')
reader=PdfReader(p)
for i,page in enumerate(reader.pages):
    text=page.extract_text()
    print(i+1, len(text), text.splitlines()[0:2], '...END...', text.splitlines()[-3:])

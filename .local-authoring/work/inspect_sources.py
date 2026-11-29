import json,base64,zipfile,xml.etree.ElementTree as ET
from pathlib import Path
from pypdf import PdfReader
root=Path(__file__).resolve().parent
dest=root/'reader-repo'/'receipts'
dest.mkdir(parents=True,exist_ok=True)
for item in json.loads((root/'source-files.json').read_text()):
    path=dest/item['name']
    path.write_bytes(base64.b64decode(item['content']))
    if path.suffix=='.pdf':
        print(path.name, '\n', '\n'.join(p.extract_text() for p in PdfReader(path).pages))
    else:
        with zipfile.ZipFile(path) as z:
            ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
            strings=[]
            if 'xl/sharedStrings.xml' in z.namelist():
                strings=[''.join(n.itertext()) for n in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('s:si',ns)]
            for f in z.namelist():
                if f.startswith('xl/worksheets/sheet') and f.endswith('.xml'):
                    print(f)
                    for row in ET.fromstring(z.read(f)).findall('.//s:row',ns):
                        vals=[]
                        for c in row.findall('s:c',ns):
                            v=c.find('s:v',ns)
                            val=v.text if v is not None else ''.join(c.find('s:is',ns).itertext()) if c.find('s:is',ns) is not None else ''
                            if c.get('t')=='s':val=strings[int(val)]
                            vals.append(val)
                        print(vals)

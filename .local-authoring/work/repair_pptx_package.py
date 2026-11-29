from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import xml.etree.ElementTree as ET
ET.register_namespace('', 'http://schemas.openxmlformats.org/package/2006/content-types')
p=Path('work/Webinar-slides-draft.pptx')
with ZipFile(p) as z:
    data={n:z.read(n) for n in z.namelist()}
root=ET.fromstring(data['[Content_Types].xml'])
removed=[]
for child in list(root):
    part=child.get('PartName','').lstrip('/')
    if part and part not in data:
        assert part.startswith('ppt/slideMasters/slideMaster'), part
        root.remove(child); removed.append(part)
data['[Content_Types].xml']=ET.tostring(root,encoding='utf-8',xml_declaration=True)
with ZipFile(p,'w',ZIP_DEFLATED) as z:
    for n,b in data.items(): z.writestr(n,b)
print('Removed',len(removed),'unused master content-type declarations; all slide parts retained.')

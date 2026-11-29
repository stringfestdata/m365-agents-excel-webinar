from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
import shutil,hashlib,json
r=Path('work/reader-repo'); o=Path('outputs'); archive=Path('work/previous'); archive.mkdir(exist_ok=True)
p=o/'Learner-guide.docx'
with ZipFile(p) as z: data={n:z.read(n) for n in z.namelist()}
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}; W='{'+ns['w']+'}'
s=E.fromstring(data['word/styles.xml'])
for border in s.xpath('//w:pBdr/*',namespaces=ns):
    border.set(W+'color','CF3338')
    for a in ['themeColor','themeTint','themeShade']: border.attrib.pop(W+a,None)
data['word/styles.xml']=E.tostring(s,xml_declaration=True,encoding='UTF-8',standalone=True)
with ZipFile(p,'w',ZIP_DEFLATED) as z:
    for n,b in data.items():z.writestr(n,b)
for name in ['Learner-guide.docx','Webinar-slides.pptx']:shutil.copy2(o/name,r/name)
for name in ['demo-notes.md','eventbrite-cover.png','presenter-demo-notes.html']:
    if (o/name).exists():shutil.move(str(o/name),str(archive/name))
if (r/'demo-notes.md').exists():shutil.move(str(r/'demo-notes.md'),str(archive/'repo-demo-notes.md'))
readme='''# Microsoft 365 Agents for Excel: A Practical First Look

Companion files for George Mount's Stringfest Analytics webinar. Begin with a selected-website Excel reference helper, explore a receipt-to-Excel task, and package the repeatable procedure as a skill.

**Start with the [Word learner guide](Learner-guide.docx)**, which includes screenshots, steps, and result checks. The [PowerPoint slides](Webinar-slides.pptx) accompany the demonstrations.

[Download the complete pack](https://github.com/stringfestdata/m365-agents-excel-webinar/archive/refs/heads/main.zip) | [Online event access](https://social.stringfestanalytics.com/events)

Extract the download. Use `excel-reference-instructions.txt` and `source-websites.txt` for the first helper. Use `agent-instructions.txt`, the five receipt PDFs, and `receipts/ExpenseCodes.xlsx` for the document example. All copy-ready questions are in `prompts.txt`.

Keep `receipt-review.zip` zipped: that smaller package is the skill upload, not the entire resource pack. Its editable source is `receipt-review/SKILL.md`.

Use a work or school account with Microsoft 365 Copilot Agent Builder available. File uploads, file generation, and skills depend on your account and organization. Watching along is welcome; no programming setup is required. Selected websites prioritize retrieval but do not block all general model knowledge. Open citations and check their support.

The expense rules are teaching assumptions, not an employer's reimbursement policy. Check results against the source files. The screenshots are authentic published tutorial captures, captioned where older labels or different examples appear. Prepared resources and source checks do not establish that a new agent has passed a live run in your account.

## Continue with George's tutorials

- [When Excel users actually need an agent](https://stringfestanalytics.com/microsoft-365-agent-builder-excel-users/)
- [Original PDF expense-report example](https://stringfestanalytics.com/how-to-create-an-expense-report-agent-with-copilot-365/)
- [Adding skills to a Microsoft 365 agent](https://stringfestanalytics.com/microsoft-365-agent-skills-ap-review/)
- [Reading and editing SKILL.md](https://stringfestanalytics.com/markdown-copilot-excel-skill-md/)

The receipt PDFs and `ExpenseCodes.xlsx` are unchanged from [the original expense demo repository](https://github.com/stringfestdata/copilot-365-expense-pdf-reader-demo). The instructions and receipt-review skill are a webinar adaptation. The older article calls the workbook ExpenseAccounts.xlsx; use the supplied **ExpenseCodes.xlsx** and the current Word guide.

George's [Excel with Copilot: AI-Driven Data Analysis course](https://www.linkedin.com/learning/excel-with-copilot-ai-driven-data-analysis/welcome-to-copilot-and-ai-powered-excel) is fully free, with no account required.
'''
(r/'README.md').write_text(readme,encoding='utf-8')
copy=(o/'eventbrite-copy.txt').read_text(encoding='utf-8')
copy=copy.replace('Expect live software demonstrations, plain-English explanations, and reusable resources on GitHub.','Expect concise slides, live software demonstrations, plain-English explanations, and a screenshot-based Word learner guide with reusable resources on GitHub.')
copy=copy.replace('No. This is a live demo with documented steps and downloadable resources.','Yes. Concise slides support the live demonstrations, and a Word learner guide includes screenshots and follow-along steps.')
copy=copy.replace('a skill package, and demo notes.','a skill package, the PowerPoint slides, and a screenshot-based Word learner guide.')
(o/'eventbrite-copy.txt').write_text(copy,encoding='utf-8')
with ZipFile(o/'m365-agents-excel-resources.zip','w',ZIP_DEFLATED) as z:
    for p in sorted(r.rglob('*')):
        if p.is_file():z.write(p,p.relative_to(r).as_posix())
files=[]
for p in sorted(r.rglob('*')):
    if p.is_file():
        b=p.read_bytes(); files.append({'path':p.relative_to(r).as_posix(),'bytes':len(b),'sha':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()})
Path('work/publish-manifest-v2.json').write_text(json.dumps(files,indent=2))
print(json.dumps(files))

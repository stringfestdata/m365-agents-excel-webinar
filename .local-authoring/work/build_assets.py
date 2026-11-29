from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import base64,json,zipfile,re,html,hashlib

root=Path(__file__).resolve().parent
repo=root/'reader-repo'
out=root.parent/'outputs'
out.mkdir(exist_ok=True)
logo=Path(r'C:\Users\GeorgeMount\.codex\plugins\cache\claude-cowork\anthropic-skills\1.0.0\skills\stringfest-branding\LOGO\RGB\HORIZONTAL_\RGB HORIZONTAL LOGO - STRINGFEST.png')

# Package only the materials used by this webinar.
with zipfile.ZipFile(repo/'receipt-review.zip','w',zipfile.ZIP_DEFLATED) as z:
    z.write(repo/'receipt-review'/'SKILL.md','SKILL.md')
paths=[repo/'README.md',repo/'demo-notes.md',repo/'agent-instructions.txt',repo/'prompts.txt',repo/'receipt-review'/'SKILL.md',repo/'receipt-review.zip',*sorted((repo/'receipts').iterdir())]
with zipfile.ZipFile(out/'m365-agents-excel-resources.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in paths:z.write(p,p.relative_to(repo))
(root/'publish-files.json').write_text(json.dumps([{'path':str(p.relative_to(repo)).replace('\\','/'),'encoding':'base64','content':base64.b64encode(p.read_bytes()).decode()} for p in paths]),encoding='utf-8')

# Exact logo compositing; its original pixels and aspect ratio are preserved.
im=Image.new('RGB',(2160,1080),'white')
d=ImageDraw.Draw(im)
red='#CF3338'; dark='#1F2120'; gray='#707070'
def font(size,bold=False):return ImageFont.truetype(str(Path('C:/Windows/Fonts')/('ARIALNB.TTF' if bold else 'arial.ttf')),size)
lg=Image.open(logo).convert('RGBA'); lg.thumbnail((650,650),Image.Resampling.LANCZOS)
im.paste(lg,(60,-65),lg)
d.text((120,325),'MICROSOFT 365 AGENTS',font=font(112,True),fill=dark)
d.text((120,465),'FOR EXCEL WORK',font=font(116,True),fill=red)
d.text((125,650),'A practical first look with George Mount',font=font(43),fill=dark)
d.text((125,785),'JANUARY 7, 2027',font=font(45,True),fill=dark)
d.text((125,850),'12:00-12:45 PM EASTERN  |  FREE LIVE DEMO',font=font(33),fill=gray)
d.rectangle((1550,0,2159,1079),fill=dark)
d.text((1620,335),'INSTRUCTIONS',font=font(50,True),fill='white')
d.text((1620,460),'KNOWLEDGE',font=font(50,True),fill='white')
d.text((1620,585),'SKILLS',font=font(50,True),fill='white')
d.text((1620,800),'Build understanding.',font=font(32),fill='white')
d.text((1620,855),'Choose the right tool.',font=font(32),fill='white')
im.save(out/'eventbrite-cover.png',optimize=True)

listing='''Microsoft 365 Agents for Excel: A Practical First Look

SUMMARY
Explore declarative agents, instructions, knowledge, and skills in a practical 45-minute live demo for Excel users.

OVERVIEW
What does a Microsoft 365 agent actually add to your Excel work? Sometimes a useful agent is a very well-prepared chatbot. Sometimes it can help turn a collection of documents into a draft report. The trick is knowing what the setup buys you, and whether the job needs an agent at all.

Join George Mount of Stringfest Analytics for a free, 45-minute live demonstration of Microsoft 365 Copilot agents for Excel users. We'll work through the building blocks using practical examples drawn from George's existing tutorials, with time to follow along and inspect the results.

You'll leave with a clearer understanding of:
- What a declarative agent is and when a prepared assistant is useful.
- How instructions, knowledge sources, and capabilities work together.
- Where reusable skills fit, and what still needs checking.
- How to choose among an agent, a skill, a regular Copilot prompt, Power Query, and other Excel tools.

Expect live software demonstrations, plain-English explanations, and reusable resources on GitHub. The examples may change with Microsoft 365's available features; the focus is learning how to make sound choices and check useful results.

This session is for Excel users, analysts, and finance or operations professionals who want a practical starting point. No coding experience is needed. Bring a recurring task you would like to simplify.

Follow along if your work or school account provides Microsoft 365 Copilot Agent Builder and the relevant file and skill capabilities. Access varies by license and organization settings. You are equally welcome to watch and try the resources afterward.

Thursday, January 7, 2027 | 12:00-12:45 p.m. Eastern
Free online session. Online access: https://social.stringfestanalytics.com/events
Resources: https://github.com/stringfestdata/m365-agents-excel-webinar

The presenter demonstrations will be recorded for possible reuse as standalone learning videos. Please keep confidential information out of questions and shared examples.

George Mount is the founder of Stringfest Analytics, a Microsoft Excel MVP, author, and LinkedIn Learning instructor who helps professionals use Excel for analytics, automation, and AI.

FAQ
Do I need a Copilot license to attend?
No software access is needed to watch. Following along requires the relevant Microsoft 365 Agent Builder features in your account; individual capabilities can have additional requirements.

Will there be slides?
No. This is a live demo with documented steps and downloadable resources.

Where are the resources?
The dedicated GitHub repository contains sample files, instructions, prompts, a skill package, and demo notes. You can download the ZIP without a GitHub account.

Will we build a specific finished solution?
The session teaches the building blocks and how to judge the results. Demonstrations may be adjusted to current features and the pace of the group.
'''
(out/'eventbrite-copy.txt').write_text(listing,encoding='utf-8')

private='''# Presenter guide

January 7, 2027, noon to 12:45 p.m. Eastern. No slides. Use the shared online access page: https://social.stringfestanalytics.com/events.

## The teaching arc

Start with a useful, very focused chatbot. Add receipt processing and an Excel output. Then move the repeatable method into a skill. Keep asking what each added piece earns. The public listing promises topics and outcomes, not a fixed successful sequence of clicks.

## Prepare one comfortable demonstration

Rehearse the three configurations in your Microsoft 365 account before the event. The copied source files and the checks below were inspected; the new receipt-review skill has not yet been run in the live host. Keep VERSION 2 as the fallback if skill upload is unavailable. Recheck the current interface and licensing rather than repeating the older article's Copilot Pro prerequisite or a universal Frontier requirement. Current detail pages do not establish the same preview restriction shown in some search snippets.

Have the GitHub demo notes, the five sample PDFs, ExpenseCodes.xlsx, agent-instructions.txt, prompts.txt, and SKILL.md open. Use a clean preview conversation at each stage. Keep a saved working agent available so a slow setup does not consume the session. Only call it a demonstrated result after opening and checking the actual output.

Record the shared app and presenter. Keep attendee names, private chats, notifications, and unrelated tabs outside the captured area. Use readable zoom. Do not introduce a slide deck or a second elaborate project.

## Run of show

| Minutes | Teach and demonstrate | End with |
|---|---|---|
| 0-3 | Welcome, easy choice, access, and the useful result | Clear scope and permission to watch |
| 3-13 | What declarative means; why use an agent; configure a reference chatbot | Taxi code with source support; an uncovered question |
| 13-28 | Extend the same agent; one receipt, then five PDFs and an Excel report | Five rows, 458.04, missing date and ambiguous purpose visible |
| 28-39 | Open SKILL.md, upload ZIP, shorten the agent instructions, reuse the procedure | Explain role versus method and compare source checks |
| 39-43 | Choose agents versus prompts, skills, Power Query; focused questions | Smallest useful tool for three concrete jobs |
| 43-45 | One next action and brief invitation to continue learning | Finish on time |

If running late, process the one clear receipt live and inspect the other four source cases without waiting through another full generation. Preserve the skill explanation, one source check, and the tool-choice discussion. Skip extra votes and optional runs. Do not conceal a failed generation or imply an unexecuted skill worked.

## Short participation prompts

Each prompt gets one eight-second wait. Acknowledge actual replies only, then continue. Watching is welcome; no live typing is required to participate.

| When | Exact prompt and choices | Debrief | Calm transition if nobody replies |
|---|---|---|---|
| First minute | Which would help you more: FIND an answer or BUILD a report? Type FIND or BUILD. Watching is welcome too. | Both are useful; the demo grows from FIND into BUILD. | We'll start with finding an answer, then use the same setup to build a report. |
| About 10 minutes | Our reference has no software account. GUESS or ASK? | ASK. A missing account is a gap to resolve, not a reason to invent a code. | I'll check what the reference actually covers before choosing a code. |
| About 18 minutes | The receipt has no date. TODAY or BLANK? | BLANK, with a visible note. The current date is not evidence. | We'll leave it blank and make the missing date easy to spot. |
| About 27 minutes | Where should the repeatable receipt procedure live: ROLE or SKILL? | SKILL for modular reuse; the agent keeps its overall role and boundaries. | Let's open the procedure as a skill and see what belongs there. |
| About 39 minutes | The same clean CSV arrives every month. QUERY or AGENT? | Start with a Power Query import and refresh. An agent may help explain results, but the repeatable transformation need not be generative. | I'll start with a refreshable query for that job. |
| About 41 minutes | Which step should I revisit: SOURCES, RECEIPTS, or SKILLS? Full questions are welcome too. | Briefly revisit a real request. | One useful thing to revisit is that editing a local skill does not update the uploaded copy. |
| Close | For your next task, choose PROMPT, QUERY, SKILL, or AGENT. | Try the smallest useful version and check one known answer. | Choose one recurring task and test a small version against an answer you already know. |

## Three potential standalone YouTube lessons

These are planned recording ranges, not final chapter timestamps. Choose the strongest two or three after viewing the actual recording. Each starts with a fresh problem statement and ends with a checked result. Pause briefly between blocks. Keep chat votes outside the lesson opening and closing where possible.

| Planned range | Suggested opening, spoken naturally | Standalone lesson and payoff |
|---|---|---|
| 3-13 min | What does a declarative agent actually do? Let's give one a small reference file and a job we can check. | What is a Microsoft 365 declarative agent? Show configuration, a grounded answer, and an honest knowledge gap. |
| 13-28 min | These receipt PDFs need to become a draft Excel report. Let's build the workflow and check what it gets right and what is still missing. | Turn receipt PDFs into an Excel expense report. Briefly recap the knowledge and instructions so the excerpt stands alone. |
| 28-43 min | If you keep repeating the same procedure, you can package it as a skill. Here's what changes, and when you may not need an agent at all. | Add a reusable skill to a Microsoft 365 agent. Show packaging, installation, a checked run or an accurately explained limitation, and the tool-choice conclusion. |

After editing, derive chapters from the final video, not these planned ranges. Include readable landscape demos, accurate captions, and the established Stringfest thumbnail style. No Shorts are planned: the screen details need room. Do not fabricate chapter times, finished thumbnails, or successful software results before recording.

For clips, use one primary business invitation: the Modern Excel & AI Skills membership at https://store.stringfestanalytics.com/l/mxlais. The GitHub resource download is supporting access. Do not promise a replay location or benefit beyond the offer's actual contents. Publication, views, retention, conversions, and actual editing effort remain unmeasured. This session's value is a modest reuse experiment, not proven ROI.

## Technical demo notes

The following is the same technical walkthrough published in the reader repository. It contains copy-ready setup references and the numerical checks.
'''

# A small renderer for the limited Markdown structures authored in this pack.
def inline(s):
    s=html.escape(s)
    s=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',r'<a href="\2">\1</a>',s)
    s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
    s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
    return s
def render(md):
    lines=md.splitlines(); result=[]; para=[]; i=0
    def flush():
        if para:result.append('<p>'+inline(' '.join(para))+'</p>');para.clear()
    while i<len(lines):
        line=lines[i]
        if not line.strip():flush();i+=1;continue
        if line.startswith('|'):
            flush();rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                vals=[c.strip() for c in lines[i].strip('|').split('|')]
                if not all(re.fullmatch(r'[:\- ]+',c) for c in vals):rows.append(vals)
                i+=1
            result.append('<div class="table-wrap"><table>'+''.join('<tr>'+''.join(('<th>' if k==0 else '<td>')+inline(c)+('</th>' if k==0 else '</td>') for c in row)+'</tr>' for k,row in enumerate(rows))+'</table></div>');continue
        m=re.match(r'^(#{1,3}) (.*)',line)
        if m:flush();level=len(m[1]);result.append(f'<h{level}>'+inline(m[2])+f'</h{level}>')
        elif re.match(r'^\d+\. ',line):flush();result.append('<p class="step">'+inline(line)+'</p>')
        elif line.startswith('- '):flush();result.append('<p class="bullet">'+inline(line[2:])+'</p>')
        else:para.append(line)
        i+=1
    flush();return '\n'.join(result)
logo_url='data:image/png;base64,'+base64.b64encode(logo.read_bytes()).decode()
style='''body{background:#fff;color:#1F2120;font:18px/1.6 Arial,sans-serif;margin:0}main{max-width:1060px;margin:auto;padding:40px 54px 90px}.brand{width:360px;height:150px;object-fit:contain;object-position:center}h1{font-size:38px;line-height:1.2;color:#CF3338;margin:30px 0 20px}h2{font-size:27px;line-height:1.3;margin:40px 0 16px;color:#CF3338}h3{font-size:22px}p{margin:14px 0}a{color:#A82529}code{background:#F3F3F3;padding:2px 4px;font-size:.9em}.table-wrap{overflow:auto}table{border-collapse:collapse;width:100%;font-size:15px;line-height:1.5;margin:20px 0}th{text-align:left;background:#1F2120;color:white;padding:12px}td{vertical-align:top;border-bottom:1px solid #D8D8D8;padding:12px}tr:nth-child(even){background:#FAFAFA}.step{padding-left:18px}.bullet{border-left:3px solid #CF3338;padding-left:16px}.meta{font-size:14px;color:#707070}@media print{main{padding:0}body{font-size:11pt}h1{font-size:25pt}h2{font-size:18pt;break-after:avoid}table{font-size:9pt}tr{break-inside:avoid}.brand{width:250px;height:100px}}'''
doc='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Stringfest presenter demo notes</title><style>'+style+'</style><main><img class="brand" alt="Stringfest Analytics" src="'+logo_url+'"><p class="meta">GEORGE MOUNT · INSTRUCTOR COPY · JANUARY 2027</p>'+render(private)+'<hr>'+render((repo/'demo-notes.md').read_text(encoding='utf-8'))+'</main></html>'
(out/'presenter-demo-notes.html').write_text(doc,encoding='utf-8')
(out/'demo-notes.md').write_text((repo/'demo-notes.md').read_text(),encoding='utf-8')
print(json.dumps({'reader_files':[str(p.relative_to(repo)) for p in paths],'outputs':[p.name for p in out.iterdir()],'skill_zip':zipfile.ZipFile(repo/'receipt-review.zip').namelist(),'receipt_total':sum([25.07,101.28,43.45,265.55,22.69])}))

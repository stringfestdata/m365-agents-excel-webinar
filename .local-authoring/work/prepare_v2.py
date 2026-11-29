from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import shutil,json
ROOT=Path(__file__).resolve().parent.parent
W=ROOT/'work'; A=W/'v2-assets'; A.mkdir(exist_ok=True)
OUT=ROOT/'outputs'
source=Path('C:/Users/GeorgeMount/.codex/generated_images/01a21e5d-b139-7ba2-a673-927a55ed407a/exec-3e2f9d19-60f7-4240-b2eb-a28487f73024.png')
shutil.copy2(source,A/'artwork.png')
logo=Path('C:/Users/GeorgeMount/.codex/plugins/cache/claude-cowork/anthropic-skills/1.0.0/skills/stringfest-branding/LOGO/RGB/HORIZONTAL_/RGB HORIZONTAL LOGO - STRINGFEST.png')
shutil.copy2(logo,A/'official-logo.png')
# Remove only the surrounding empty white canvas for practical placement. No logo pixels are altered.
im=Image.open(logo).convert('RGB'); import PIL.ImageChops as IC
bbox=IC.difference(im,Image.new('RGB',im.size,'white')).getbbox(); im.crop(bbox).save(A/'logo-trim.png')
sources={
 'agent-home':'95aa493f17d4bce1','agent-details':'f15343b4a3687063','knowledge':'df0d2f1581508201',
 'capabilities':'682460d9e2c98657','upload-receipts':'62c84e888507a55a'}
temp=Path('C:/Users/GEORGE~1/AppData/Local/Temp/browser-use/assets/917d21a1-1de5-4f0e-964c-3c1938f74fa2')
for name,code in sources.items():
 Image.open(temp/(code+'.png')).convert('RGB').save(A/(name+'.png'))
Image.open('C:/Users/GEORGE~1/AppData/Local/Temp/browser-use/assets/9c9332d8-ef4a-4d9a-9e91-38e25816b27a/341448dccf68ffe7.png').convert('RGB').save(A/'skills-config.png')
canvas=Image.new('RGB',(2160,1080),'white')
art=Image.open(A/'artwork.png').convert('RGB')
# Preserve the illustration aspect ratio, centered vertically, without a border or letterbox.
art.thumbnail((2160,1080),Image.Resampling.LANCZOS)
canvas.paste(art,((2160-art.width)//2,(1080-art.height)//2))
d=ImageDraw.Draw(canvas)
font=lambda s,b=False:ImageFont.truetype('C:/Windows/Fonts/'+('arialbd.ttf' if b else 'arial.ttf'),s)
logo_im=Image.open(A/'logo-trim.png'); logo_im.thumbnail((570,140),Image.Resampling.LANCZOS);canvas.paste(logo_im,(145,115))
d.text((145,300),'MICROSOFT 365',font=font(66,True),fill='#1F2120')
d.text((145,385),'AGENTS',font=font(124,True),fill='#CF3338')
d.text((145,530),'FOR EXCEL',font=font(88,True),fill='#1F2120')
d.text((150,677),'A practical first look',font=font(43),fill='#1F2120')
d.text((150,795),'FREE LIVE WEBINAR',font=font(26,True),fill='#CF3338')
d.text((150,857),'with George Mount',font=font(34),fill='#707070')
canvas.save(OUT/'eventbrite-cover-v2.png')
print(json.dumps({'cover':str(OUT/'eventbrite-cover-v2.png'),'size':canvas.size,'images':{p.name:Image.open(p).size for p in A.glob('*.png')}}))

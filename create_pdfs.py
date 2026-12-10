from pathlib import Path
import json, re
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, PageBreak
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader

ROOT=Path(__file__).parent
DEST=ROOT/'downloads';DEST.mkdir(exist_ok=True)
CONTENT=json.loads((ROOT/'data/study-content.json').read_text(encoding='utf-8'))
FONTS=Path('C:/Windows/Fonts')
for name,file in [('Body','segoeui.ttf'),('Bold','segoeuib.ttf'),('Serif','georgia.ttf')]:
 pdfmetrics.registerFont(TTFont(name,str(FONTS/file)))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='Bold',italic='Body',boldItalic='Bold')
GREEN=colors.HexColor('#286b5c');TEXT=colors.HexColor('#23342f');MUTED=colors.HexColor('#637063');PALE=colors.HexColor('#eef2e8')
def safe(t):return escape(re.sub('[\u2010-\u2015\u2212]','-',str(t))).replace('\n','<br/>')
styles={
 'title':ParagraphStyle('title',fontName='Serif',fontSize=31,leading=36,textColor=TEXT,spaceAfter=14),
 'h1':ParagraphStyle('h1',fontName='Serif',fontSize=22,leading=27,textColor=GREEN,spaceBefore=15,spaceAfter=13,keepWithNext=True),
 'h2':ParagraphStyle('h2',fontName='Bold',fontSize=13,leading=18,textColor=TEXT,spaceBefore=15,spaceAfter=8,keepWithNext=True),
 'body':ParagraphStyle('body',fontName='Body',fontSize=9.5,leading=14.4,textColor=TEXT,spaceAfter=7),
 'muted':ParagraphStyle('muted',fontName='Body',fontSize=9,leading=13,textColor=MUTED,spaceAfter=9),
 'question':ParagraphStyle('question',fontName='Bold',fontSize=9,leading=13.5,textColor=TEXT,spaceBefore=6,spaceAfter=3,keepWithNext=True),
 'answer':ParagraphStyle('answer',fontName='Body',fontSize=9,leading=13.5,textColor=MUTED,spaceAfter=4),
 'tiny':ParagraphStyle('tiny',fontName='Body',fontSize=7.2,leading=10.5,textColor=MUTED,spaceAfter=7),
 'cheadh':ParagraphStyle('cheadh',fontName='Serif',fontSize=17,leading=22,textColor=GREEN,spaceAfter=9),
 'cheat':ParagraphStyle('cheat',fontName='Body',fontSize=9,leading=13.5,textColor=TEXT,spaceAfter=9),
}
def para(t,key='body'):return Paragraph(safe(t),styles[key])
def frame(canvas,doc):
 canvas.saveState();w,h=letter
 canvas.setStrokeColor(colors.HexColor('#dce3d7'));canvas.line(44,h-40,w-44,h-40)
 canvas.setFont('Bold',8);canvas.setFillColor(GREEN);canvas.drawString(44,h-29,'FIELDNOTES  /  TEXAS ALL LINES ADJUSTER')
 canvas.setFont('Body',7);canvas.setFillColor(MUTED);canvas.drawString(44,26,'Outline effective 09/01/2026 | Sources checked 10/28/2026 | Independent study material')
 canvas.drawRightString(w-44,26,str(doc.page));canvas.restoreState()
def doc(path,story):
 SimpleDocTemplate(str(path),pagesize=letter,rightMargin=44,leftMargin=44,topMargin=58,bottomMargin=45,title=path.stem.replace('-',' ').title(),author='Fieldnotes study desk').build(story,onFirstPage=frame,onLaterPages=frame)

story=[para('The study guide.','title'),para('Texas All Lines Adjuster / InsTX-ALAdj16','h2'),para('Read the rule. Recall the distinction. Work the scenario.','muted')]
story.append(para('Exam blueprint','h2'))
rows=[[para('DOMAIN','tiny'),para('WEIGHT','tiny'),para('ITEMS*','tiny')]]
for d in CONTENT['domains']: rows.append([para(d['name']),para(f"{d['weight']}%"),para(str(d['items']))])
tbl=Table(rows,colWidths=[354,85,85]);tbl.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),PALE),('LINEBELOW',(0,0),(-1,-1),.4,colors.HexColor('#dce3d7')),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),3)]));story+=[tbl,Spacer(1,8),para('* Counts are calculated from the printed domain weights and 150 scoreable questions. No separate counts are supplied for homeowners, PAP, CGL, or workers compensation.','tiny')]
story.append(para('Use this guide in a short daily loop','h2'))
for t in ['Read one section and explain each answer without looking. Open its corresponding flashcard deck and grade recall only after revealing the answer.','Practice 10-15 questions. For each miss, write the trigger, the rule, and the exception. Revisit missed cards the next day.','Use the 50-question outline mix to measure progress. It samples 20 product, 20 concept, and 10 Texas questions. Its score is a practice measure, not a licensing exam prediction.']:
 story.append(para(t))
story.append(para('Scope and source quality','h2'))
for n in CONTENT['notes']:story.append(para(n,'muted'))
story.append(para('This is a compact starter guide with 124 flashcards and 72 original practice prompts. General forms vary. The actual policy, endorsements, applicable law, and current official requirements control.','muted'))
story.append(PageBreak())
cards={c['id']:c for c in CONTENT['cards']}
for i,d in enumerate(CONTENT['domains']):
 if i:story.append(PageBreak())
 story.append(para(f"0{i+1} / {d['name']}",'h1'))
 story.append(para(f"{d['weight']}% of scoreable items - {d['items']} of 150, calculated from the outline.",'muted'))
 for s in [s for s in CONTENT['sections'] if s['domain']==d['id']]:
  story.append(para(s['id']+' | '+s['title'],'h2'));story.append(para(s['intro']))
  for ident in s['cardIds']:
   c=cards[ident];story.append(para(c['front'],'question'));story.append(para(c['back'],'answer'))
  story.append(para('Reference: '+s['ruleRef'],'tiny'))
story.append(PageBreak());story.append(para('The outline reference map.','title'))
story.append(para('This topic map was aligned to a third-party outline that is not distributed with this project. It retains known citation ambiguities rather than silently repairing them.','muted'))
for topic,title,ref in CONTENT['references']:
 story.append(para(topic+' | '+title,'h2'));story.append(para(ref,'body'))
story.append(para('Source ambiguity to check','h2'));story.append(para(CONTENT['notes'][-1]))
story.append(para('Sources and follow-up reading','h1'))
source_cells=[]
for key,s in CONTENT['sources'].items():
 url=s['url'] or s['note']
 source_cells.append([para(s['title'],'question'),para(url,'tiny')])
source_rows=[]
for i in range(0,len(source_cells),2):source_rows.append([source_cells[i],source_cells[i+1] if i+1<len(source_cells) else []])
source_table=Table(source_rows,colWidths=[262,262]);source_table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),13)]));story.append(source_table)
doc(DEST/'texas-adjuster-study-guide.pdf',story)

# Two compact pages, two columns per page. Keep sections whole for scanning.
story=[para('The quick reference.','title'),para('Texas All Lines Adjuster | Memorize the distinctions; check the exceptions.','muted')]
for page in range(2):
 if page:story += [PageBreak(),para('The quick reference.','title'),para('Coverage, conduct, and workers compensation.','muted')]
 subset=CONTENT['cheat'][page*4:page*4+4]
 cols=[]
 for half in [subset[:2],subset[2:]]:
  flow=[]
  for s in half:
   flow.append(para(s['title'],'cheadh'))
   for t in s['items']:flow.append(para(t,'cheat'))
   flow.append(Spacer(1,14))
  cols.append(flow)
 table=Table([[cols[0],cols[1]]],colWidths=[262,262]);table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),18)]));story.append(table)
 if page==1:
  story.append(Spacer(1,12));story.append(para('Sources: a non-distributed outline used for topic scope; TIC 542.051-.061 and 4102.163; Texas Labor Code 408.082; and TDI home, auto, commercial property, CE, and workers compensation guides. Full URLs and the statutory map are in the study guide. This is a pre-exam study aid, not permitted exam reference material.','tiny'))
doc(DEST/'texas-adjuster-cheat-sheet.pdf',story)

for file in DEST.glob('*.pdf'):print(file.name,len(PdfReader(file).pages),'pages')

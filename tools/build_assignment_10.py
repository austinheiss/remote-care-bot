#!/usr/bin/env python3
"""Export Assignment 10 from Markdown and generate current design diagrams.

Requires Tectonic, ReportLab, pypdf, Pillow and pdftoppm. Private ratings are optional,
read only from ignored private_submission/, and never copied into public files.
"""
from pathlib import Path
import html, subprocess, argparse, math
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
try:
 from .assignment10_latex import export_latex, compile_tex
except ImportError:
 from assignment10_latex import export_latex, compile_tex

ROOT=Path(__file__).resolve().parents[1]
NAVY=colors.HexColor('#183447');TEAL=colors.HexColor('#24676A')
INK=colors.HexColor('#263746');PALE=colors.HexColor('#EDF3F4')
FONT_DIR=Path('/System/Library/Fonts/Supplemental')
if (FONT_DIR/'Times New Roman.ttf').exists():
 for name,filename in [('TNR','Times New Roman.ttf'),('TNR-Bold','Times New Roman Bold.ttf'),('TNR-Italic','Times New Roman Italic.ttf'),('TNR-BoldItalic','Times New Roman Bold Italic.ttf')]:
  pdfmetrics.registerFont(TTFont(name,str(FONT_DIR/filename)))
 pdfmetrics.registerFontFamily('TNR',normal='TNR',bold='TNR-Bold',italic='TNR-Italic',boldItalic='TNR-BoldItalic')
 FONT='TNR'
else:FONT='Times-Roman'
BOLD='TNR-Bold' if FONT=='TNR' else 'Times-Bold'

def widths(rows):
 n=len(rows[0]);h=' '.join(rows[0]).lower()
 if n==2:return [.30,.70]
 if n==3:
  if rows[0][0]=='Layer':return [.20,.17,.63]
  if rows[0][0] in ['Requirement','Milestone','Test case']:return [.19,.20,.61] if rows[0][0]=='Milestone' else [.14,.32,.54]
  return [.23,.49,.28]
 if n==4:
  if rows[0][0]=='Version':return [.09,.15,.55,.21]
  if rows[0][0]=='ID' and 'assumption' in h:return [.08,.58,.17,.17]
  if rows[0][0]=='Metric':return [.19,.34,.29,.18]
  if rows[0][0]=='Milestone':return [.21,.41,.14,.24]
  if rows[0][0]=='ID / boundary':return [.18,.30,.24,.28]
  if rows[0][0]=='Component':return [.21,.19,.46,.14]
  if rows[0][0]=='Requirement':return [.13,.20,.36,.31]
  if 'verification method' in h:return [.12,.40,.13,.35]
  return [.18,.32,.30,.20]
 if n==5:
  if 'req id' in h:return [.11,.19,.31,.13,.26]
  if 'expected result' in h:return [.10,.19,.32,.29,.10]
  if 'moscow' in h:return [.10,.45,.08,.15,.22]
  return [.24,.19,.19,.19,.19]
 if n==6:return [.10,.17,.22,.14,.18,.19]
 return [1/n]*n

def export_markdown(src,dst):
 """Export Markdown as editable LaTeX and compile the matching report PDF."""
 return export_latex(src,dst,widths)

def diagram(name,title,subtitle,build,height=430):
 tmp=ROOT/'tmp/assignment10/diagrams';tmp.mkdir(parents=True,exist_ok=True)
 pdf=tmp/f'{name}.pdf';c=canvas.Canvas(str(pdf),pagesize=(580,height))
 c.setFillColor(colors.white);c.rect(0,0,580,height,fill=1,stroke=0)
 c.setFillColor(NAVY);c.setFont(BOLD,16);c.drawString(18,height-28,title)
 c.setFont(FONT,9);c.setFillColor(INK);c.drawString(18,height-45,subtitle)
 build(c)
 c.showPage();c.save()
 dest=ROOT/'Design_Diagrams'/name
 subprocess.run(['pdftoppm','-singlefile','-r','150','-png',str(pdf),str(dest)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)

def box(c,x,y,w,h,title,detail='',fill=PALE):
 c.setFillColor(fill);c.setStrokeColor(TEAL);c.setLineWidth(.7);c.roundRect(x,y,w,h,5,fill=1,stroke=1)
 p=Paragraph(html.escape(title),ParagraphStyle('dt',fontName=BOLD,fontSize=10,leading=12,textColor=NAVY,alignment=1))
 _,ph=p.wrap(w-10,h);p.drawOn(c,x+5,y+h-8-ph)
 if detail:
  p=Paragraph(html.escape(detail),ParagraphStyle('dd',fontName=FONT,fontSize=8.5,leading=10.3,textColor=INK,alignment=1))
  _,ph=p.wrap(w-12,h);p.drawOn(c,x+6,y+6)

def arrow(c,x1,y1,x2,y2,label='',lx=None,ly=None):
 c.setStrokeColor(TEAL);c.setFillColor(TEAL);c.setLineWidth(.9);c.line(x1,y1,x2,y2)
 angle=math.atan2(y2-y1,x2-x1);size=4
 p=c.beginPath();p.moveTo(x2,y2);p.lineTo(x2-size*math.cos(angle-.5),y2-size*math.sin(angle-.5));p.lineTo(x2-size*math.cos(angle+.5),y2-size*math.sin(angle+.5));p.close();c.drawPath(p,fill=1)
 if label:
  c.setFont(FONT,8);c.setFillColor(INK);c.drawString(lx if lx is not None else (x1+x2)/2+3,ly if ly is not None else (y1+y2)/2+4,label)

def generate_diagrams():
 def d0(c):
  c.setDash(4,3);c.setStrokeColor(colors.HexColor('#98ADB4'));c.roundRect(14,48,552,238,7,fill=0,stroke=1);c.setDash()
  c.setFont(BOLD,9);c.setFillColor(TEAL);c.drawString(25,270,'ROBOT: LOCAL AUTHORITY')
  for x,title,detail in [(24,'Caregiver app','Foreground call requests'),(214,'Call server','Pairing and call outcomes'),(404,'Identity provider','OIDC / PKCE')]:box(c,x,326,152,45,title,detail)
  for x,title,detail in [(24,'Resident controls','Accept / Follow / Stop / Privacy'),(214,'Call manager','Context and local grants'),(404,'Audio/video calling','Accepted live media only')]:box(c,x,196,152,54,title,detail)
  for x,title,detail in [(24,'Person tracking','Selected fresh observations'),(214,'Motion control','Local gates and expiry'),(404,'Robot platform','Caster / stowed mast / feedback')]:box(c,x,86,152,54,title,detail)
  arrow(c,176,348,214,348,'I1',184,353);arrow(c,366,348,404,348,'I14',375,353)
  arrow(c,290,326,290,250,'I2',297,297)
  arrow(c,176,223,214,223,'I3',184,228);arrow(c,366,223,404,223,'I5',375,228)
  arrow(c,290,196,290,140,'I6',297,165);arrow(c,214,196,156,140,'I8',181,166)
  arrow(c,176,112,214,112,'I7',184,117);arrow(c,366,112,404,112,'I11',374,117)
  arrow(c,480,140,480,196,'I10',487,164)
  c.setFont(FONT,8);c.setFillColor(INK)
  c.drawString(25,61,'I4 wired Stop/Privacy gates locally; I9 sensing. I12 encrypted media links robot and app.')
  c.drawString(24,28,'I13 app identity; I15/I16 human interfaces. All I1-I16 contracts are defined in specification section 3.')
 diagram('Final_D0','D0  |  Current system architecture','Eight named design modules; external identity service supports authenticated access.',d0)
 def d1(c):
  box(c,25,278,155,70,'Robot','PK robot_id; last_seen_utc; last_sequence')
  box(c,390,278,165,70,'Caregiver','PK caregiver_id; display_name')
  box(c,207,180,165,84,'Pairing','Composite PK/FKs robot_id + caregiver_id; active')
  box(c,207,59,165,87,'CallAttempt','PK call_id; pair FKs; request_id; outcome and UTC timestamps')
  arrow(c,180,299,230,264,'1 : many',180,278);arrow(c,390,299,350,264,'1 : many',366,278)
  arrow(c,289,180,289,146,'1 : many',297,157)
  box(c,25,73,155,128,'Local volatile state','Context / CallLease; CALL and FOLLOW; target/capture buffers; DriveCommand',colors.HexColor('#F5F6F2'))
  box(c,400,73,155,128,'Integrity rules','One active call per robot; caregiver/request retry deduplication; no stored media',colors.HexColor('#F5F6F2'))
  c.setFillColor(INK);c.setFont(FONT,9);c.drawString(25,30,'Arrows show foreign-key parent relationships. Volatile local authority is not a database permission flag.')
 diagram('Final_D1','D1  |  Call data and authority boundary','SQLite holds call metadata; original media, masks, tokens and signaling are never persisted.',d1,height=410)
 def d2(c):
  left=[('Named authenticated invite','No camera or microphone grant'),('Explicit resident Accept','Current call Context + CALL lease'),('Audio/video calling','Observe device state; confirmed media'),('End / Privacy / area or session fault','Invalidate epoch before cleanup')]
  right=[('Accepted call + Follow + selection','Independent local FOLLOW request'),('Area + held enable + stowed mast','Current local permit and feedback'),('Fresh identity + clearance + profile','Calibration and qualified stop envelope'),('Motion control -> Robot platform','Expiring commands; observed feedback')]
  ys=[344,260,176,92]
  for j,(title,detail) in enumerate(left):box(c,22,ys[j],246,59,title,detail)
  for j,(title,detail) in enumerate(right):box(c,312,ys[j],246,59,title,detail)
  for x in [145,435]:
   for j in range(3):arrow(c,x,ys[j],x,ys[j+1]+59)
  arrow(c,268,289,312,373,'CALL',270,328)
  box(c,22,17,536,49,'Deny or revoke on missing, stale, uncertain or failed evidence','Target loss / Stop: latch FOLLOW off; valid call may continue. Full Privacy: close all capture. No automatic resume.',colors.HexColor('#F8F0E9'))
  arrow(c,145,92,145,66);arrow(c,435,92,435,66)
 diagram('Final_D2','D2  |  Admission, revocation and physical gates','Current profile: two drive wheels + rear caster; enclosed mast raises only while stopped.',d2,height=472)

PUBLIC_DOCS={
 'README.md':'Final_Design_Report.pdf',
 'Design_Diagrams/Final_Design_Baseline.md':'Design_Diagrams/Final_Design_Baseline.pdf',
 'docs/assignment10/Traceability_Matrix.md':'docs/assignment10/Traceability_Matrix.pdf',
 'docs/assignment10/Self_Assessment_Essays.md':'docs/assignment10/Self_Assessment_Essays.pdf',
 'docs/assignment10/Professional_Biographies.md':'docs/assignment10/Professional_Biographies.pdf',
 'notebooks/heiss_notebook.md':'notebooks/heiss_notebook.pdf',
 'Ethics_Statement.md':'Ethics_Statement.pdf',
 'Constraints_Essay.md':'Constraints_Essay.pdf',
 'User_Stories.md':'User_Stories.pdf',
 'Presentation/Current_Scope_Addendum.md':'Presentation/Current_Scope_Addendum.pdf',
 'Week_09_Schema_and_Stack.md':'Week_09_Schema_and_Stack.pdf',
 'Requirements_Document.md':'Requirements_Document.pdf',
 'Technical_Specification.md':'Technical_Specification.pdf',
 'Test_Plan.md':'Test_Plan.pdf',
}
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--only',nargs='*');ap.add_argument('--compile-only',action='store_true',help='Compile existing LaTeX without regenerating it');args=ap.parse_args()
 if args.only:
  docs={k:v for k,v in PUBLIC_DOCS.items() if k in args.only}
 else:
  docs=PUBLIC_DOCS
  if not args.compile_only:generate_diagrams()
 for a,b in docs.items():
  if args.compile_only:compile_tex((ROOT/b).with_suffix('.tex'),ROOT/b)
  else:export_markdown(ROOT/a,ROOT/b)
 private=ROOT/'private_submission/heiss_team_self_assessment.md'
 if private.exists() and (not args.only or private.relative_to(ROOT).as_posix() in args.only):
  if args.compile_only:compile_tex(private.with_suffix('.tex'),private.with_suffix('.pdf'))
  else:export_markdown(private,private.with_suffix('.pdf'))

if __name__=='__main__':main()

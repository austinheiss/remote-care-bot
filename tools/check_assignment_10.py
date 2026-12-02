#!/usr/bin/env python3
"""Check Assignment 10 structure, traceability, notebook and repository links.

This checks documentation, not product behavior or advisor signatures.
"""
from pathlib import Path
from urllib.parse import urlsplit,unquote
import re,json,subprocess,argparse
from pypdf import PdfReader

ROOT=Path(__file__).resolve().parents[1]
TITLES=['Team names including the advisor, and a project abstract of at most 400 ASCII characters','Project Description','User Stories and Design Diagrams','Project Tasks and Timeline','ABET Concerns Essay','PPT Slideshow','Self-Assessment Essays','Professional Biographies','Budget','Appendix']
def slug(t):return re.sub(r'[^\w\- ]','',t.lower()).replace(' ','-')
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--require-tracked',action='store_true');ap.add_argument('--write-report');args=ap.parse_args()
 errors=[];checks=[]
 def check(ok,name):
  checks.append({'check':name,'passed':bool(ok)})
  if not ok:errors.append(name)
 readme=(ROOT/'README.md').read_text()
 headings=re.findall(r'^## (\d+\. .+)$',readme,re.M)
 check(headings==[f'{i}. {t}' for i,t in enumerate(TITLES,1)],'ten official sections in order')
 for i,t in enumerate(TITLES,1):check(f'](#{i}-{slug(t)})' in readme,f'TOC destination {i}')
 abstract=re.search(r'\*\*Abstract \((\d+) ASCII characters\):\*\* (.+)',readme)
 check(abstract and abstract[2].isascii() and len(abstract[2])==int(abstract[1])<=400,'ASCII abstract count')
 trace=json.loads((ROOT/'docs/assignment10/traceability.json').read_text())['rows']
 expected={f'{p}-{i:02}' for p,n in [('REQ',10),('NFR',10),('CON',6)] for i in range(1,n+1)}
 ids=[r['id'] for r in trace];tests={f'TC-{i:03}' for i in range(1,55)}
 check(len(ids)==26 and set(ids)==expected,'all 26 requirements exactly once')
 check({t for r in trace for t in r['tests']}==tests,'all 54 tests have reverse coverage')
 components={'Resident controls','Call manager','Audio/video calling','Person tracking','Motion control','Robot platform','Call server','Caregiver app'}
 check({c for r in trace for c in r['components']}==components,'eight exact component names covered')
 spec=(ROOT/'Technical_Specification.md').read_text();design=(ROOT/'Design_Diagrams/Final_Design_Baseline.md').read_text()
 for r in trace:
  check(bool(r['tests']) and bool(r['components']),f"{r['id']} has design and tests")
  for text,name in [(readme,'README'),(spec,'specification'),(design,'D2')]:
   row=next((l for l in text.splitlines() if l.startswith('| '+r['id']+' |')),'')
   # Specification's constraint table precedes its matrix, so select all matching rows.
   rows='\n'.join(l for l in text.splitlines() if l.startswith('| '+r['id']+' |'))
   check(all(x in rows for x in r['components']+r['tests']),f"{r['id']} agrees in {name}")
 req=(ROOT/'Requirements_Document.md').read_text()
 check({x for x in re.findall(r'^\| ((?:REQ|NFR|CON)-\d\d) \|',req,re.M)}==expected,'requirement source IDs agree')
 testplan=(ROOT/'Test_Plan.md').read_text()
 check(set(re.findall(r'^\| (TC-\d{3}) \|',testplan,re.M))==tests,'test source IDs agree')
 notebook=(ROOT/'notebooks/heiss_notebook.md').read_text()
 check([int(x) for x in re.findall(r'^## Week (\d+) -',notebook,re.M)]==list(range(1,15)),'14 weekly notebook entries')
 check(notebook.count('**Hours:** 4.0')==14 and '**Total hours: 56.0' in notebook,'confirmed weekly hours total 56')
 check(notebook.count('**Reconstructed:**')==14,'all reconstructed weeks labeled')
 tracked=set(subprocess.check_output(['git','ls-files'],cwd=ROOT,text=True).splitlines())
 public_sources=['README.md','Requirements_Document.md','Technical_Specification.md','Test_Plan.md','User_Stories.md','Ethics_Statement.md','Constraints_Essay.md','Design_Diagrams/Final_Design_Baseline.md','docs/assignment10/Traceability_Matrix.md','docs/assignment10/Self_Assessment_Essays.md','docs/assignment10/Professional_Biographies.md','docs/assignment10/Budget.md','docs/assignment10/Submission_Checklist.md','notebooks/heiss_notebook.md','Presentation/Current_Scope_Addendum.md']
 link_count=0
 for name in public_sources:
  src=ROOT/name;text=src.read_text()
  for match in re.finditer(r'!?\[[^\]]*\]\(([^)]+)\)',text):
   target=match[1];parts=urlsplit(target)
   if parts.scheme or target.startswith('mailto:'):continue
   path=(src.parent/unquote(parts.path)).resolve() if parts.path else src
   check(path.exists(),f'local link {name} -> {target}')
   if path.exists() and parts.fragment and path.suffix=='.md':
    anchors={slug(x) for x in re.findall(r'^#{1,6} (.+)$',path.read_text(),re.M)}
    check(unquote(parts.fragment) in anchors,f'anchor {name} -> {target}')
   if args.require_tracked and path.exists():check(path.relative_to(ROOT).as_posix() in tracked,f'tracked link {name} -> {target}')
   link_count+=1
 check(not any(p.startswith('private_submission/') for p in tracked),'confidential assessment absent from tracked files')
 for name in ['Final_Design_Report.pdf','notebooks/heiss_notebook.pdf','Design_Diagrams/Final_Design_Baseline.pdf','Requirements_Document.pdf','Technical_Specification.pdf','Test_Plan.pdf']:
  p=ROOT/name
  check(p.exists() and len(PdfReader(p).pages)>0,f'valid PDF {name}')
 if (ROOT/'Final_Design_Report.pdf').exists():
  pdf=PdfReader(ROOT/'Final_Design_Report.pdf');text='\n'.join(p.extract_text() or '' for p in pdf.pages)
  check('56 hours' in text and 'TC-054' in text,'README export includes hours and last test')
 report={'date':'2026-12-02','checks':len(checks),'passed':sum(x['passed'] for x in checks),'links_checked':link_count,'failures':errors,'product_tests':'54 Not Run','remaining_user_records':['separate final advisor assessment or course acceptance of signed project approval','individual reflection and peer-comment author review']}
 if args.write_report:
  out=Path(args.write_report);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps(report,indent=2));raise SystemExit(bool(errors))
if __name__=='__main__':main()

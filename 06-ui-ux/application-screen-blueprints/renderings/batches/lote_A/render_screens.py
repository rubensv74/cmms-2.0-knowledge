from pathlib import Path
from xml.sax.saxutils import escape
import subprocess

OUT=Path(__file__).resolve().parent/'assets'
OUT.mkdir(parents=True,exist_ok=True)
NAVY='#001B2A'; BLUE='#2563EB'; SURFACE='#F1F5F9'; TEXT='#0D1B2A'; MUTED='#64748B'; LINE='#DDE5ED'; GREEN='#10B981'; PALE='#EFF6FF'; WHITE='#FFFFFF'; AMBER='#F59E0B'; DARKBLUE='#12384B'

def rect(x,y,w,h,fill=WHITE,stroke='none',r=0,sw=1):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def line(x1,y1,x2,y2,color=LINE,sw=1):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}"/>'
def txt(x,y,s,size=14,color=TEXT,weight=400,anchor='start',letter=0):return f'<text x="{x}" y="{y}" font-family="Montserrat,Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}" letter-spacing="{letter}">{escape(str(s))}</text>'
def circle(cx,cy,r,fill,stroke='none',sw=1):return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def pill(x,y,w,label,fill=PALE,color=BLUE):return rect(x,y,w,26,fill,'none',13)+txt(x+w/2,y+18,label,10,color,700,'middle',.5)
def button(x,y,w,label,primary=False,disabled=False):
    fill='#E2E8F0' if disabled else (BLUE if primary else WHITE); stroke='none' if primary or disabled else LINE; color='#94A3B8' if disabled else (WHITE if primary else TEXT)
    return rect(x,y,w,38,fill,stroke,7,1)+txt(x+w/2,y+24,label,12,color,700,'middle')
def pump_icon(x,y,scale=1):
    return f'''<g transform="translate({x} {y}) scale({scale})" stroke="{BLUE}" fill="none" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
    <path d="M10 43h66M22 43V58h44V43M33 58v8M56 58v8M14 66h60"/>
    <circle cx="43" cy="30" r="18" fill="#EFF6FF"/><path d="M43 12c12 6 14 22 3 30-7 5-18 2-20-7-2-8 7-12 17-11z" fill="#DBEAFE"/><path d="M61 30h18M25 30H9M43 12V4"/>
    </g>'''
def shell(page_title,breadcrumb,active,scope='No project selected',synthetic=False):
    parts=[rect(0,0,1600,900,'#F8FAFC'),rect(0,0,176,900,NAVY)]
    # Brand
    parts += [rect(24,22,34,34,'url(#brand)',r=10),txt(41,45,'C',18,WHITE,700,'middle'),txt(68,39,'CMMS 2.0',15,WHITE,700),txt(68,55,'MAINTENANCE SYSTEM',6.5,'#94A3B8',700,letter=.6)]
    parts += [txt(24,96,'WORKSPACE',9,'#7F98A8',700,letter=1.5)]
    items=[('⌂','Home'),('▦','Assets'),('◈','Reliability Engineering'),('≡','Maintenance Plans'),('▤','Work Orders'),('◷','Planning & Scheduling')]
    y=112
    for icon,label in items:
        sel=label==active
        if sel: parts.append(rect(12,y-3,152,42,DARKBLUE,'none',8))
        parts += [txt(30,y+22,icon,17,'#7DD3FC' if sel else '#8DA4B2',700,'middle'),txt(50,y+22,label,12,WHITE if sel else '#CBD5E1',700 if sel else 500)]
        if sel: parts.append(rect(12,y-3,3,42,'#38BDF8','none',2))
        y+=48
    parts += [line(22,824,154,824,'#244150'),circle(39,852,16,'#C7D2FE'),txt(39,857,'RB',10,'#1E3A8A',700,'middle'),txt(64,850,'Rubén',11,WHITE,700),txt(64,866,'Functional review',9,'#94A3B8')]
    # Top navigation context
    parts += [rect(176,0,1424,58,WHITE),line(176,58,1600,58),txt(206,25,'GLOBAL CONTEXT',8,'#94A3B8',700,letter=1),txt(206,43,scope,12,TEXT,600),txt(1570,36,'RB',11,BLUE,700,'middle')]
    if synthetic: parts += [pill(1338,16,198,'SYNTHETIC DEMO · NOT PRODUCTIVE','#FFF7E6','#9A6700')]
    # Page identity
    parts += [txt(206,88,breadcrumb.upper(),9,MUTED,700,letter=1.0),txt(206,128,page_title,28,TEXT,700),txt(206,153,{'Operations overview':'Select a project to see the maintenance work available in its scope.','Assets':'Find and open an asset within the selected project.','Asset detail':'Review identity, technical context and source availability.'}.get(page_title,''),13,MUTED)]
    # shell radial gradient
    parts.insert(0,'<defs><linearGradient id="brand" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#38BDF8"/><stop offset=".5" stop-color="#2563EB"/><stop offset="1" stop-color="#1E3A8A"/></linearGradient></defs>')
    return parts

def start(name,parts):
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">',*parts,'</svg>']
    p=OUT/f'{name}.svg'; p.write_text('\n'.join(svg),encoding='utf-8')
    subprocess.run(['inkscape',str(p),'--export-filename',str(p.with_suffix('.png')),'--export-width=1600'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)

def ops():
 p=shell('Operations overview','Home / Overview','Home')
 p += [rect(206,180,1360,50,WHITE,LINE,9),txt(226,201,'PROJECT / SCOPE',8,MUTED,700,letter=1),txt(226,221,'No project selected',13,TEXT,700),pill(1412,192,132,'CONTEXT REQUIRED','#FFF7E6','#9A6700')]
 p += [rect(206,248,876,224,WHITE,LINE,12),rect(229,274,64,64,PALE,'none',16),txt(261,316,'⌖',30,BLUE,700,'middle'),txt(314,290,'Choose a project to begin',20,TEXT,700),txt(314,319,'Operational data appears only after a valid project scope is selected.',12,MUTED),txt(314,344,'No workload, alert, risk or maintenance KPI is shown without a defined source.',12,MUTED),button(314,378,164,'Select project',True)]
 # right-side scope explainer
 p += [rect(1100,248,466,224,'#F8FAFC',LINE,12),txt(1126,281,'CURRENT SCOPE',9,BLUE,700,letter=1.1),txt(1126,315,'Not set',22,TEXT,700),line(1126,335,1540,335),txt(1126,365,'A project context is required before the app',12,MUTED),txt(1126,385,'can request project-specific records.',12,MUTED),txt(1126,435,'The selection changes navigation scope only.',10,'#475569',600)]
 p += [txt(206,527,'WORKSPACES',11,TEXT,700,letter=.6),txt(206,549,'Open an area when its project context is available.',11,MUTED)]
 cards=[('Assets','Browse the project asset list.','▦'),('Reliability Engineering','Review asset reliability cases.','◈'),('Maintenance Plans','Open project maintenance plans.','≡')]
 for i,(title,desc,icon) in enumerate(cards):
  x=206+i*458;p += [rect(x,571,438,150,WHITE,LINE,10),rect(x+20,593,42,42,PALE,'none',10),txt(x+41,621,icon,18,BLUE,700,'middle'),txt(x+77,608,title,15,TEXT,700),txt(x+77,632,desc,11,MUTED),txt(x+404,635,'→',18,BLUE,700,'middle'),line(x+20,654,x+418,654),txt(x+20,684,'Select a project to continue',10,'#94A3B8',500)]
 p += [rect(206,751,1360,74,'#F1F5F9','none',8),txt(228,780,'DATA AVAILABILITY',9,MUTED,700,letter=1),txt(228,802,'Operational summaries are withheld until scope, source and freshness are defined.',12,'#475569',600),txt(1544,802,'No figures fabricated',10,'#64748B',700,'end')]
 p += [txt(206,870,'DESIGN CONCEPT · EMPTY PROJECT CONTEXT · NOT STUDIO VALIDATED',9,'#94A3B8',700,letter=.5)]
 start('OPS-01_Operations_Overview_v0.1',p)

def assets_empty():
 p=shell('Assets','Assets / Asset list','Assets')
 p += [rect(206,180,1360,48,WHITE,LINE,9),txt(226,200,'PROJECT',8,MUTED,700,letter=1),txt(226,218,'No project selected',12,TEXT,700),pill(1407,191,137,'SELECT PROJECT','#EFF6FF',BLUE)]
 p += [rect(206,244,1360,50,WHITE,LINE,8),rect(221,253,412,32,'#F8FAFC',LINE,6),txt(236,274,'⌕  Asset code or description',11,'#94A3B8'),button(644,253,150,'Equipment type  ▾',False,True),button(803,253,120,'Location  ▾',False,True),button(932,253,142,'Lifecycle  ▾',False,True),button(1083,253,125,'Criticality  ▾',False,True),button(1422,253,122,'Clear filters',False,True)]
 p += [rect(206,310,1360,500,WHITE,LINE,10),rect(206,310,1360,42,'#F8FAFC','none',10),txt(231,337,'ASSET CODE',9,MUTED,700,letter=.5),txt(395,337,'DESCRIPTION',9,MUTED,700,letter=.5),txt(700,337,'EQUIPMENT TYPE',9,MUTED,700,letter=.5),txt(1000,337,'LOCATION',9,MUTED,700,letter=.5),txt(1208,337,'CRITICALITY',9,MUTED,700,letter=.5),txt(1370,337,'LIFECYCLE STATUS',9,MUTED,700,letter=.5),line(206,352,1566,352)]
 # subdued hierarchy emblem and empty state
 p += [rect(744,410,178,132,'#EFF6FF','none',18),line(832,438,832,492,'#93C5FD',4),line(795,464,869,464,'#93C5FD',4),rect(778,425,35,27,WHITE,'#BFDBFE',6),rect(851,425,35,27,WHITE,'#BFDBFE',6),rect(815,485,35,27,WHITE,'#BFDBFE',6),circle(795,438,4,BLUE),circle(868,438,4,BLUE),circle(832,498,4,BLUE)]
 p += [txt(832,580,'Select a project to view assets',19,TEXT,700,'middle'),txt(832,608,'The asset list and filters load only within a valid project scope.',12,MUTED,400,'middle'),txt(832,635,'No query has been sent yet.',11,'#94A3B8',500,'middle'),button(770,665,124,'Select project',True)]
 p += [txt(206,870,'DESIGN CONCEPT · SCOPE REQUIRED · SEARCH AND FILTERS DISABLED',9,'#94A3B8',700,letter=.5)]
 start('AS-01_Assets_List_Empty_Project_v0.1',p)

def assets_loaded():
 p=shell('Assets','Assets / Asset list','Assets','DEMO-PROJECT-P101 · SYNTHETIC',True)
 p += [rect(206,180,1360,48,WHITE,LINE,9),txt(226,199,'PROJECT',8,MUTED,700,letter=1),txt(226,219,'Synthetic demonstration scope · P-101',12,TEXT,700),pill(1402,191,142,'SYNTHETIC SCOPE','#EFF6FF',BLUE)]
 p += [rect(206,244,1360,50,WHITE,LINE,8),rect(221,253,412,32,'#F8FAFC',LINE,6),txt(236,274,'⌕  P-101',11,TEXT),button(644,253,150,'Equipment type  ▾'),button(803,253,120,'Location  ▾'),button(932,253,142,'Lifecycle  ▾'),button(1083,253,125,'Criticality  ▾'),button(1422,253,122,'Clear filters')]
 p += [rect(206,310,1360,416,WHITE,LINE,10),rect(206,310,1360,44,'#F8FAFC','none',10),txt(231,337,'ASSET CODE',9,MUTED,700,letter=.5),txt(395,337,'DESCRIPTION',9,MUTED,700,letter=.5),txt(700,337,'EQUIPMENT TYPE',9,MUTED,700,letter=.5),txt(1000,337,'LOCATION',9,MUTED,700,letter=.5),txt(1208,337,'CRITICALITY',9,MUTED,700,letter=.5),txt(1370,337,'LIFECYCLE STATUS',9,MUTED,700,letter=.5),line(206,354,1566,354)]
 p += [rect(207,355,1358,76,'#EFF6FF','none',0),rect(218,374,4,38,BLUE,'none',2),txt(231,391,'P-101',13,BLUE,700),txt(395,384,'Cooling water centrifugal pump',12,TEXT,600),txt(395,405,'Synthetic fixture · not productive',10,MUTED),txt(700,391,'Pump — Centrifugal Horizontal',11,TEXT,500),txt(1000,391,'Process Unit A',11,TEXT,500),pill(1208,374,116,'Not ratified','#FFF7E6','#9A6700'),pill(1370,374,126,'In operation · demo','#DCFCE7','#166534'),line(206,431,1566,431)]
 # slim info and actions
 p += [rect(206,752,928,70,'#F1F5F9','none',8),txt(226,780,'RESULT SOURCE',9,MUTED,700,letter=1),txt(226,802,'A single candidate record from the synthetic P-101 fixture.',12,'#475569',600),button(1400,768,144,'Open asset',True)]
 p += [txt(206,870,'DESIGN CONCEPT · ONE SYNTHETIC RESULT · CRITICALITY NOT RATIFIED',9,'#94A3B8',700,letter=.5)]
 start('AS-01_Assets_List_P101_Selected_v0.1',p)

def asset_detail():
 p=shell('Asset detail','Assets / P-101 / Overview','Assets','DEMO-PROJECT-P101 · SYNTHETIC',True)
 # hero identity
 p += [rect(206,180,1360,126,WHITE,LINE,10),rect(228,201,84,84,'#EFF6FF','none',16),pump_icon(236,213,.72),txt(333,211,'ASSET IDENTITY · SYNTHETIC FIXTURE',9,BLUE,700,letter=1),txt(333,244,'P-101',25,TEXT,700),txt(333,269,'Cooling water centrifugal pump',14,TEXT,600),txt(333,289,'Pump — Centrifugal Horizontal',11,MUTED),pill(1292,198,116,'IN OPERATION · DEMO','#DCFCE7','#166534'),rect(1418,198,124,26,'#FFF7E6','none',13),txt(1480,215,'CRITICALITY NOT RATIFIED',7.4,'#9A6700',700,'middle',.15)]
 # tabs
 tabs=[('Overview',True),('Technical Profile',False),('Engineering',False),('Visuals',False),('Maintenance',False)]
 x=206
 for label,active in tabs:
  ww=[110,165,116,94,124][tabs.index((label,active))]
  p += [txt(x+ww/2,340,label,12,BLUE if active else MUTED,700 if active else 500,'middle')]
  if active:p += [line(x+10,357,x+ww-10,357,BLUE,3)]
  x+=ww
 p += [line(206,360,1566,360)]
 # technical values + context column
 p += [rect(206,382,840,292,WHITE,LINE,10),txt(230,413,'TECHNICAL PROFILE',10,MUTED,700,letter=1),txt(230,438,'Technical values are not ratified for this baseline',11,'#9A6700',600),line(230,454,1022,454)]
 vals=[('Duty flow','Not ratified',''),('Duty pressure','Not ratified',''),('Manufacturer','Unavailable',''),('Model','Unavailable','')]
 for i,(lab,val,unit) in enumerate(vals):
  col=i%2; row=i//2; bx=230+col*390; by=482+row*83
  p += [rect(bx,by,366,64,'#F8FAFC','none',8),txt(bx+15,by+22,lab,10,MUTED,600),txt(bx+15,by+47,val,17,TEXT,700),txt(bx+330,by+47,unit,11,MUTED,600,'end')]
 p += [rect(1066,382,500,292,WHITE,LINE,10),txt(1090,413,'LOCATION & RELATIONSHIPS',10,MUTED,700,letter=1),txt(1090,444,'Functional location path',11,TEXT,700)]
 path=['Demo Plant','Process Unit A','Cooling Water','Pump Train P-101']
 y=472
 for i,label in enumerate(path):
  p += [circle(1100,y-4,4,BLUE),txt(1115,y,label,11,'#334155',600 if i==3 else 500)]
  if i<len(path)-1:p += [line(1100,y+3,1100,y+18,'#BFDBFE',2)]
  y+=30
 p += [line(1090,590,1542,590),txt(1090,615,'Physical parent',10,MUTED,600),txt(1090,638,'Not supplied in this fixture',11,'#475569',600),txt(1090,657,'Analysis boundary does not create an ADR link.',9,MUTED)]
 # lower sections
 p += [rect(206,695,840,124,WHITE,LINE,10),txt(230,724,'SOURCE & DATA STATUS',10,MUTED,700,letter=1),txt(230,750,'Synthetic fixture for interface validation',12,TEXT,700),txt(230,772,'No productive Asset Master record or external source is represented.',10,MUTED),pill(852,735,160,'SYNTHETIC ONLY','#EFF6FF',BLUE)]
 p += [rect(1066,695,500,124,'#F8FAFC',LINE,10),txt(1090,724,'MAINTENANCE CONTEXT',10,MUTED,700,letter=1),txt(1090,750,'Not available in this concept',12,TEXT,700),txt(1090,772,'No counts, due dates or work orders are inferred.',10,MUTED)]
 p += [txt(206,870,'DESIGN CONCEPT · TYPE ILLUSTRATION · READ ONLY · NOT STUDIO VALIDATED',9,'#94A3B8',700,letter=.5)]
 start('AS-02_Asset_Detail_P101_v0.1',p)

ops();assets_empty();assets_loaded();asset_detail()
print('\n'.join(str(p) for p in sorted(OUT.glob('*'))))

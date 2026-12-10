from pathlib import Path
from xml.sax.saxutils import escape
import base64, subprocess

OUT=Path(__file__).resolve().parent
PUMP=base64.b64encode((OUT/'assets/p101_pump_photo.jpg').read_bytes()).decode()
W,H=1600,900
C={'navy':'#0B1C34','navy2':'#102744','navy3':'#183B61','blue':'#1976D2','teal':'#10B981','green':'#16833C','red':'#D44848','amber':'#946000','ink':'#13243D','muted':'#5C6E85','soft':'#8392A6','line':'#D8E1EB','line2':'#E6EBF1','bg':'#F3F6FA','white':'#FFFFFF','pale':'#EDF5FF','paleteal':'#E7F5F1','palegreen':'#EAF7ED','paleamber':'#FFF3D7','disabled':'#F7F9FB'}
def rect(x,y,w,h,fill=None,stroke='none',r=0,sw=1,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill or C["white"]}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
def ln(x1,y1,x2,y2,color=None,sw=1,dash=''):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color or C["line"]}" stroke-width="{sw}" {f"stroke-dasharray={chr(34)+dash+chr(34)}" if dash else ""}/>'
def txt(x,y,s,size=12,color=None,weight=400,anchor='start',spacing=0):
    return f'<text x="{x}" y="{y}" font-family="Inter, Segoe UI, Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color or C["ink"]}" text-anchor="{anchor}" letter-spacing="{spacing}">{escape(str(s))}</text>'
def circle(cx,cy,r,fill,stroke='none',sw=1):return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def pill(x,y,w,label,fill,color,size=8,h=23):return rect(x,y,w,h,fill,'none',h/2)+txt(x+w/2,y+h/2+size*.34,label,size,color,750,'middle',.2)
def btn(x,y,w,label,primary=False,disabled=False,icon=''):
    fill=C['teal'] if primary else C['white']; stroke='#087D62' if primary else (C['line'] if not disabled else C['line2']); color=C['white'] if primary else (C['soft'] if disabled else C['ink'])
    return rect(x,y,w,35,fill,stroke,6,1)+txt(x+11,y+23,icon,13,color,700)+txt(x+(24 if icon else w/2),y+23,label,10,color,700,'start' if icon else 'middle')
def icon_asset(x,y,color=None):
    c=color or C['blue'];return f'<g transform="translate({x} {y})" fill="none" stroke="{c}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="9" r="5"/><path d="M2 9h2m10 0h2M9 2v2m0 10v2M6 6l6 6m0-6-6 6"/></g>'
def app_defs():
    return f'''<defs><linearGradient id="brand" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1ED1A3"/><stop offset="1" stop-color="#08A879"/></linearGradient><filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#16304e" flood-opacity=".08"/></filter><clipPath id="photo"><rect x="645" y="178" width="280" height="176" rx="8"/></clipPath></defs>'''
def shell(parts,active,scope='Demo Plant · illustrative case',user='John Davis',role='Maintenance Manager'):
    p=parts
    p.extend([rect(0,0,W,H,C['bg']),rect(0,0,W,62,C['navy']),rect(0,62,192,838,C['navy'])])
    # gear-like brand mark, made from clean vector strokes
    p.extend([circle(39,31,16,'url(#brand)'),circle(39,31,5,C['navy']),ln(39,12,39,19,'#35D5AD',3),ln(39,43,39,50,'#35D5AD',3),ln(20,31,27,31,'#35D5AD',3),ln(51,31,58,31,'#35D5AD',3),ln(26,18,31,23,'#35D5AD',3),ln(47,39,52,44,'#35D5AD',3),ln(26,44,31,39,'#35D5AD',3),ln(47,23,52,18,'#35D5AD',3),txt(64,36,'PlantWise',18,C['white'],760),txt(158,36,'CMMS',17,'#DBE4EF',450),txt(205,24,'⌕',22,'#DEE8F4',450),rect(229,10,560,39,'#1C304B','#71839D',7),txt(246,35,'Search PlantWise (assets, work orders, parts, documents...)',11,'#D6E0ED',450),pill(748,17,30,'⌘K','#34465E','#EDF4FB',8,23),rect(812,10,217,40,'#1B304C','#71839D',7),txt(829,35,'▣',14,'#DCE7F4',700),txt(851,35,scope,11,C['white'],650),txt(1007,35,'⌄',14,'#DCE7F4',600),ln(1047,9,1047,53,'#ffffff3c'),txt(1070,35,'♧',18,'#E8EFF8',500),ln(1110,9,1110,53,'#ffffff3c'),circle(1144,31,18,'#E5F0FF'),txt(1144,35,'JD',10,'#234062',800,'middle'),txt(1173,27,user,11,C['white'],700),txt(1173,43,role,9,'#C1CEDD',500),txt(1568,35,'⌄',14,'#D7E2EF',500,'middle')])
    p.extend([txt(20,96,'WORKSPACE',8,'#8195B0',750,spacing=1.1)])
    rows=[('⌂','Overview'),('▧','Asset Management'),('⚒','Work Orders'),('▥','Reliability Engineering'),('⬡','Inventory'),('▤','Reports'),('⚙','Administration')]
    y=112
    for ic,label in rows:
        sel=label==active
        if sel:p.append(rect(8,y,176,46,C['navy3'],'none',6))
        p.extend([txt(27,y+29,ic,17,'#7FEAD1' if sel else '#A8B9CE',650,'middle'),txt(51,y+29,label,11,C['white'] if sel else '#CAD4E1',700 if sel else 500)])
        if sel:p.append(rect(8,y,3,46,'#21CCA4','none',2))
        y+=49
    p.extend([ln(17,832,175,832,'#ffffff2c'),circle(38,861,15,'#E3EDFF'),txt(38,865,'JD',9,'#294569',800,'middle'),txt(62,858,user,10,C['white'],700),txt(62,875,role,8,'#A9B8CB',500)])
    return p
def pagehead(p,title,crumb,sub,actions=''):
    p.extend([rect(192,62,1408,102,C['white']),ln(192,163,1600,163,C['line']),txt(210,84,crumb,10,C['blue'],650),txt(210,116,title,24,C['ink'],760),txt(210,141,sub,10,C['muted'],450)])
    if actions:p.append(actions)
def out(name,p):
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">',app_defs(),*p,'</svg>']
    svg=OUT/(name+'.svg');svg.write_text('\n'.join(s),encoding='utf-8')
    png=OUT/(name+'.png');subprocess.run(['/usr/bin/inkscape',str(svg),'--export-filename='+str(png),'--export-width=1600'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)

def hierarchy():
    p=shell([],'Asset Management','Demo Plant · illustrative case')
    acts=btn(1059,87,134,'Add Asset',True,'','＋')+btn(1202,87,110,'Import',False,False,'⇩')+btn(1321,87,110,'Export',False,False,'⇧')+btn(1440,87,130,'More⌄')
    pagehead(p,'Physical Asset Hierarchy','Demo Plant   /   Physical Assets','Explore functional locations and review the selected asset.',acts)
    # tree panel
    p.extend([rect(202,174,414,701,C['white'],C['line'],9,1,'filter="url(#shadow)"'),rect(202,174,414,50,C['white'],'none',9),txt(218,204,'Hierarchy Explorer',13,C['ink'],740),pill(513,188,88,'DEMO CASE',C['pale'],C['blue'],7,21),ln(202,224,616,224,C['line2'])])
    p.extend([rect(214,236,266,34,C['white'],C['line'],5),txt(227,258,'⌕',17,C['muted'],500),txt(249,257,'Search assets in hierarchy...',9,'#77879B',450),btn(487,236,116,'Filter⌄')])
    # stem connectors + actual known path only
    p.extend([ln(234,307,234,480,'#C8D4E1',1,'3 3'),ln(258,351,258,480,'#C8D4E1',1,'3 3'),ln(282,395,282,480,'#C8D4E1',1,'3 3')])
    nodes=[(212,288,0,'▣','Demo Plant','SITE'),(236,332,1,'▱','Process Unit A','AREA'),(260,376,2,'◈','Cooling Water','FUNCTIONAL LOCATION'),(284,420,3,'▱','Pump Train P-101','LOCATION')]
    for x,y,_,ic,label,tag in nodes:
        p.extend([txt(x,y+15,'⌄',13,'#576B82',700),txt(x+18,y+15,ic,14,'#203D5D',650),txt(x+41,y+15,label,10,C['ink'],680),pill(487,y-1,111,tag,'#EAF5F2','#13765D',7,20)])
    p.extend([rect(299,464,303,41,'#EAF3FF','none',5),rect(299,464,3,41,C['blue'],'none',1),icon_asset(312,476),txt(337,487,'P-101',11,C['ink'],750),txt(337,499,'Centrifugal pump',8,C['muted'],500),pill(512,473,81,'CANDIDATE','#FFF2D4','#936000',7,20)])
    p.extend([ln(215,521,603,521,C['line2']),txt(218,545,'FIXTURE SCOPE',8,C['muted'],750,spacing=.7),txt(218,564,'One candidate asset record supplied',10,C['ink'],650),txt(218,582,'No sibling or parent-asset records included.',9,C['muted'],450),txt(218,620,'RELATED CASE MENTIONS',8,C['muted'],750,spacing=.65),txt(218,637,'References shown here are not asset links.',8,C['soft'],500),ln(218,647,602,647,C['line2']),txt(219,671,'P-102',9,C['ink'],700),txt(280,671,'Standby reference; no asset record',8,C['muted'],500),pill(509,657,87,'UNLINKED',C['paleamber'],C['amber'],6.5,19),ln(218,682,602,682,C['line2']),txt(219,706,'M-101',9,C['ink'],700),txt(280,706,'Motor within the analysis boundary',8,C['muted'],500),pill(509,692,87,'UNLINKED',C['paleamber'],C['amber'],6.5,19),ln(218,717,602,717,C['line2']),txt(219,741,'Coupling',9,C['ink'],700),txt(280,741,'Included in boundary; no asset record',8,C['muted'],500),pill(509,727,87,'UNLINKED',C['paleamber'],C['amber'],6.5,19),rect(214,815,390,44,'#F7F9FB',C['line2'],6),txt(227,833,'RELATIONSHIP STATUS',7,C['soft'],750,spacing=.5),txt(227,850,'Physical parent relationship not defined',9,C['amber'],650)])
    # selected asset card
    p.extend([rect(628,174,960,701,C['white'],C['line'],9,1,'filter="url(#shadow)"')])
    # hero image photo
    p.extend([f'<image x="645" y="178" width="280" height="190" preserveAspectRatio="xMidYMid slice" clip-path="url(#photo)" href="data:image/jpeg;base64,{PUMP}"/>',rect(654,336,149,23,'#10233BE8','none',4),txt(665,352,'ILLUSTRATIVE EQUIPMENT PHOTO',7,C['white'],700,spacing=.35)])
    p.extend([pill(944,182,112,'IN OPERATION*',C['palegreen'],'#16743A',8,22),ln(1068,183,1068,204,C['line'],1),txt(1082,198,'Asset ID: P-101',10,C['ink'],600),txt(945,229,'P-101 Centrifugal Pump',21,C['ink'],760),txt(945,251,'Cooling water centrifugal pump',10,C['muted'],500)])
    # four detail facts in two columns
    factrows=[(945,278,'▥','Criticality','Not assessed'),(945,309,'⌖','Location','Cooling Water'),(1158,278,'◈','Equipment type','Centrifugal horizontal'),(1158,309,'▣','Physical parent','Not defined')]
    for x,y,ic,k,v in factrows:p.extend([txt(x,y,ic,13,'#4A6079',650),txt(x+19,y,k,9,'#53657A',500),txt(x+111,y,v,9,C['ink'],650)])
    p.append(btn(1370,185,194,'Create Work Order',True,False,'⚒'))
    # tabs
    p.extend([ln(645,382,1570,382,C['line'],1)])
    tabs=[('Overview',0,108),('Technical Profile',108,148),('Functional Location',256,160),('Reliability Engineering',416,182),('Documents',598,112)]
    for label,xx,ww in tabs:
        x=645+xx;p.extend([txt(x+ww/2,375,label,10,C['teal'] if xx==0 else '#495B72',750 if xx==0 else 520,'middle')])
        if xx==0:p.append(rect(x+10,389,ww-20,3,C['teal'],'none',1))
    # 4 concise status cards
    cards=[('◉','Lifecycle','In operation*','green'),('⌖','Hierarchy path','4 levels',''),('▥','Criticality','Not assessed',''),('▤','Source data','Synthetic fixture','')]
    for i,(ic,label,value,kind) in enumerate(cards):
        x=645+i*231
        fill='#EFFAF2' if kind else C['white']; stroke='#D5EBDD' if kind else C['line']
        p.extend([rect(x,393,222,70,fill,stroke,7),txt(x+13,416,ic,15,'#16803E' if kind else C['blue'],650),txt(x+37,410,label,8,C['muted'],600),txt(x+37,441,value,12,'#16803E' if kind else C['ink'],750)])
    # lower content modules
    # left asset details + location
    p.extend([rect(645,475,444,178,C['white'],C['line'],7),txt(660,497,'Asset Details',11,C['ink'],750),ln(645,507,1089,507,C['line2'])])
    rows=[('Asset tag','P-101'),('Asset type','Centrifugal pump'),('Lifecycle','In operation  · candidate'),('Manufacturer / model','Not supplied in fixture'),('Parent asset','Not defined in fixture')]
    y=528
    for k,v in rows:p.extend([txt(660,y,k,9,'#4B6078',600),txt(815,y,v,9,C['ink'],650),ln(660,y+10,1073,y+10,C['line2'])]);y+=27
    p.extend([rect(645,663,444,153,C['white'],C['line'],7),txt(660,685,'Functional Location Path',11,C['ink'],750),ln(645,695,1089,695,C['line2'])])
    path=['Demo Plant','Process Unit A','Cooling Water','Pump Train P-101']
    x=660
    for idx,lab in enumerate(path):
        w=[72,97,77,115][idx]
        p.extend([pill(x,710,w,lab,'#EDF5FF',C['blue'],7,21)])
        x+=w+9
        if idx<3:p.append(txt(x-8,725,'›',12,'#90A1B5',600))
    p.extend([txt(660,762,'Level',8,C['muted'],600),txt(815,762,'Equipment context not ratified',8,C['amber'],650),txt(660,789,'Physical hierarchy link',8,C['muted'],600),txt(815,789,'Pending source record',8,C['amber'],650)])
    # right tech specs and ops context
    p.extend([rect(1100,475,470,180,C['white'],C['line'],7),txt(1115,497,'Technical Duty',11,C['ink'],750),pill(1373,482,181,'CANDIDATE · NOT RATIFIED',C['paleamber'],C['amber'],7,20),ln(1100,507,1570,507,C['line2'])])
    rows=[('Duty flow','120 m³/h'),('Duty pressure','6 bar'),('Manufacturer','Unavailable'),('Model','Unavailable')]
    y=528
    for k,v in rows:
        p.extend([txt(1115,y,k,9,'#4B6078',600),txt(1293,y,v,10,C['ink'],700),ln(1115,y+10,1555,y+10,C['line2'])]);y+=31
    p.extend([rect(1100,665,470,151,C['white'],C['line'],7),txt(1115,687,'Operational Context',11,C['ink'],750),ln(1100,697,1570,697,C['line2'])])
    ctx=[('Service','Cooling water to exchanger E-201 · candidate'),('Redundancy','P-102 standby · no asset record · candidate'),('Analysis boundary','Pump flanges + motor, coupling, guards')]
    y=719
    for k,v in ctx:
        p.extend([txt(1115,y,k,8,'#4B6078',650),txt(1215,y,v,8,C['ink'],600),ln(1115,y+8,1555,y+8,C['line2'])]);y+=29
    # screen footer within card
    p.extend([rect(645,826,925,33,'#F7F9FB','none',5),txt(657,847,'ILLUSTRATIVE DATA · VALUES SHOWN AS CANDIDATE OR PENDING ARE NOT APPROVED BASELINE.',7,C['muted'],700,spacing=.15),txt(1556,847,'DESIGN PROPOSAL',7,C['blue'],750,'end',.4)])
    # source labels overlay at bottom viewport
    p.append(txt(210,891,'DESIGN PROPOSAL  ·  1600 × 900 DESKTOP  ·  SYNTHETIC P-101 FIXTURE  ·  NOT A PRODUCT CAPTURE',7,'#73849A',700,spacing=.4))
    out('AS-02_Asset_Hierarchy_P101_premium_v0.2',p)

def ops():
    p=shell([],'Overview','No project selected')
    pagehead(p,'Operations Overview','Workspace   /   Overview','Select a project scope to open its operational workspaces.',btn(1420,87,150,'Select Project',True,False,'▣'))
    # scope selector / status
    p.extend([rect(208,180,867,219,C['white'],C['line'],8,1,'filter="url(#shadow)"'),rect(230,202,58,58,C['pale'],'none',13),txt(259,240,'▣',27,C['blue'],650,'middle'),txt(309,218,'PROJECT SCOPE',8,C['blue'],750,spacing=.7),txt(309,250,'Choose a project to begin',18,C['ink'],760),txt(309,276,'Operational records are only requested after you select a valid project.',10,C['muted'],450),txt(309,297,'No workload, alert, risk or maintenance KPI is available in this scope.',9,C['muted'],450),btn(309,333,151,'Select Project',True,False,'▣')])
    p.extend([rect(1090,180,480,219,C['white'],C['line'],8,1,'filter="url(#shadow)"'),txt(1115,211,'CURRENT CONTEXT',8,C['muted'],750,spacing=.7),txt(1115,248,'Not selected',22,C['ink'],760),ln(1115,267,1545,267,C['line2']),txt(1115,292,'Project context is required before the application',9,C['muted'],500),txt(1115,308,'can load scoped records.',9,C['muted'],500),pill(1115,334,132,'NO DATA LOADED',C['paleamber'],C['amber'],7,22)])
    p.extend([txt(208,441,'Workspaces',14,C['ink'],760),txt(208,462,'Open an area after selecting the project context.',9,C['muted'],450)])
    cards=[('▧','Asset Management','Browse the project asset register and hierarchy.'),('▥','Reliability Engineering','Review functions, failure modes and decisions.'),('⚒','Work Orders','Create and follow maintenance work.')]
    for i,(ic,title,desc) in enumerate(cards):
        x=208+i*459
        p.extend([rect(x,481,441,165,C['white'],C['line'],8,1,'filter="url(#shadow)"'),rect(x+17,498,40,40,C['pale'],'none',9),txt(x+37,525,ic,18,C['blue'],700,'middle'),txt(x+71,516,title,12,C['ink'],750),txt(x+71,538,desc,9,C['muted'],450),txt(x+414,523,'→',16,C['blue'],700,'middle'),ln(x+17,562,x+424,562,C['line2']),txt(x+17,587,'SELECT A PROJECT TO CONTINUE',7,C['soft'],750,spacing=.45),txt(x+17,613,'Scoped data has not been loaded.',8,C['muted'],450)])
    p.extend([rect(208,672,1350,106,'#EDF2F7','none',7),txt(230,700,'DATA AVAILABILITY',8,C['muted'],750,spacing=.65),txt(230,727,'Operational summaries are withheld until scope, source and freshness are established.',10,'#40556E',650),txt(1535,727,'NO FIGURES FABRICATED',8,C['blue'],750,'end'),ln(230,744,1537,744,'#D6DEE8'),txt(230,765,'Project selection changes the data boundary used by the workspaces.',8,C['muted'],500)])
    p.append(txt(210,891,'DESIGN PROPOSAL  ·  1600 × 900 DESKTOP  ·  PROJECT SCOPE REQUIRED  ·  NOT A PRODUCT CAPTURE',7,'#73849A',700,spacing=.4))
    out('OPS-01_Operations_Overview_premium_v0.2',p)

def assets_empty():
    p=shell([],'Asset Management','No project selected')
    acts=btn(1226,87,108,'Add Asset',True,False,'＋')+btn(1340,87,104,'Import',False,True,'⇩')+btn(1450,87,120,'Export',False,True,'⇧')
    pagehead(p,'Physical Assets','Asset Management   /   Asset Register','Search and review assets in the selected project.',acts)
    p.extend([rect(207,178,1362,54,C['white'],C['line'],7),rect(222,188,355,33,C['white'],C['line'],5),txt(236,210,'⌕',17,C['muted'],500),txt(260,209,'Search asset tag or description',9,'#7A8A9D',450)])
    filters=[('Equipment type⌄',130),('Location⌄',101),('Lifecycle⌄',105),('Criticality⌄',111),('Clear filters',112)]
    x=589
    for lab,w in filters:
        p.append(btn(x,188,w,lab,False,True));x+=w+7
    p.extend([pill(1438,192,111,'SCOPE REQUIRED',C['paleamber'],C['amber'],7,22),rect(207,246,1362,582,C['white'],C['line'],8,1,'filter="url(#shadow)"'),txt(227,274,'Asset Register',12,C['ink'],750),txt(227,293,'Asset records are queried within a selected project only.',8,C['muted'],450),pill(1425,260,122,'0 RECORDS LOADED','#F2F5F8',C['muted'],7,21),rect(208,307,1360,42,'#F7F9FB','none',0),txt(229,334,'ASSET TAG',8,C['muted'],750,spacing=.4),txt(389,334,'DESCRIPTION',8,C['muted'],750,spacing=.4),txt(683,334,'EQUIPMENT TYPE',8,C['muted'],750,spacing=.4),txt(946,334,'FUNCTIONAL LOCATION',8,C['muted'],750,spacing=.4),txt(1201,334,'CRITICALITY',8,C['muted'],750,spacing=.4),txt(1370,334,'LIFECYCLE',8,C['muted'],750,spacing=.4),ln(208,350,1568,350,C['line'])])
    # coherent empty state
    p.extend([rect(766,402,242,119,'#EFF5FD','none',15),rect(814,429,47,37,C['white'],'#C7D8EC',5,1.3),rect(874,429,47,37,C['white'],'#C7D8EC',5,1.3),rect(844,476,47,37,C['white'],'#C7D8EC',5,1.3),ln(838,448,838,479,'#8DB1DE',3),ln(899,448,899,479,'#8DB1DE',3),ln(838,479,867,479,'#8DB1DE',3),txt(887,566,'Select a project to view assets',16,C['ink'],750,'middle'),txt(887,588,'The asset register and filters load only within a valid project scope.',9,C['muted'],450,'middle'),txt(887,607,'No query has been sent yet.',8,C['soft'],500,'middle'),btn(818,627,138,'Select Project',True,False,'▣')])
    p.extend([rect(208,781,1360,32,'#F7F9FB','none',0),txt(224,801,'Asset register and filters are inactive until project scope is selected.',8,C['muted'],500),txt(1551,801,'SCOPE REQUIRED',7,C['amber'],750,'end',.4),txt(210,891,'DESIGN PROPOSAL  ·  1600 × 900 DESKTOP  ·  EMPTY STATE  ·  NOT A PRODUCT CAPTURE',7,'#73849A',700,spacing=.4)])
    out('AS-01_Assets_List_Empty_Project_premium_v0.2',p)

def assets_selected():
    p=shell([],'Asset Management','Demo Plant · illustrative case')
    acts=btn(1226,87,108,'Add Asset',True,False,'＋')+btn(1340,87,104,'Import')+btn(1450,87,120,'Export')
    pagehead(p,'Physical Assets','Asset Management   /   Asset Register','One candidate result from the synthetic P-101 fixture.',acts)
    p.extend([pill(208,178,177,'ILLUSTRATIVE DATA',C['paleamber'],C['amber'],7,22),txt(398,194,'NAPP-P101-SYN-001  ·  not connected to a productive master',8,C['muted'],600)])
    p.extend([rect(207,210,1362,49,C['white'],C['line'],7),rect(220,218,285,32,C['white'],C['line'],5),txt(234,240,'⌕',16,C['muted'],500),txt(257,239,'P-101',9,C['ink'],650)])
    filters=[('Equipment type⌄',135),('Location⌄',103),('Lifecycle⌄',104),('Criticality⌄',112),('Clear filters',110)]
    x=515
    for lab,w in filters:p.append(btn(x,218,w,lab));x+=w+7
    p.extend([rect(207,270,1362,357,C['white'],C['line'],8,1,'filter="url(#shadow)"'),txt(226,296,'Asset Register',12,C['ink'],750),txt(226,314,'Search result · candidate case fixture',8,C['muted'],450),pill(1418,281,130,'1 CANDIDATE RESULT',C['pale'],C['blue'],7,21),rect(208,328,1360,43,'#F7F9FB','none',0)])
    headers=[('ASSET TAG',229),('DESCRIPTION',384),('EQUIPMENT TYPE',692),('FUNCTIONAL LOCATION',940),('CRITICALITY',1198),('LIFECYCLE',1374)]
    for label,x in headers:p.append(txt(x,355,label,7,C['muted'],750,spacing=.4))
    p.extend([ln(208,371,1568,371,C['line']),rect(208,372,1360,77,'#EAF3FF','none',0),rect(208,372,3,77,C['blue'],'none',1),txt(229,405,'P-101',10,C['blue'],750),txt(384,397,'Cooling water centrifugal pump',9,C['ink'],650),txt(384,416,'Synthetic fixture · not productive',7,C['muted'],500),txt(692,405,'Centrifugal horizontal pump',8,C['ink'],550),txt(940,405,'Demo Plant › Unit A › Cooling Water',8,C['ink'],550),pill(1198,387,81,'NOT RATED',C['paleamber'],C['amber'],7,20),pill(1374,387,106,'IN OPERATION*',C['palegreen'],'#16743A',7,20),ln(208,449,1568,449,C['line2'])])
    # below results, a real summary instead of white space
    p.extend([rect(208,466,658,144,'#FAFCFE',C['line2'],6),txt(225,490,'Selected record',10,C['ink'],750),txt(225,515,'P-101 · Cooling water centrifugal pump',12,C['ink'],700),txt(225,538,'Functional location',8,C['muted'],550),txt(225,557,'Demo Plant  ›  Process Unit A  ›  Cooling Water',9,C['blue'],650),txt(225,585,'Technical duty values are candidate synthetic values.',8,C['amber'],600),rect(880,466,670,144,'#FAFCFE',C['line2'],6),txt(898,490,'Record availability',10,C['ink'],750),txt(898,516,'1',22,C['blue'],760),txt(926,515,'candidate asset record',9,C['muted'],550),ln(898,530,1532,530,C['line2']),txt(898,551,'Criticality',8,C['muted'],550),txt(1015,551,'Not assessed',8,C['amber'],650),txt(898,575,'Physical parent',8,C['muted'],550),txt(1015,575,'Not defined in fixture',8,C['amber'],650),btn(1403,645,147,'Open Asset Details',True,False,'↗')])
    p.extend([rect(208,692,1360,113,'#F7F9FB','none',6),txt(226,718,'SOURCE & EVIDENCE',8,C['muted'],750,spacing=.6),txt(226,742,'This row is drawn from synthetic fixture NAPP-P101-SYN-001.',9,C['ink'],650),txt(226,763,'Lifecycle is a candidate status; criticality has no assessment; no productive data source is represented.',8,C['muted'],500),txt(226,786,'Open the asset detail to inspect values and source limitations.',8,C['blue'],600),txt(210,891,'DESIGN PROPOSAL  ·  1600 × 900 DESKTOP  ·  SYNTHETIC LIST RESULT  ·  NOT A PRODUCT CAPTURE',7,'#73849A',700,spacing=.4)])
    out('AS-01_Assets_List_P101_Selected_premium_v0.2',p)

hierarchy();ops();assets_empty();assets_selected()
print('\n'.join(str(p) for p in sorted(OUT.glob('*.png'))))

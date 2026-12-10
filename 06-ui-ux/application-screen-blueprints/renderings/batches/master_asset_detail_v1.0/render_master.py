from pathlib import Path
import subprocess
ROOT=Path(__file__).parent
OUT=ROOT
W,H=1600,900
N='#0D213A'; N2='#102845'; B='#1B3555'; BLUE='#1677D2'; TEAL='#0AAE83'; TEAL_D='#00795E'; BG='#F4F7FB'; WHITE='#FFFFFF'; LINE='#D9E1E9'; TXT='#14243A'; MUT='#627389'; SUB='#8090A3'; PALE='#EDF4FA'; GREEN='#118347'; GREEN_BG='#E5F5EC'; AMBER='#A86500'; AMBER_BG='#FFF3D8'; RED='#B33D42'; LIGHT='#F9FBFD'
svg=[f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><filter id="shadow" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#1a3555" flood-opacity=".08"/></filter><clipPath id="photo"><rect x="598" y="179" width="272" height="185" rx="8"/></clipPath></defs>''']
def rect(x,y,w,h,fill=WHITE,stroke='none',sw=1,rx=0,extra=''):
 svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
def line(x1,y1,x2,y2,c=LINE,sw=1): svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}"/>')
def circ(x,y,r,fill='none',stroke='none',sw=1): svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def txt(x,y,s,size=14,color=TXT,bold=400,anchor='start',family='Inter, Segoe UI, Arial, sans-serif',letter=0):
 import html
 svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}" font-size="{size}" font-weight="{bold}" text-anchor="{anchor}" letter-spacing="{letter}">{html.escape(str(s))}</text>')
def pill(x,y,w,label,fill=PALE,color=BLUE,h=24,size=10):
 rect(x,y,w,h,fill,'none',1,h/2);txt(x+w/2,y+h/2+size*.35,label,size,color,700,'middle',letter=.4)
def btn(x,y,w,label,primary=False,icon=None):
 fill=TEAL_D if primary else WHITE; stroke=TEAL_D if primary else '#BAC7D4'; color=WHITE if primary else TXT
 rect(x,y,w,40,fill,stroke,1,7); start=x+15
 if icon: txt(start,y+26,icon,16,color,600); start+=22
 txt(start,y+26,label,13,color,650)
def icon_home(x,y,c='#CFD9E5'): # simple square line glyph
 rect(x-7,y-6,14,12,'none',c,1.4,2);line(x-9,y-4,x,y-12,c,1.4);line(x,y-12,x+9,y-4,c,1.4)
def nav_item(y, label, active=False, icon='▦'):
 if active: rect(8,y-22,174,48,'#173E66','none',1,7);rect(8,y-22,3,48,TEAL,'none',1,1)
 col='#F5F8FC' if active else '#CBD5E1'; txt(28,y+4,icon,17,col,500)
 if label=='Reliability Engineering':
  txt(58,y-2,'Reliability',12,col,450);txt(58,y+14,'Engineering',12,col,450)
 else: txt(58,y+4,label,14,col,650 if active else 450)
# background + shell
rect(0,0,W,H,BG);rect(0,0,W,62,N);rect(0,62,190,H-62,N)
# Logo gear-like mark
circ(39,31,15,TEAL);circ(39,31,9,N);circ(39,31,4,TEAL)
for a,b in [(39,10),(39,52),(18,31),(60,31),(24,16),(54,46),(54,16),(24,46)]: circ(a,b,2.1,TEAL)
txt(65,38,'PlantWise',22,'#F7FAFF',700);txt(178,38,'CMMS',19,'#D7E0EA',450);txt(231,28,'®',8,'#D7E0EA',500)
# global search
rect(320,9,641,44,'#1B304B','#52657D',1.2,8);txt(342,37,'⌕',22,'#E7EEF5',500);txt(375,36,'Search PlantWise (assets, work orders, parts, documents...)',14,'#D7E0EA',450);pill(910,18,38,'⌘K','#30445E','#E5EDF6',25,10)
# scope selector
rect(984,9,245,44,'#1B304B','#52657D',1.2,8);txt(1001,36,'▣',15,'#E6EDF5',500);txt(1027,36,'North Utility Plant',14,'#F5F8FC',650);txt(1205,36,'⌄',16,'#D9E2EC',500)
# notify / profile
line(1252,10,1252,52,'#415570',1);txt(1280,37,'♧',20,'#E6EDF5',500);circ(1295,15,8,RED);txt(1295,18,'3',10,WHITE,700,'middle');line(1321,10,1321,52,'#415570',1);circ(1360,31,20,'#E8F0FA');txt(1360,36,'JD',12,N,700,'middle');txt(1391,27,'John Davis',14,WHITE,650);txt(1391,44,'Maintenance Manager',11,'#C6D2E0',400);txt(1568,37,'⌄',17,'#D9E2EC',500,'middle')
# sidebar
rect(0,62,190,838,N)
txt(22,97,'WORKSPACE',9,'#8FA2B8',700,letter=1.2)
nav_item(138,'Overview',False,'⌂');nav_item(186,'Asset Management',True,'▧');nav_item(234,'Work Orders',False,'⚒');nav_item(282,'Reliability Engineering',False,'▥');nav_item(330,'Inventory',False,'⬡');nav_item(378,'Reports',False,'▤');nav_item(426,'Administration',False,'⚙')
# left footer profile
line(18,824,172,824,'#30445F',1);circ(38,860,15,'#E8F0FA');txt(38,864,'JD',10,N,700,'middle');txt(61,856,'John Davis',11,WHITE,600);txt(61,873,'Maintenance Manager',9,'#AFC0D1',400)
# page identity and actions
rect(190,62,1410,94,WHITE);txt(211,88,'North Utility Plant',12,BLUE,550);txt(345,88,'/',12,SUB,400);txt(360,88,'Assets',12,BLUE,550);txt(402,88,'/',12,SUB,400);txt(418,88,'P-101',12,BLUE,550)
txt(210,123,'Asset Detail',29,TXT,700);txt(210,146,'Technical and maintenance profile',13,MUT,450)
btn(1182,83,194,'Create Work Order',True,'⚒');btn(1388,83,145,'Edit Asset',False,'✎')
# main work areas
# left hierarchy panel
rect(202,164,368,720,WHITE,LINE,1.2,9,'filter="url(#shadow)"')
txt(222,194,'LOCATION HIERARCHY',11,TXT,700,letter=.5);pill(452,177,96,'FUNCTIONAL','#EAF3FF',BLUE,22,9)
rect(218,210,264,38,WHITE,'#CDD7E2',1,6);txt(234,235,'⌕',18,MUT,500);txt(258,234,'Search locations...',12,SUB,400);rect(490,210,62,38,WHITE,'#CDD7E2',1,6);txt(505,234,'⚲ Filter',11,TXT,600)
# tree guide lines
line(242,283,242,421,'#CFD9E3',1.4);line(264,327,264,421,'#CFD9E3',1.4);line(286,371,286,421,'#CFD9E3',1.4)
# tree rows
txt(222,280,'⌄',16,N,600);txt(246,280,'▣',17,N,500);txt(270,280,'Demo Plant',14,TXT,650);pill(462,263,68,'SITE','#E3F4EF','#156A57',21,9)
txt(244,324,'⌄',16,N,600);txt(268,324,'▱',18,N,500);txt(292,324,'Process Unit A',13,TXT,600);pill(466,307,64,'AREA','#E3F4EF','#156A57',21,9)
txt(266,368,'⌄',16,N,600);txt(290,368,'▱',18,N,500);txt(314,368,'Cooling Water',13,TXT,600);pill(466,351,64,'SYSTEM','#E3F4EF','#156A57',21,9)
rect(286,382,267,43,'#EAF3FF','none',1,6);rect(286,382,3,43,BLUE,'none',1,1);txt(300,408,'⌖',16,BLUE,600);txt(324,408,'Pump Train P-101',12,TXT,650);pill(471,392,67,'FLH','#DDEBFA',BLUE,22,9)
line(218,442,553,442,LINE,1);txt(222,470,'ASSETS AT THIS LOCATION',10,MUT,700,letter=.8);txt(530,470,'1',11,SUB,600,'end')
rect(217,485,337,62,'#F7FAFD',LINE,1,6);circ(242,516,14,'#E4EDF6');txt(242,521,'⚙',14,N,550,'middle');txt(267,509,'P-101',13,TXT,700);txt(267,529,'Centrifugal pump',11,MUT,450);circ(470,509,4,GREEN);txt(483,513,'In operation',9,GREEN,650)
# selected asset row outline? 
line(218,565,553,565,LINE,1);txt(222,593,'HIERARCHY CONTEXT',10,MUT,700,letter=.8)
# mini path cards
rect(218,608,336,83,'#FBFCFE',LINE,1,6);txt(234,630,'Functional location (FLH)',11,MUT,550);txt(234,653,'Demo Plant  ›  Process Unit A',12,TXT,600);txt(234,675,'Cooling Water  ›  Pump Train P-101',12,TXT,600)
rect(218,705,336,75,'#FFF9EE','#EAD8B5',1,6);txt(234,730,'Physical parent (ADR)',11,AMBER,600);txt(234,753,'No parent asset recorded',12,TXT,600);txt(234,770,'Separate from functional location',10,MUT,450)
# helper bottom
circ(231,814,9,'#EDF4FA');txt(231,818,'i',11,BLUE,700,'middle');txt(248,813,'The location tree shows where the asset is installed.',10,MUT,450);txt(248,831,'Physical composition is shown separately.',10,MUT,450)
# right panel
rect(582,164,1008,720,WHITE,LINE,1.2,9,'filter="url(#shadow)"')
# photo and hero card
rect(598,179,272,185,'#E8EDF2','none',1,8);svg.append('<image x="598" y="179" width="272" height="185" preserveAspectRatio="xMidYMid slice" clip-path="url(#photo)" xlink:href="assets/p101_pump_photo.jpg"/>');rect(608,333,142,23,'#0D213A','none',1,4,extra='opacity=".90"');txt(620,349,'TYPE ILLUSTRATION',9,WHITE,700,letter=.6)
pill(890,181,114,'IN OPERATION',GREEN_BG,GREEN,23,9);txt(1018,198,'Asset Code  P-101',12,TXT,500)
txt(889,232,'P-101 Centrifugal Pump',26,TXT,700);txt(890,253,'Cooling water service',13,MUT,450)
# hero attribute grid
line(890,266,1558,266,LINE,1)
# 2x2 attrs
for x,y,ico,lab,val in [(892,292,'▥','Equipment type','Pump — Centrifugal Horizontal'),(1231,292,'⌖','Location','Cooling Water'),(892,337,'◈','Criticality','A'),(1231,337,'◎','Physical parent','Not recorded')]:
 txt(x,y,ico,15,MUT,500);txt(x+24,y-1,lab,10,MUT,500);txt(x+24,y+17,val,12,TXT,600)
# tabs
line(598,382,1574,382,LINE,1);tabs=[('Overview',0),('Technical Profile',1),('Engineering',2),('Visuals',3),('Maintenance',4)]
x=610
for t,i in tabs:
 width=[92,142,108,76,108][i]; col=BLUE if i==0 else MUT;txt(x,412,t,13,col,650 if i==0 else 500); 
 if i==0: rect(x-2,423,width-4,3,TEAL,'none',0,1)
 x+=width+25
# top cards lower row
# Details card
rect(598,440,465,194,WHITE,LINE,1,7);txt(616,465,'Asset details',15,TXT,700);txt(1045,465,'MASTER DATA',9,MUT,650,'end',letter=.8);line(599,478,1062,478,LINE,1)
rows=[('Asset Code','P-101'),('Lifecycle status','In operation'),('Manufacturer','Unavailable'),('Model / serial','Unavailable')]
y=503
for i,(k,v) in enumerate(rows):
 txt(616,y,k,11,MUT,450);txt(803,y,v,12,TXT,600);line(614,y+12,1047,y+12,LINE,0.8);y+=36
# tech profile card
rect(1080,440,490,194,WHITE,LINE,1,7);txt(1098,465,'Technical profile',15,TXT,700);pill(1444,449,107,'3 VALUES',PALE,BLUE,21,9);line(1081,478,1569,478,LINE,1)
for y,k,v in [(503,'Duty flow','120 m³/h'),(539,'Duty pressure','6 bar'),(575,'Redundancy','P-102 in automatic standby')]:
 txt(1098,y,k,11,MUT,450);txt(1263,y,v,12,TXT,600);line(1096,y+12,1554,y+12,LINE,0.8)
txt(1098,620,'Source: P-101 engineering context',9,SUB,450)
# Hierarchy relation card
rect(598,649,465,216,WHITE,LINE,1,7);txt(616,674,'Location and relationships',15,TXT,700);line(599,688,1062,688,LINE,1)
txt(616,713,'FUNCTIONAL LOCATION (FLH)',9,BLUE,700,letter=.6);txt(616,739,'Demo Plant  ›  Process Unit A',12,TXT,600);txt(616,760,'Cooling Water  ›  Pump Train P-101',12,TXT,600)
rect(614,777,431,67,'#FFF9EE','#EAD8B5',1,5);txt(628,800,'ADR physical parent',10,AMBER,650);txt(628,824,'No parent asset recorded',12,TXT,550)
# Engineering references
rect(1080,649,490,216,WHITE,LINE,1,7);txt(1098,674,'Engineering references',15,TXT,700);txt(1552,674,'3 REFERENCES',9,MUT,600,'end',letter=.5);line(1081,688,1569,688,LINE,1)
for i,(name,typ) in enumerate([('Equipment datasheet','DATASHEET'),('P&ID','P&ID'),('Operations & maintenance manual','O&M MANUAL')]):
 y=716+i*43;circ(1110,y-4,13,'#EFF4F8');txt(1110,y,'▤',12,MUT,500,'middle');txt(1133,y-1,name,11,TXT,550);txt(1133,y+15,typ,8,SUB,650,letter=.5);pill(1450,y-16,100,'REFERENCE ONLY','#F0F3F6',MUT,21,8)
 if i<2: line(1098,y+25,1552,y+25,LINE,0.8)
svg.append('</svg>')
path=OUT/'Asset_Detail_Master_v1.0.svg';path.write_text('\n'.join(svg),encoding='utf-8')
subprocess.run(['/usr/bin/inkscape',str(path),'--export-filename='+str(OUT/'Asset_Detail_Master_v1.0.png')],check=True,stdout=subprocess.DEVNULL)
print(path)

from pathlib import Path
from weasyprint import HTML
import subprocess
from PIL import Image, ImageDraw

root = Path(__file__).resolve().parents[1]
static = root / 'static'
out = root / 'screens'
out.mkdir(exist_ok=True)
for i in range(1, 32):
    name = f'APP-{i:02d}'
    pdf = root / f'{name}.pdf'
    HTML(filename=str(static / f'{name}.html')).write_pdf(str(pdf))
    subprocess.run(['pdftoppm','-png','-singlefile','-scale-to-x','1600','-scale-to-y','900',str(pdf),str(out/name)],check=True)
    pdf.unlink()
thumbs=[]
for f in sorted(out.glob('APP-*.png')):
    im=Image.open(f).convert('RGB'); im.thumbnail((400,225))
    card=Image.new('RGB',(410,250),'white'); card.paste(im,((410-im.width)//2,4))
    ImageDraw.Draw(card).text((12,231),f.stem,fill='#183346'); thumbs.append(card)
sheet=Image.new('RGB',(1640,2000),'#e8edf0')
for idx,im in enumerate(thumbs): sheet.paste(im,((idx%4)*410,(idx//4)*250))
sheet.save(root/'CONTACT-SHEET.jpg',quality=88)
print(f'Rendered {len(thumbs)} PNG screens at 1600x900')

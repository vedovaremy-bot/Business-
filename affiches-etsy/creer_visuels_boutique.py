"""Crée la bannière Etsy (3360x840) et le logo (500x500).
Usage : python3 creer_visuels_boutique.py 01-gorges-du-verdon.png boutique"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, out = sys.argv[1], sys.argv[2]
SERIF_B="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"; SERIF="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"; SANS="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CREAM=(250,240,220); NAVY=(22,42,72)
im=Image.open(src).convert("RGB")
# Bannière 3360x840 : paysage du Verdon (bas de l'affiche) + titre
W,H=3360,840
crop=im.crop((40,700,984,700+236)).resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(2))
ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
for x in range(W):
    a=int(200*max(0,1-abs(x-W/2)/(W*0.42))); d.line([(x,0),(x,H)],fill=(15,30,55,a))
ban=Image.alpha_composite(crop.convert("RGBA"),ov).convert("RGB"); d=ImageDraw.Draw(ban)
d.text((W/2,330),"VINTAGE VOYAGE",font=ImageFont.truetype(SERIF_B,190),fill=CREAM,anchor="mm")
d.line([(W/2-520,470),(W/2-120,470)],fill=CREAM,width=4); d.line([(W/2+120,470),(W/2+520,470)],fill=CREAM,width=4)
d.polygon([(W/2,445),(W/2+25,470),(W/2,495),(W/2-25,470)],fill=CREAM)
d.text((W/2,580),"Affiches de voyage rétro · France · Italie · Angleterre",font=ImageFont.truetype(SERIF,72),fill=CREAM,anchor="mm")
ban.save(f"{out}/banniere-etsy-3360x840.jpg",quality=92)
# Logo 500x500
L=Image.new("RGB",(1000,1000),CREAM); d=ImageDraw.Draw(L)
d.ellipse([60,60,940,940],outline=NAVY,width=18); d.ellipse([100,100,900,900],outline=NAVY,width=5)
d.text((500,430),"VV",font=ImageFont.truetype(SERIF_B,330),fill=NAVY,anchor="mm")
d.text((500,690),"VINTAGE VOYAGE",font=ImageFont.truetype(SANS,68),fill=NAVY,anchor="mm")
L.resize((500,500),Image.LANCZOS).save(f"{out}/logo-etsy-500x500.jpg",quality=95)

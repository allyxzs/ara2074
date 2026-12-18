
"""Generate assets/print.png and assets/demo.gif (PIL, deterministic)."""
from PIL import Image, ImageDraw, ImageFont
import os
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
ACC="#f59e0b"; KIND="dots"; N="2074"; NAME="Ambient Computing Planner"
def rgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
A=rgb(ACC)
def font(s):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p): return ImageFont.truetype(p,s)
    return ImageFont.load_default()
def frame(phase=0):
    im=Image.new("RGB",(960,600),(10,14,22)); d=ImageDraw.Draw(im,"RGBA")
    for y in range(600): d.line([(0,y),(960,y)],fill=(10+y//28,14+y//34,22+y//22))
    d.rounded_rectangle([28,24,932,92],18,fill=(255,255,255,14),outline=A+(160,),width=2)
    d.text((52,40),f"ARA {N}",font=font(30),fill=A)
    d.text((190,46),NAME,font=font(24),fill=(240,244,250))
    for i,l in enumerate(("EN","PT","ES")):
        x=790+i*46; d.rounded_rectangle([x,40,x+40,72],14,fill=A+(255,) if i==0 else (255,255,255,22))
        d.text((x+8,47),l,font=font(15),fill=(8,10,14) if i==0 else (220,228,240))
    if KIND=="dots":
        rooms=[(52,130,430,360),(452,130,908,300),(452,322,908,520),(52,382,430,520)]
        labels=["Living","Kitchen","Bedroom","Hall"]
        for ri,(x0,y0,x1,y1) in enumerate(rooms):
            d.rounded_rectangle([x0,y0,x1,y1],16,fill=(255,255,255,10),outline=(255,255,255,60),width=2)
            d.text((x0+16,y0+12),labels[ri],font=font(18),fill=(200,210,225))
            for k in range(6):
                cx=x0+50+((k*67+ri*31)%max(60,x1-x0-90)); cy=y0+60+((k*43+ri*17)%max(50,y1-y0-100))
                r=9+((k+phase)%3)*4
                d.ellipse([cx-r*2,cy-r*2,cx+r*2,cy+r*2],fill=A+(45,))
                d.ellipse([cx-r//2,cy-r//2,cx+r//2,cy+r//2],fill=A+(255,))
    elif KIND=="street":
        d.polygon([(0,600),(380,300),(580,300),(960,600)],fill=(24,32,46))
        for i in range(6):
            x=40+i*150; h=150+((i*53)%120)
            d.rectangle([x,300-h,x+105,300],fill=(18,26,40),outline=(120,200,230,90))
            for wy in range(300-h+16,286,30):
                for wx in range(x+12,x+92,26): d.rectangle([wx,wy,wx+13,wy+16],fill=(255,214,120,150))
        tags=[(150,180,"anchor: plane"),(430,120,"layer: transit"),(680,210,"anchor: geo"),(320,300,"occlusion on")]
        for i,(x,y,t) in enumerate(tags):
            yy=y+((phase+i)%3-1)*8
            d.line([(x+60,yy+34),(x+60,yy+74)],fill=A+(200,),width=2); d.ellipse([x+54,yy+70,x+66,yy+82],fill=A+(255,))
            d.rounded_rectangle([x,yy,x+150,yy+34],12,fill=(6,20,28,225),outline=A+(220,),width=2)
            d.text((x+12,yy+8),t,font=font(15),fill=(225,250,255))
        d.rectangle([0,470,960,600],fill=(14,20,30))
        for i in range(8): d.rectangle([30+i*120,528,90+i*120,536],fill=(240,240,220,170))
    else:
        for i in range(4):
            x=52+i*222; lift=((phase+i)%3)*5
            for s in range(6):
                d.polygon([(x+s*32,150-lift),(x+s*32+32,150-lift),(x+s*32+24,196-lift),(x+s*32+8,196-lift)],fill=A+(235,) if s%2==0 else (245,245,240,235))
            d.rectangle([x+8,196-lift,x+16,470],fill=(150,120,90)); d.rectangle([x+176,196-lift,x+184,470],fill=(150,120,90))
            d.rounded_rectangle([x,360,x+192,470],10,fill=(30,38,30),outline=A+(150,),width=2)
            for k in range(5):
                cx=x+30+k*34; cy=322-((k*19+i*7)%36)
                d.ellipse([cx-13,cy-13,cx+13,cy+13],fill=A+(200,),outline=(255,255,255,120))
            d.text((x+14,392),["skins","worlds","work","governance"][i],font=font(18),fill=(235,245,220))
            d.text((x+14,424),["120","340","85","vote"][i],font=font(22),fill=A)
        d.rectangle([0,500,960,600],fill=(16,22,16))
    d.rounded_rectangle([52,536,908,578],14,fill=(255,255,255,12),outline=(255,255,255,50))
    d.text((72,547),"127.0.0.1 · local-first · EN / PT / ES · zero dependencies",font=font(17),fill=(205,215,230))
    return im
def main():
    os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
    frame(0).save(os.path.join(ROOT,"assets","print.png"))
    frames=[frame(i) for i in range(12)]
    frames[0].save(os.path.join(ROOT,"assets","demo.gif"),save_all=True,append_images=frames[1:],duration=140,loop=0)
    print("assets ok")
if __name__=="__main__": main()

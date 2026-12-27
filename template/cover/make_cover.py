# Reel to Hire cover generator (1080x1920, all text + Ping inside the 3:4 grid crop y 240..1680)
#   python3 make_cover.py <fontdir> <out.png> <LINE1> [LINE2 or ""] [EP]
#   two lines: LINE1 white, LINE2 cyan (e.g. "LOAD" "BALANCER");  one line: "" for LINE2 (e.g. "CACHING" "" 02) -> cyan
import os
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
fd, out = sys.argv[1], sys.argv[2]
T1 = sys.argv[3] if len(sys.argv)>3 else "LOAD"
T2 = sys.argv[4] if len(sys.argv)>4 else "BALANCER"
T2 = T2.strip()
EP = sys.argv[5] if len(sys.argv)>5 else "01"
W,H=1080,1920; S=2  # supersample
NAVY9=(10,18,34); NAVY7=(26,43,76); CYAN=(56,189,248); GREEN=(34,197,94)
BODY=(238,242,247); EAR=(195,206,221); SCREEN=(11,19,36); WHITE=(255,255,255)
def F(n,s): return ImageFont.truetype(f"{fd}/{n}", s*S)
# background radial
bg=Image.new("RGB",(W//4,H//4))
px=bg.load(); cx,cy=W/8,H/4*0.45
for y in range(H//4):
    for x in range(W//4):
        d=min(1,math.hypot(x-cx,(y-cy)*0.8)/(W/4*0.95))
        px[x,y]=tuple(int(NAVY7[i]+(NAVY9[i]-NAVY7[i])*d) for i in range(3))
img=bg.resize((W*S,H*S),Image.BICUBIC)
d=ImageDraw.Draw(img)
# faint dot grid
for y in range(0,H,60):
    for x in range(30,W,60):
        d.ellipse([(x-2)*S,(y-2)*S,(x+2)*S,(y+2)*S],fill=(30,48,80))
def ctext(y,txt,font,fill):
    w=d.textlength(txt,font=font); d.text(((W*S-w)/2,y*S),txt,font=font,fill=fill)
def fitfont(txt,maxw,start):
    s=start
    while d.textlength(txt,font=F("unb900.ttf",s))>maxw*S: s-=2
    return F("unb900.ttf",s)
# pill
pf=F("sg700.ttf",34); pt=f"SYSTEM DESIGN  •  EP {EP}"
pw=d.textlength(pt,font=pf)/S+64; px0=(W-pw)/2; py=350
d.rounded_rectangle([px0*S,py*S,(px0+pw)*S,(py+70)*S],radius=35*S,outline=CYAN,width=3*S)
d.text(((px0+32)*S,(py+14)*S),pt,font=pf,fill=CYAN)
# titles
if T2:
    TMAX=int(os.environ.get("COVER_TITLE_MAX", 200))   # cap for short two-line titles (e.g. 150 keeps "SQL VS / NOSQL" in the grid crop)
    f1=fitfont(T1,960,TMAX); f2=fitfont(T2,960,TMAX)
    s1=min(f1.size,f2.size); f1=f2=F("unb900.ttf",s1//S)
    ctext(460,T1,f1,WHITE); ctext(460+s1/S*1.08,T2,f2,CYAN)
    title_bottom=460+s1/S*2.2
else:
    f1=fitfont(T1,960,230); s1=f1.size
    ctext(500,T1,f1,CYAN)
    title_bottom=500+s1/S*1.25
# Ping (spec geometry, 1080 canvas, group translate(0,90)); place scaled
sc=0.92; ox=(W-1080*sc)/2; oy=title_bottom-140
def T(x,y): return ((ox+x*sc)*S,(oy+(y+90)*sc)*S)
def rrect(x,y,w,h,r,fill,rot=None,piv=None,dst=img):
    layer=Image.new("RGBA",img.size,(0,0,0,0)); ld=ImageDraw.Draw(layer)
    a=T(x,y); b=T(x+w,y+h); ld.rounded_rectangle([a,b],radius=r*sc*S,fill=fill)
    if rot: layer=layer.rotate(-rot,center=T(*piv),resample=Image.BICUBIC)
    img.paste(layer,(0,0),layer)
# glow behind ping
glow=Image.new("RGBA",img.size,(0,0,0,0)); gd=ImageDraw.Draw(glow)
gc=T(540,470); gr=360*sc*S
gd.ellipse([gc[0]-gr,gc[1]-gr,gc[0]+gr,gc[1]+gr],fill=(56,189,248,60))
glow=glow.filter(ImageFilter.GaussianBlur(70*S)); img.paste(glow,(0,0),glow)
rrect(230,360,110,260,55,EAR,15,(285,360)); rrect(740,360,110,260,55,EAR,-15,(795,360))
d=ImageDraw.Draw(img)
d.rectangle([T(528,210),T(552,310)],fill=BODY)
c=T(540,205); r=32*sc*S; d.ellipse([c[0]-r,c[1]-r,c[0]+r,c[1]+r],fill=CYAN)
d.rounded_rectangle([T(300,300),T(780,720)],radius=120*sc*S,fill=BODY)
d.rounded_rectangle([T(350,360),T(730,640)],radius=64*sc*S,fill=SCREEN)
tri=[T(432,452),T(432,540),T(505,496)]
d.polygon(tri,fill=CYAN); d.line(tri+[tri[0]],fill=CYAN,width=int(20*sc*S),joint="curve")
for p in tri: d.ellipse([p[0]-10*sc*S,p[1]-10*sc*S,p[0]+10*sc*S,p[1]+10*sc*S],fill=CYAN)
d.rounded_rectangle([T(570,518),T(670,550)],radius=8*sc*S,fill=WHITE)
ping_bottom=oy+(720+90)*sc
# subtitle + green pill
sf=F("sg700.ttf",50); ctext(ping_bottom+40,os.environ.get("COVER_SUB","Under 1 minute  •  Hinglish mein"),sf,WHITE)
gf=F("sg700.ttf",42); gt="Interview-ready"
gw=d.textlength(gt,font=gf)/S+36+80; gx=(W-gw)/2; gy=ping_bottom+130
d.rounded_rectangle([gx*S,gy*S,(gx+gw)*S,(gy+80)*S],radius=40*S,fill=GREEN)
d.text(((gx+36)*S,(gy+14)*S),gt,font=gf,fill=NAVY9)
kx=gx+gw-46; ky=gy+40
d.line([((kx-16)*S,ky*S),((kx-4)*S,(ky+13)*S),((kx+18)*S,(ky-14)*S)],fill=NAVY9,width=8*S,joint="curve")
print("content y-range: 300 ..", gy+80, "(3:4 crop keeps 240..1680)")
img=img.resize((W,H),Image.LANCZOS); img.save(out)
# grid preview (3:4 center crop) + profile-grid thumbnail
img.crop((0,240,1080,1680)).resize((360,480),Image.LANCZOS).save(out.replace(".png","-grid-preview.png"))

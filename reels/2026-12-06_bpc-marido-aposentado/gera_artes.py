import sys, os
from PIL import Image, ImageDraw, ImageFont
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
NAVY=(14,29,58); GOLD=(199,163,77); WHITE=(255,255,255); MUTE=(160,172,196)
RED=(226,92,92); GREEN=(92,196,140); CARD=(24,42,78)
F="/usr/share/fonts/opentype/inter/Inter-%s.otf"
def f(w,s): return ImageFont.truetype(F%w,s)
W,H=1080,1920; X=96
def base():
    im=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(im)
    d.rectangle([X,300,X+90,308],fill=GOLD)
    d.text((X,1560),"@eusoubrunomarinho",font=f("Regular",34),fill=GOLD)
    return im,d
def wrap(d,text,font,maxw):
    out=[];line=""
    for w in text.split():
        t=(line+" "+w).strip()
        if d.textlength(t,font=font)<=maxw: line=t
        else: out.append(line); line=w
    out.append(line); return out
def para(d,y,text,font,fill,lh):
    for l in wrap(d,text,font,W-2*X): d.text((X,y),l,font=font,fill=fill); y+=lh
    return y
def row(d,y,label,val,col=WHITE,strike=False,bold=False):
    fl=f("Regular",40); fv=f("Bold" if bold else "SemiBold",44)
    d.text((X+40,y),label,font=fl,fill=MUTE if strike else WHITE)
    tw=d.textlength(val,font=fv); d.text((W-X-40-tw,y-2),val,font=fv,fill=col)
    if strike:
        lw=d.textlength(label,font=fl); d.line([X+40,y+26,X+40+lw,y+26],fill=RED,width=5)
        d.line([W-X-40-tw,y+26,W-X-40,y+26],fill=RED,width=5)
    return y+86

def conta(estado, n):
    im,d=base()
    tag={"antes":"A CONTA QUE FIZERAM","depois":"A CONTA PELA LEI"}[estado]
    d.text((X,350),tag,font=f("Bold",38),fill=GOLD)
    tit={"antes":"Renda da casa","depois":"Renda da casa"}[estado]
    d.text((X,410),tit,font=f("Bold",76),fill=WHITE)
    d.rounded_rectangle([X,560,W-X,1100],radius=28,fill=CARD)
    y=610
    y=row(d,y,"Renda da esposa (67)","R$ 0,00")
    if estado=="antes":
        y=row(d,y,"Aposentadoria do marido","R$ 1.621,00")
        y=row(d,y,"Pessoas na conta","2")
    else:
        y=row(d,y,"Aposentadoria do marido","R$ 1.621,00",strike=True)
        y=row(d,y,"Fora da conta (§ 14)","não entra",col=GOLD)
    d.line([X+40,y+6,W-X-40,y+6],fill=(60,80,120),width=2); y+=36
    if estado=="antes":
        y=row(d,y,"Renda por pessoa","R$ 810,50",col=RED,bold=True)
    else:
        y=row(d,y,"Renda por pessoa","R$ 0,00",col=GREEN,bold=True)
    row(d,y,"Limite do BPC","R$ 405,25",col=GOLD)
    # veredito
    if estado=="antes":
        d.text((X,1170),"“Passa do limite.”",font=f("Bold",64),fill=RED)
        para(d,1260,"É a conta que muita gente ouve, e por isso nem faz o pedido.",f("Regular",40),WHITE,58)
    else:
        d.text((X,1170),"Dentro do limite.",font=f("Bold",64),fill=GREEN)
        para(d,1260,"Se não houver outra renda na casa, a renda pode ficar zerada.",f("Regular",40),WHITE,58)
    d.text((X,1400),"Situação ilustrativa. Valores de 2026.",font=f("Regular",28),fill=MUTE)
    im.save(f"{OUT}/{n}.jpg",quality=92); return im

def capa():
    im,d=base()
    d.text((X,350),"BPC DO IDOSO",font=f("Bold",40),fill=GOLD)
    y=para(d,420,"Marido aposentado impede o BPC da esposa?",f("Bold",92),WHITE,108)
    para(d,y+40,"Nem sempre. A conta que fizeram pode estar errada.",f("Regular",46),WHITE,64)
    im.save(f"{OUT}/00_capa.jpg",quality=92)

def atencao():
    im,d=base()
    d.text((X,350),"ATENÇÃO",font=f("Bold",40),fill=GOLD)
    y=para(d,420,"Quando a regra não se aplica",f("Bold",80),WHITE,96)+40
    for t in ["Aposentadoria do marido acima de um salário mínimo: entra na conta.",
              "Marido com menos de 65 anos e sem deficiência: a regra não vale.",
              "Outra renda na casa: entra na conta.",
              "Cadastro Único desatualizado: o pedido trava."]:
        d.ellipse([X,y+18,X+16,y+34],fill=GOLD)
        y=para_ind(d,y,t)+28
    im.save(f"{OUT}/03_atencao.jpg",quality=92)
def para_ind(d,y,t):
    fo=f("Regular",44)
    for l in wrap(d,t,fo,W-2*X-44): d.text((X+44,y),l,font=fo,fill=WHITE); y+=62
    return y
capa(); a=conta("antes","01_conta_antes"); b=conta("depois","02_conta_depois"); atencao()

from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
import os, textwrap

OUT = r"C:\Users\user\Downloads\Capitulos_8_y_9_Sistema2.pdf"
SOURCE_IMAGE = r"C:\Users\user\Downloads\Sistema2_assets\image_4.jpeg"
W, H = 810, 1440
CREAM = HexColor("#FBF6EA")
INK = HexColor("#201E20")
GRAY = HexColor("#62605C")
GOLD = HexColor("#E2A337")
GOLD_LIGHT = HexColor("#FFD369")
RED = HexColor("#D63440")
DARK = HexColor("#1E1722")

font_regular = r"C:\Windows\Fonts\Nunito-Regular.ttf"
font_bold = r"C:\Windows\Fonts\Nunito-Bold.ttf"
font_extra = r"C:\Windows\Fonts\Nunito-Bold.ttf"
for name,path in [("Nunito",font_regular),("Nunito-Bold",font_bold),("Nunito-Extra",font_extra)]:
    if os.path.exists(path): pdfmetrics.registerFont(TTFont(name,path))

c = canvas.Canvas(OUT, pagesize=(W,H))


def rounded(x,y,w,h,r,fill,stroke=None):
    c.setFillColor(fill)
    c.setStrokeColor(stroke or fill)
    c.roundRect(x,y,w,h,r,fill=1,stroke=1)


def text(s,x,y,size=30,color=INK,font="Nunito-Bold",align="left",max_width=None,line_gap=7):
    c.setFillColor(color); c.setFont(font,size)
    if max_width:
        words=s.split(); lines=[]; cur=""
        for w in words:
            test=(cur+" "+w).strip()
            if stringWidth(test,font,size)<=max_width: cur=test
            else:
                if cur: lines.append(cur)
                cur=w
        if cur: lines.append(cur)
    else:
        lines=s.split("\n")
    for i,line in enumerate(lines):
        yy=y-i*(size+line_gap)
        if align=="center": c.drawCentredString(x,yy,line)
        elif align=="right": c.drawRightString(x,yy,line)
        else: c.drawString(x,yy,line)
    return y-len(lines)*(size+line_gap)


def page_base():
    c.setFillColor(CREAM); c.rect(0,0,W,H,fill=1,stroke=0)
    c.setStrokeColor(GOLD); c.setLineWidth(5)
    c.line(45,125,45,H-115)
    c.setFillColor(GOLD); c.circle(45,H-150,9,fill=1,stroke=0)


def footer(page,total):
    c.setStrokeColor(HexColor("#CBC7BE")); c.setLineWidth(2)
    c.line(45,112,W-45,112)
    if os.path.exists(SOURCE_IMAGE):
        c.saveState(); c.translate(50,25); c.circle(33,38,34,fill=0,stroke=0)
        c.drawImage(SOURCE_IMAGE,0,4,68,68,mask='auto',preserveAspectRatio=True,anchor='c')
        c.restoreState()
        c.setFillColor(GOLD); c.setLineWidth(4); c.circle(83,62,38,fill=0,stroke=1)
    c.setFillColor(INK); c.setFont("Nunito-Bold",24); c.drawString(150,47,"@crazi.nq")
    c.setFillColor(INK); c.setFont("Nunito-Bold",22); c.drawRightString(W-55,47,f"{page:02} / {total:02}")


def kicker(s):
    c.setFillColor(GOLD); c.setFont("Nunito-Bold",20)
    c.drawString(176,1315,s.upper())


def dark_panel(x,y,w,h,title,items,accent=GOLD_LIGHT):
    rounded(x,y,w,h,34,DARK,DARK)
    c.setFillColor(GOLD_LIGHT); c.setFont("Nunito-Bold",18); c.drawCentredString(x+w/2,y+h-46,"LA IDEA")
    text(title,x+35,y+h-98,w-70,39,HexColor("#FFFFFF"),"Nunito-Extra","left")
    pill_y=y+55
    pill_w=(w-100)/len(items)
    for i,item in enumerate(items):
        px=x+36+i*(pill_w+14)
        rounded(px,pill_y,pill_w,58,29,HexColor("#30263A"),HexColor("#30263A"))
        c.setFillColor(accent); c.circle(px+18,pill_y+29,5,fill=1,stroke=0)
        text(item,px+35,pill_y+20,pill_w-45,20,HexColor("#FFFFFF"),"Nunito-Bold","left")


def heading(num,title_text,eyebrow=None):
    if eyebrow: kicker(eyebrow)
    c.setFillColor(GOLD if num==1 else RED); c.setFont("Nunito-Extra",96)
    c.drawString(176,1125,str(num))
    c.setFillColor(INK); c.setFont("Nunito-Extra",54)
    # split title manually by max width
    words=title_text.split(); lines=[]; cur=""
    for word in words:
        test=(cur+" "+word).strip()
        if stringWidth(test,"Nunito-Extra",54)<=565:
            cur=test
        else:
            lines.append(cur); cur=word
    if cur: lines.append(cur)
    y=1260
    for i,line in enumerate(lines):
        c.drawString(176,y-i*58,line)
    return y-len(lines)*58


def numbered_rules(rules,y=700):
    c.setFillColor(INK); c.setFont("Nunito-Bold",42); c.drawString(176,y,"Tres reglas de la ejecución")
    yy=y-85
    for i,(head,body) in enumerate(rules,1):
        c.setFillColor(GOLD_LIGHT); c.circle(100,yy+12,31,fill=1,stroke=0)
        c.setFillColor(DARK); c.setFont("Nunito-Extra",24); c.drawCentredString(100,yy+4,str(i))
        c.setFillColor(INK); c.setFont("Nunito-Bold",29); c.drawString(176,yy+20,head)
        text(body,176,yy-25,24,GRAY,"Nunito","left",590)
        yy-=150

TOTAL=6

# PAGE 1: Chapter 8 overview
page_base(); kicker("Parte 1 de 5 • estrategia Nasdaq")
text("El método: contexto + confirmación",176,1260,54,INK,"Nunito-Extra", "left",565)
text("CAPÍTULO 8",176,1088,22,GOLD,"Nunito-Bold")
text("Estrategia NASDAQ utilizando EMA 200 en 15 minutos y entradas en 1 minuto",176,1040,34,INK,"Nunito-Bold","left",565)
text("Una estrategia clara reduce la improvisación. El objetivo es alinear la dirección de 15 minutos con el momento de ejecución en 1 minuto, con disciplina y control de riesgo.",176,890,28,GRAY,"Nunito","left",565,9)
rounded(176,520,590,255,34,DARK,DARK)
c.setFillColor(GOLD_LIGHT); c.setFont("Nunito-Bold",18); c.drawCentredString(471,725,"LA IDEA")
c.setFillColor(HexColor("#FFFFFF")); c.setFont("Nunito-Extra",36); c.drawCentredString(471,620,"15 minutos define el sesgo")
c.drawCentredString(471,570,"1 minuto confirma la entrada")
# three pills
for i,(dot,label) in enumerate([(GOLD_LIGHT,"Sesgo técnico"),(HexColor("#80D8B1"),"Retroceso"),(HexColor("#8EC5FF"),"Bracket listo")]):
    px=205+i*195
    rounded(px,330,180,58,29,HexColor("#30263A"),HexColor("#30263A"))
    c.setFillColor(dot); c.circle(px+18,359,5,fill=1,stroke=0)
    c.setFillColor(HexColor("#FFFFFF")); c.setFont("Nunito-Bold",18); c.drawString(px+32,348,label)
text("Como metodología educativa, no garantiza rentabilidad ni aprobación de evaluaciones.",176,230,22,RED,"Nunito-Bold","left",590)
footer(1,TOTAL); c.showPage()

# PAGE 2: components
page_base(); kicker("Parte 2 de 5 • componentes")
heading(8,"Cinco componentes del método")
components=[
("15m + EMA 200","Observa precio, máximos/mínimos y EMA 200."),
("Entrada en 1m","Espera retroceso a una zona de valor y confirmación."),
("Stop estructural","Colócalo donde el escenario pierde sentido."),
("Take Profit","Define objetivo por R:B y niveles de liquidez."),
("Máximo 1 operación","Opera una vez al día como ejemplo de disciplina.")]
y=1040
for i,(head,body) in enumerate(components,1):
    c.setFillColor(GOLD_LIGHT); c.circle(100,y+10,31,fill=1,stroke=0)
    c.setFillColor(DARK); c.setFont("Nunito-Extra",24); c.drawCentredString(100,y+2,str(i))
    c.setFillColor(INK); c.setFont("Nunito-Bold",30); c.drawString(176,y+15,head)
    text(body,176,y-25,24,GRAY,"Nunito","left",590)
    y-=170
rounded(176,180,590,125,28,DARK,DARK)
text("Resumen: contexto claro + ejecución confirmada + riesgo definido.",210,265,27,HexColor("#FFFFFF"),"Nunito-Bold","left",520)
footer(2,TOTAL); c.showPage()

# PAGE 3: no trade
page_base(); kicker("Parte 3 de 5 • control de entrada")
heading(8,"Cuándo NO operar")
avoid=[
("EL MERCADO ESTÁ LATERAL","Cruces constantes de la EMA 200 sin dirección clara."),
("HAY MOVIMIENTO EXTREMO","El precio está muy lejos de la EMA tras una vela vertical."),
("HAY NOTICIAS CRÍTICAS","Publicaciones de alto impacto generan volatilidad errática."),
("YA CUMPLISTE EL PLAN","Terminaste tu operación o no calculaste el riesgo."),
]
y=920
for i,(head,body) in enumerate(avoid,1):
    c.setFillColor(GOLD if i%2 else RED); c.circle(100,y+12,31,fill=1,stroke=0)
    c.setFillColor(DARK); c.setFont("Nunito-Extra",24); c.drawCentredString(100,y+4,str(i))
    c.setFillColor(INK); c.setFont("Nunito-Bold",29); c.drawString(176,y+18,head)
    text(body,176,y-25,24,GRAY,"Nunito","left",590)
    y-=180
rounded(176,180,590,170,28,DARK,DARK)
c.setFillColor(GOLD_LIGHT); c.setFont("Nunito-Bold",18); c.drawCentredString(471,305,"MI CONSEJO")
text("No operar también es una decisión profesional. Espera el cierre de vela en 1 minuto y conserva el bracket preparado.",210,250,27,HexColor("#FFFFFF"),"Nunito-Bold","left",520)
footer(3,TOTAL); c.showPage()

# PAGE 4: example
page_base(); kicker("Parte 4 de 5 • ejemplo hipotético")
heading(8,"Ejemplo paso a paso")
steps=[
("15 MIN • 9:35 EST","MNQ sobre EMA 200, con mínimos crecientes. Sesgo: LONG."),
("1 MIN • 9:42 EST","Retroceso a soporte previo y vela alcista tras rechazo bajista."),
("EJECUCIÓN","Compra de 2 MNQ en 25,020. SL estructural en 25,000."),
("RIESGO Y OBJETIVO","20 puntos = $80 con 2 MNQ. R:B objetivo hipotético 1:2."),
]
y=930
for i,(head,body) in enumerate(steps,1):
    c.setFillColor(GOLD_LIGHT); c.circle(100,y+10,31,fill=1,stroke=0)
    c.setFillColor(DARK); c.setFont("Nunito-Extra",24); c.drawCentredString(100,y+2,str(i))
    c.setFillColor(INK); c.setFont("Nunito-Bold",29); c.drawString(176,y+16,head)
    text(body,176,y-22,24,GRAY,"Nunito","left",590)
    y-=155
rounded(176,230,590,190,34,DARK,DARK)
c.setFillColor(GOLD_LIGHT); c.setFont("Nunito-Bold",18); c.drawCentredString(471,376,"CIERRE DEL PLAN")
c.setFillColor(HexColor("#FFFFFF")); c.setFont("Nunito-Extra",34); c.drawCentredString(471,305,"SL o TP: terminar la sesión")
c.setFillColor(HexColor("#FFFFFF")); c.setFont("Nunito-Bold",24); c.drawCentredString(471,260,"No abrir una segunda operación por impulso")
footer(4,TOTAL); c.showPage()

# PAGE 5: chapter 9
page_base(); kicker("Parte 5 de 5 • apertura de Nueva York")
heading(9,"Rutina antes de las 9:30")
routine=[
("CALENDARIO","Revisa noticias de alto impacto y su hora."),
("NIVELES","Marca máximos, mínimos y rangos relevantes."),
("CONTEXTO","Observa 15 minutos con EMA 200."),
("PLATAFORMAS","Confirma Tradovate, TradingView y cuenta."),
("RIESGO","Define riesgo en dólares antes de operar."),
]
y=920
for i,(head,body) in enumerate(routine,1):
    c.setFillColor(GOLD_LIGHT); c.circle(100,y+10,31,fill=1,stroke=0)
    c.setFillColor(DARK); c.setFont("Nunito-Extra",24); c.drawCentredString(100,y+2,str(i))
    c.setFillColor(INK); c.setFont("Nunito-Bold",29); c.drawString(176,y+16,head)
    text(body,176,y-22,24,GRAY,"Nunito","left",590)
    y-=135
rounded(176,200,590,175,28,DARK,DARK)
c.setFillColor(GOLD_LIGHT); c.setFont("Nunito-Bold",18); c.drawCentredString(471,330,"PRIMEROS MINUTOS")
text("Observa la reacción del mercado; no presiones Buy o Sell en el primer segundo.",210,275,27,HexColor("#FFFFFF"),"Nunito-Bold","left",520)
footer(5,TOTAL); c.showPage()

# PAGE 6: final summary/exercise
page_base(); kicker("Resumen • ejercicio • advertencia")
text("Resuelve antes de operar",176,1260,54,INK,"Nunito-Extra","left",565)
rounded(176,1010,590,185,34,DARK,DARK)
c.setFillColor(GOLD_LIGHT); c.setFont("Nunito-Bold",18); c.drawCentredString(471,1148,"EJERCICIO")
text("Si en 15 minutos el precio cruza la EMA 200 sin dirección clara, ¿qué decisión corresponde?",210,1090,29,HexColor("#FFFFFF"),"Nunito-Bold","left",520)
text("Respuesta: no operar o esperar una estructura clara.",176,820,30,INK,"Nunito-Bold","left",590)
text("Resumen",176,720,38,GOLD,"Nunito-Extra")
text("La EMA 200 aporta contexto en 15 minutos; la vela confirmada aporta precisión en 1 minuto; el Stop Loss protege el riesgo; y una sola operación planificada evita impulsos.",176,650,27,GRAY,"Nunito","left",590,8)
rounded(176,260,590,205,28,HexColor("#F1D5B0"),HexColor("#F1D5B0"))
c.setFillColor(RED); c.setFont("Nunito-Bold",24); c.drawString(210,415,"AVISO DE RIESGO")
text("El trading de futuros implica riesgo real de pérdida. Estos ejemplos son hipotéticos y no garantizan rentabilidad, aprobación de evaluaciones ni retiros.",210,360,25,INK,"Nunito","left",520,7)
footer(6,TOTAL)

c.save()
print(OUT)

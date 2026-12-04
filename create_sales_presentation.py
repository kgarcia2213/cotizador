from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

OUT = r"C:\Users\user\Downloads\FundedNext_Venta_Online.pptx"
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

NAVY=RGBColor(8,18,36); NAVY2=RGBColor(17,32,58); CYAN=RGBColor(49,196,231)
WHITE=RGBColor(246,248,252); GRAY=RGBColor(174,184,199); MINT=RGBColor(74,222,128)
GOLD=RGBColor(250,204,21); RED=RGBColor(248,113,113); PURPLE=RGBColor(167,139,250)

def box(slide,x,y,w,h,c,r=True):
    sh=slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if r else MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h)); sh.fill.solid(); sh.fill.fore_color.rgb=c; sh.line.fill.background(); return sh

def txt(slide,s,x,y,w,h,size=20,c=WHITE,b=False,align=PP_ALIGN.LEFT):
    tb=slide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); tf=tb.text_frame; tf.clear(); tf.word_wrap=True
    p=tf.paragraphs[0]; p.text=s; p.font.name="Aptos"; p.font.size=Pt(size); p.font.bold=b; p.font.color.rgb=c; p.alignment=align; return tb

def bg(slide):
    slide.background.fill.solid(); slide.background.fill.fore_color.rgb=NAVY
    box(slide,12.62,0,.71,7.5,NAVY2,False)

def pill(slide,s,x,y,w,c=CYAN,dark=NAVY):
    box(slide,x,y,w,.38,c,True); txt(slide,s.upper(),x,y+.02,w,.28,10,dark,True,PP_ALIGN.CENTER)

def title(slide,kicker,h,sub=None):
    pill(slide,kicker,.65,.45,2.25)
    txt(slide,h,.65,1.05,11.7,.65,32,WHITE,True)
    if sub: txt(slide,sub,.65,1.78,11.7,.45,15,GRAY)

def card(slide,x,y,w,h,head,body,accent=CYAN):
    box(slide,x,y,w,h,NAVY2,True); box(slide,x,y,w,.08,accent,False)
    txt(slide,head,x+.25,y+.35,w-.5,.48,20,WHITE,True)
    txt(slide,body,x+.25,y+1.05,w-.5,h-1.25,15,GRAY)

def footer(slide,n):
    txt(slide,"Futures Trading con FundedNext • Guía educativa",.65,7.03,8,.22,9,GRAY)
    txt(slide,f"{n:02}",12.05,7.01,.6,.22,9,GRAY,True,PP_ALIGN.RIGHT)

# 1
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
pill(s,"GUÍA DIGITAL",.65,.55,1.55,MINT)
txt(s,"De la teoría",.65,1.25,11,.58,42,WHITE,True)
txt(s,"a una operativa con método",.65,1.88,11.8,.58,42,CYAN,True)
txt(s,"Futures Trading con FundedNext",.65,2.82,8,.38,20,GRAY)
box(s,.65,3.55,7.45,1.35,NAVY2,True)
txt(s,"Aprende MNQ, Tradovate, TradingView,",.95,3.82,6.85,.32,18,WHITE,True)
txt(s,"gestión de riesgo y disciplina de trading",.95,4.22,6.85,.32,18,WHITE)
pill(s,"14 CAPÍTULOS + 3 RECURSOS",.65,5.55,3.05,GOLD)
pill(s,"ACCESO DIGITAL",3.95,5.55,2.15,PURPLE)
txt(s,"$14.99",10.15,5.35,2.1,.62,35,MINT,True,PP_ALIGN.RIGHT)
txt(s,"ENTREGADO EN PDF",9.7,6.02,2.55,.28,10,GRAY,True,PP_ALIGN.RIGHT)
footer(s,1)

# 2
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s); title(s,"LA REALIDAD","Acceder no es lo mismo que conservar")
card(s,.65,2.25,3.72,3.55,"UN SISTEMA DISPERSO","Cada concepto parece separado: reglas, plataforma, análisis y emociones.",RED)
card(s,4.80,2.25,3.72,3.55,"RIESGO CONFUSO","El saldo anunciado no equivale a la pérdida permitida por tu programa.",GOLD)
card(s,8.95,2.25,3.72,3.55,"IMPULSOS COSTOSOS","FOMO y revancha pueden destruir la cuenta antes de desarrollar consistencia.",CYAN)
footer(s,2)

# 3
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s); title(s,"LA SOLUCIÓN","Todo el proceso en una sola guía")
steps=[("01","ENTENDER","Programas, cuentas y contratos"),("02","CONFIGURAR","Tradovate y TradingView"),("03","CALCULAR","Riesgo, lotaje y R:B"),("04","EJECUTAR","Estrategia NASDAQ paso a paso"),("05","CONTROLAR","Auditar y sostener disciplina")]
for i,(n,h,b) in enumerate(steps):
    x=.65+i*2.42
    box(s,x,2.35,2.18,3.35,NAVY2,True); pill(s,n,x+.25,2.65,.55,[CYAN,MINT,GOLD,PURPLE,RED][i])
    txt(s,h,x+.25,3.32,1.68,.38,16,WHITE,True); txt(s,b,x+.25,3.95,1.68,1.15,14,GRAY)
footer(s,3)

# 4
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s); title(s,"PARA QUIÉN","Diseñado para traders que quieren orden")
for i,t in enumerate(["Quieres operar NASDAQ con MNQ.","Necesitas dominar Tradovate y TradingView.","Buscas una rutina clara para Nueva York.","Quieres calcular el riesgo antes de entrar.","Quieres desarrollar disciplina y consistencia."]):
    y=2.25+i*.75
    box(s,.65,y,.16,.16,MINT,True); txt(s,t,1.05,y-.10,10.8,.42,18,WHITE)
box(s,.65,6.18,11.85,.55,RED,True); txt(s,"No es asesoría financiera ni promesa de resultados",.65,6.30,11.85,.28,13,WHITE,True,PP_ALIGN.CENTER)
footer(s,4)

# 5
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s); title(s,"QUÉ INCLUYE","Contenido práctico completo")
card(s,.65,2.25,3.72,3.55,"14 CAPÍTULOS","Desde FundedNext y contratos hasta retiro y psicología.",CYAN)
card(s,4.80,2.25,3.72,3.55,"EJEMPLOS HIPOTÉTICOS","Cálculos aplicados a MNQ, NQ y operaciones de futuros.",MINT)
card(s,8.95,2.25,3.72,3.55,"3 HERRAMIENTAS","Checklist, calculadora de riesgo y diario de trading.",GOLD)
footer(s,5)

# 6
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s); title(s,"CAPÍTULOS 1-5","Fundamentos y ejecución técnica")
items=[("01","FundedNext Futures y programas"),("02","MNQ y NQ: puntos y valor"),("03","Configuración de Tradovate"),("04","Conexión con TradingView"),("05","Stop Loss, Take Profit y Bracket")]
for i,(n,t) in enumerate(items):
    y=2.22+i*.72; pill(s,n,.65,y,.55,[CYAN,MINT,GOLD,PURPLE,RED][i]); box(s,1.45,y-.02,11.05,.58,NAVY2,True); txt(s,t,1.75,y+.09,10.45,.28,16,WHITE)
footer(s,6)

# 7
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s); title(s,"CAPÍTULOS 6-9","Riesgo y estrategia NASDAQ")
items=[("06","Gestión del riesgo y capital"),("07","Cálculo de contratos y R:B"),("08","EMA 200 en 15m + entrada en 1m"),("09","Rutina de apertura de Nueva York")]
for i,(n,t) in enumerate(items):
    y=2.35+i*.78; pill(s,n,.65,y,.55,[CYAN,MINT,GOLD,PURPLE][i]); box(s,1.45,y-.02,11.05,.58,NAVY2,True); txt(s,t,1.75,y+.09,10.45,.28,16,WHITE)
footer(s,7)

# 8
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s); title(s,"CAPÍTULOS 10-14","Protección y disciplina")
items=[("10","Errores operativos"),("11","Reglas y restricciones"),("12","Plan de trading de 30 días"),("13","Preparación para el primer retiro"),("14","Psicología y disciplina")]
for i,(n,t) in enumerate(items):
    y=2.22+i*.72; pill(s,n,.65,y,.55,[CYAN,MINT,GOLD,PURPLE,RED][i]); box(s,1.45,y-.02,11.05,.58,NAVY2,True); txt(s,t,1.75,y+.09,10.45,.28,16,WHITE)
footer(s,8)

# 9 Risk
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s); title(s,"BENEFICIO 1","Calcula antes de enviar una orden")
box(s,.65,2.25,7.15,3.55,NAVY2,True)
txt(s,"CONTRATOS",1.0,2.68,6.45,.35,16,CYAN,True)
txt(s,"Riesgo máximo ÷ (puntos SL × valor por punto)",1.0,3.30,6.25,.75,23,WHITE,True)
txt(s,"MNQ: $2 por punto  |  NQ: $20 por punto",1.0,4.50,6.25,.38,15,GRAY)
box(s,8.05,2.25,4.45,3.55,NAVY2,True)
txt(s,"Ejemplo",8.35,2.68,3.85,.35,16,GOLD,True)
txt(s,"$100 ÷ (20 × $2)\n= 2 contratos MNQ",8.35,3.30,3.85,1.15,21,WHITE,True)
txt(s,"Hipotético. Sin garantías.",8.35,5.02,3.85,.28,12,GRAY)
footer(s,9)

# 10 Strategy
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s); title(s,"BENEFICIO 2","Contexto técnico + gatillo preciso")
box(s,.65,2.25,5.65,3.55,NAVY2,True); txt(s,"15 MINUTOS",1.0,2.68,4.95,.35,18,CYAN,True)
txt(s,"EMA 200 y estructura para definir el sesgo: alcista o bajista.",1.0,3.40,4.95,1.05,17,GRAY)
box(s,6.55,2.25,5.95,3.55,NAVY2,True); txt(s,"1 MINUTO",6.90,2.68,5.25,.35,18,MINT,True)
txt(s,"Retroceso, cierre de vela y relación R:B definida antes de entrar.",6.90,3.40,5.05,1.05,17,GRAY)
pill(s,"UNA OPERACIÓN PLANEADA AL DÍA",7.95,5.18,4.55,GOLD)
footer(s,10)

# 11 Tools
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s); title(s,"HERRAMIENTAS","Recursos incluidos")
card(s,.65,2.25,3.72,3.55,"CHECKLIST","Antes, durante y después: plataforma, riesgo, salida y auditoría.",CYAN)
card(s,4.80,2.25,3.72,3.55,"CALCULADORA","Riesgo monetario, beneficio potencial y contratos sugeridos.",MINT)
card(s,8.95,2.25,3.72,3.55,"DIARIO","Registro de operación, errores y lección aprendida.",GOLD)
footer(s,11)

# 12 Plan
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s); title(s,"PLAN 30 DÍAS","Construye el hábito en cuatro fases")
card(s,.65,2.25,2.72,3.55,"SEMANA 1","Configuración y práctica.",CYAN)
card(s,3.62,2.25,2.72,3.55,"SEMANA 2","Ejecución disciplinada.",MINT)
card(s,6.59,2.25,2.72,3.55,"SEMANA 3","Auditoría y corrección.",GOLD)
card(s,9.56,2.25,2.72,3.55,"SEMANA 4","Consolidación.",RED)
footer(s,12)

# 13 Psychology
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s); title(s,"DIFERENCIA REAL","La disciplina protege tu operativa")
card(s,.65,2.25,3.72,3.55,"MIDE EL PROCESO","Evalúa el cumplimiento del plan en bloques de operaciones.",CYAN)
card(s,4.80,2.25,3.72,3.55,"ACEPTA EL RIESGO","El Stop Loss es parte del costo operativo, no un fracaso.",MINT)
card(s,8.95,2.25,3.72,3.55,"EVITA IMPULSOS","No aumentes contratos ni persigas pérdidas por emoción.",RED)
footer(s,13)

# 14 Offer
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
pill(s,"OFERTA DIGITAL",.65,.55,1.55,MINT)
txt(s,"Futures Trading",.65,1.30,11,.58,38,WHITE,True)
txt(s,"con FundedNext",.65,1.93,11,.58,38,CYAN,True)
box(s,.65,3.10,7.45,2.18,NAVY2,True)
txt(s,"14 capítulos completos",.95,3.43,6.85,.38,20,WHITE,True)
txt(s,"✓ Ejemplos prácticos  ✓ 3 recursos descargables\n✓ Plan de 30 días  ✓ Avisos de riesgo",.95,4.02,6.85,.85,16,GRAY)
box(s,8.55,2.95,3.95,2.85,MINT,True)
txt(s,"ACCESO DIGITAL",8.85,3.28,3.35,.30,12,NAVY,True,PP_ALIGN.CENTER)
txt(s,"$14.99",8.85,3.80,3.35,.72,42,NAVY,True,PP_ALIGN.CENTER)
txt(s,"PDF EDITABLE/LECTURA",8.85,4.65,3.35,.28,11,NAVY,True,PP_ALIGN.CENTER)
pill(s,"ADQUIERE TU GUÍA",.65,6.18,2.35,GOLD)
footer(s,14)

# 15 Cta
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
pill(s,"EMPIEZA HOY",.65,.55,1.55,GOLD)
txt(s,"Construye una operativa",.65,1.32,11.5,.68,40,WHITE,True)
txt(s,"más ordenada",.65,2.02,11.5,.68,40,CYAN,True)
card(s,.65,3.25,3.72,2.25,"PASO 1","Descarga la guía.",CYAN)
card(s,4.80,3.25,3.72,2.25,"PASO 2","Estudia y practica.",MINT)
card(s,8.95,3.25,3.72,2.25,"PASO 3","Aplica con control.",GOLD)
pill(s,"OBTENER LA GUÍA — $14.99",8.90,6.18,3.60,MINT)
footer(s,15)

# 16 Risk notice
s=prs.slides.add_slide(prs.slide_layouts[6]); bg(s); title(s,"AVISO IMPORTANTE","Educación, riesgo y transparencia")
box(s,.65,2.25,11.85,3.55,NAVY2,True)
txt(s,"• Material exclusivamente educativo e informativo.\n\n• Trading de futuros conlleva riesgo real de pérdida.\n\n• No constituye asesoría financiera ni garantiza aprobación, rentabilidad o retiros.\n\n• Las condiciones de cada programa pueden cambiar; verifica las fuentes oficiales.",1.0,2.75,11.15,2.55,17,WHITE)
pill(s,"VERIFICA ANTES DE OPERAR",8.70,6.18,3.75,GOLD)
footer(s,16)

prs.save(OUT)
print(OUT)
print("slides",len(prs.slides))

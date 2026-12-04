from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

OUT = r"C:\Users\user\Downloads\Futures_Trading_FundedNext_Presentacion_Ventas.pptx"
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

NAVY = RGBColor(10,18,35)
NAVY2 = RGBColor(18,31,55)
CYAN = RGBColor(56,189,248)
MINT = RGBColor(52,211,153)
WHITE = RGBColor(245,248,252)
GRAY = RGBColor(166,177,194)
GOLD = RGBColor(250,204,21)
RED = RGBColor(248,113,113)


def rect(slide, x,y,w,h,color,radius=False):
    shape=slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE, Inches(x),Inches(y),Inches(w),Inches(h))
    shape.fill.solid(); shape.fill.fore_color.rgb=color
    shape.line.fill.background()
    return shape


def text(slide, value, x,y,w,h, size=24, color=WHITE, bold=False, align=PP_ALIGN.LEFT, font="Aptos"):
    box=slide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h))
    tf=box.text_frame; tf.clear(); tf.word_wrap=True
    p=tf.paragraphs[0]; p.text=value; p.alignment=align
    p.font.name=font; p.font.size=Pt(size); p.font.bold=bold; p.font.color.rgb=color
    return box


def pill(slide, value, x,y,w,color=CYAN):
    rect(slide,x,y,w,.38,color,True)
    text(slide,value,x,y+.02,w,.30,11,NAVY,True,PP_ALIGN.CENTER)


def title(slide, eyebrow, heading, sub=None):
    pill(slide,eyebrow.upper(),.65,.45,2.15)
    text(slide,heading,.65,1.05,12,.75,32,WHITE,True)
    if sub: text(slide,sub,.65,1.78,11.7,.48,15,GRAY)


def footer(slide,n):
    text(slide,"Futures Trading con FundedNext  •  Educación y gestión de riesgo",.65,7.05,9,.22,9,GRAY)
    text(slide,f"{n:02}",12.1,7.02,.55,.25,9,GRAY,True,PP_ALIGN.RIGHT)


def add_bg(slide):
    bg=slide.background; bg.fill.solid(); bg.fill.fore_color.rgb=NAVY
    rect(slide,12.55,0,.78,7.5,NAVY2)


def bullet_list(slide, items, x,y,w, size=17, color=WHITE, accent=MINT):
    for i,item in enumerate(items):
        yy=y+i*.62
        rect(slide,x,yy+.08,.12,.12,accent,True)
        text(slide,item,x+.25,yy,w-.25,.48,size,color)


def cards(slide, cards, y=2.25, h=3.55):
    gap=.22; x=.65; w=(11.85-gap*(len(cards)-1))/len(cards)
    for i,(head,body,accent) in enumerate(cards):
        xx=x+i*(w+gap)
        rect(slide,xx,y,w,h,NAVY2,True)
        rect(slide,xx,y,w,.09,accent)
        text(slide,head,xx+.25,y+.35,w-.5,.55,20,WHITE,True)
        text(slide,body,xx+.25,y+1.1,w-.5,h-1.35,14,GRAY)

# 1 Cover
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s)
pill(s,"GUÍA PREMIUM",.65,.55,1.55,MINT)
text(s,"FUTURES TRADING",.65,1.25,11.1,.65,43,WHITE,True)
text(s,"CON FUNDEDNEXT",.65,1.95,11.1,.65,43,CYAN,True)
text(s,"Un método práctico para operar NASDAQ con reglas, riesgo controlado y disciplina.",.65,3.05,8.3,.75,20,GRAY)
rect(s,.65,4.25,7.7,1.25,NAVY2,True)
text(s,"MNQ • Tradovate • TradingView",.95,4.47,7.1,.32,19,WHITE,True)
text(s,"EMA 200  +  Entrada en 1 minuto  +  Plan de 30 días",.95,4.92,7.1,.35,14,CYAN)
text(s,"Por Kenia Garcia",.65,6.35,5,.28,13,WHITE,True)
footer(s,1)

# 2 Problem
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"EL PROBLEMA","Acceder a una cuenta financiada no garantiza conservarla")
cards(s,[
("Información dispersa","Reglas, plataformas, cálculos y psicología están separadas, sin un sistema completo.",RED),
("Riesgo mal medido","El saldo nominal no representa cuánto puedes perder según las reglas reales.",GOLD),
("Operativa impulsiva","FOMO, revancha y sobreapalancamiento convierten una ventaja técnica en pérdidas.",CYAN)
]); footer(s,2)

# 3 Promise
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"LA SOLUCIÓN","Una ruta completa, paso a paso", "Aprende a prepararte, ejecutar y auditar antes de perseguir resultados")
cards(s,[
("COMPRENDER","Programas, contratos, plataformas y reglas vigentes.",CYAN),
("CONTROLAR","Riesgo en dólares, lotaje, Stop Loss y relación riesgo-beneficio.",MINT),
("EJECUTAR","EMA 200 en 15 minutos y confirmación en 1 minuto.",GOLD),
("CONSOLIDAR","Plan de 30 días, diario de trading y disciplina psicológica.",RED)
]); footer(s,3)

# 4 Audience
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"IDEAL PARA","¿Esta guía encaja contigo?")
bullet_list(s,["Quieres operar futuros NASDAQ con MNQ o entender cuándo usar NQ.","Necesitas aprender Tradovate y su conexión con TradingView.","Buscas una rutina clara para la apertura de Nueva York.","Quieres convertirte en un operador más consistente y auditable.","Prefieres una estrategia educativa estructurada, no promesas de riqueza."],.65,2.25,11.2,18)
pill(s,"NO ES ASESORÍA FINANCIERA",9.15,6.25,3.35,RED); footer(s,4)

# 5 Included
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"CONTENIDO","Lo que obtienes")
cards(s,[
("14 capítulos","Fundamentos hasta psicología, retiros y plan de 30 días.",CYAN),
("Ejemplos prácticos","Cálculos hipotéticos aplicados a MNQ, NQ y Bracket Orders.",MINT),
("3 herramientas","Checklist, calculadora de riesgo y diario de trading.",GOLD),
("Proceso completo","Configuración, ejecución, auditoría y preparación de retiro.",RED)
]); footer(s,5)

# 6 Programs
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"ELIGE","Tres programas, tres perfiles")
# table-like cards
cards(s,[
("FLEX","$50K de referencia\nConsistencia: 40% en evaluación\nSin límite diario de pérdida\nSin consistencia financiado\nBeneficios: 95%\nRecompensas: cada 5 días*",CYAN),
("RAPID DAILY","$25K de referencia\nSin consistencia en evaluación\nCon límite diario de pérdida\nSin consistencia financiado\nBeneficios: 90%\nRecompensas: diaria*",MINT),
("RAPID PRO","$25K de referencia\nSin consistencia en evaluación\nSin límite diario de pérdida\nConsistencia: 40% financiado\nBeneficios: 90%\nRecompensas: cada 3 días*",GOLD)
],2.15,3.75)
text(s,"*Condiciones sujetas a cambios y deben verificarse en el panel oficial.",.65,6.18,11.6,.28,10,GRAY); footer(s,6)

# 7 Selection
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"DECISIÓN","¿Cómo elegir el programa adecuado?")
cards(s,[
("Tu experiencia","¿Puedes respetar límites y operar sin perseguir resultados?",CYAN),
("Tu tolerancia","¿Prefieres un límite diario o operas mejor con otra estructura?",MINT),
("Tu disciplina","¿Puedes cumplir consistencia y mantener un registro limpio?",GOLD),
("Tu tiempo","¿Dispone tu agenda de una rutina previa y revisión posterior?",RED)
])
pill(s,"VERIFICA LAS REGLAS ANTES DE COMPRAR",8.25,6.25,4.1,GOLD); footer(s,7)

# 8 MNQ vs NQ
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"CONTRATO","MNQ para precision; NQ para mayor tamaño")
cards(s,[
("MNQ • Micro","1/10 del NQ\n$0.50 por tick\n$2 por punto\nIdeal para ajustar contratos y medir riesgo con detalle.",MINT),
("NQ • E-mini","Contrato estándar\n$5 por tick\n$20 por punto\nUn movimiento exige controlar el impacto multiplicado.",GOLD)
])
rect(s,7.95,2.25,4.55,3.55,NAVY2,True)
text(s,"Ejemplo de 20 puntos",8.25,2.65,3.9,.38,18,WHITE,True)
text(s,"1 MNQ  =  $40",8.25,3.35,3.9,.42,24,MINT,True)
text(s,"1 NQ    =  $400",8.25,4.05,3.9,.42,24,GOLD,True)
text(s,"Mismo movimiento. Impacto 10× mayor.",8.25,5.05,3.9,.38,13,GRAY)
footer(s,8)

# 9 Setup
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"PLATAFORMAS","Del gráfico a la ejecución")
steps=[("1","Tradovate","Configura cuenta, contrato y módulos."),("2","TradingView","Analiza contexto, indicadores y niveles."),("3","Conexión","Activa add-on y verifica la cuenta."),("4","Cruce de datos","Contrasta posiciones y órdenes antes de operar.")]
for i,(num,h,b) in enumerate(steps):
    x=.65+i*3.02
    rect(s,x,2.35,2.75,3.35,NAVY2,True)
    pill(s,num,x+.25,2.65,.55,CYAN)
    text(s,h,x+.25,3.28,2.25,.55,19,WHITE,True)
    text(s,b,x+.25,4.05,2.25,1.0,14,GRAY)
footer(s,9)

# 10 Bracket
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"PROTECCIÓN","Stop Loss + Take Profit + Bracket")
# Visual flow
rect(s,.65,2.35,3.2,2.65,NAVY2,True); text(s,"STOP LOSS",.95,2.75,2.6,.35,19,RED,True); text(s,"Limita la pérdida en el nivel donde la idea pierde sentido.",.95,3.32,2.6,1.15,15,GRAY)
text(s,"+",4.15,3.20,.55,.55,32,WHITE,True,PP_ALIGN.CENTER)
rect(s,4.75,2.35,3.2,2.65,NAVY2,True); text(s,"TAKE PROFIT",5.05,2.75,2.6,.35,19,MINT,True); text(s,"Define la ganancia potencial con una relación coherente.",5.05,3.32,2.6,1.15,15,GRAY)
text(s,"→",8.25,3.20,.55,.55,32,WHITE,True,PP_ALIGN.CENTER)
rect(s,8.85,2.35,3.65,2.65,NAVY2,True); text(s,"BRACKET / OCO",9.15,2.75,3.05,.35,19,CYAN,True); text(s,"Automatiza las salidas: una cancela a la otra.",9.15,3.32,3.05,.75,15,GRAY)
text(s,"Ninguna orden garantiza el precio exacto ante gaps o deslizamiento.",.65,6.05,11.5,.35,13,GOLD,True); footer(s,10)

# 11 Risk formula
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"GESTIÓN","Calcula antes de ejecutar")
rect(s,.65,2.25,7.1,3.75,NAVY2,True)
text(s,"RIESGO EN DÓLARES",1.0,2.65,6.5,.35,17,CYAN,True)
text(s,"Contratos = Riesgo máximo ÷ (puntos de Stop Loss × valor por punto)",1.0,3.25,6.4,.75,22,WHITE,True)
text(s,"Redondea siempre hacia abajo.\nMNQ: $2 por punto  •  NQ: $20 por punto",1.0,4.35,6.4,.8,16,GRAY)
rect(s,8.05,2.25,4.45,3.75,NAVY2,True)
text(s,"Ejemplo hipotético",8.35,2.65,3.8,.35,17,GOLD,True)
text(s,"Riesgo máximo: $100\nStop Loss: 20 puntos\nMNQ: $2/punto",8.35,3.25,3.8,1.25,18,WHITE)
text(s,"100 ÷ (20 × 2) = 2 contratos",8.35,4.85,3.8,.55,16,MINT,True)
text(s,"Capacidad; nunca garantía.",8.35,5.55,3.8,.28,11,GRAY)
footer(s,11)

# 12 Strategy
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"MÉTODO","Estrategia NASDAQ: contexto + confirmación")
rect(s,.65,2.25,5.65,3.75,NAVY2,True)
text(s,"1  CONTEXTO • 15 MINUTOS",1.0,2.68,4.95,.38,18,CYAN,True)
text(s,"Precio sobre EMA 200 + estructura alcista → sesgo LONG\n\nPrecio bajo EMA 200 + estructura bajista → sesgo SHORT",1.0,3.35,4.95,1.55,16,GRAY)
rect(s,6.55,2.25,5.95,3.75,NAVY2,True)
text(s,"2  EJECUCIÓN • 1 MINUTO",6.90,2.68,5.25,.38,18,MINT,True)
text(s,"Espera un retroceso ordenado, confirmación tras cierre de vela y relación R:B definida.",6.90,3.35,5.05,1.05,16,GRAY)
pill(s,"MÁXIMO 1 OPERACIÓN PLANIFICADA",8.25,5.15,3.85,GOLD)
footer(s,12)

# 13 NY Open
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"APERTURA","Rutina para la sesión de Nueva York")
steps=[("9:15","Calendario económico y niveles clave"),("9:20","Cuenta, plataformas y contrato vigente"),("9:30","Observar sin perseguir la primera vela"),("9:35+","Confirmar contexto 15m y entrada 1m"),("Después","Una operación, límite o no operar")]
for i,(time,lab) in enumerate(steps):
    y=2.25+i*.78
    pill(s,time,.65,y,1.05,CYAN)
    rect(s,1.95,y-.02,10.55,.58,NAVY2,True)
    text(s,lab,2.25,y+.10,9.95,.28,15,WHITE)
text(s,"La ausencia de señal válida también es una decisión profesional.",.65,6.35,11.5,.32,13,GOLD,True)
footer(s,13)

# 14 30-day
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"PLAN 30 DÍAS","Cuatro semanas para construir hábitos")
cards(s,[
("SEMANA 1","Configuración y familiarización: plataformas, contrato, Bracket y calculadora.",CYAN),
("SEMANA 2","Ejecución disciplinada: EMA 200, 1 minuto, riesgo y límite diario.",MINT),
("SEMANA 3","Auditoría: diario, capturas, FOMO, confirmación y corrección.",GOLD),
("SEMANA 4","Consolidación: cumplimiento de reglas y próximos pasos.",RED)
],2.35,3.55)
text(s,"Mide el proceso por reglas cumplidas, no solo por dinero ganado.",.65,6.35,11.5,.32,13,WHITE,True)
footer(s,14)

# 15 Toolkit
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"HERRAMIENTAS","Tres recursos para operar con método")
cards(s,[
("CHECKLIST","Antes, durante y después de operar. Evita omisiones críticas.",CYAN),
("CALCULADORA","Fórmulas exactas para riesgo, beneficio y contratos sugeridos.",MINT),
("DIARIO","Registro operativo y auditoría semanal por cumplimiento.",GOLD)
],2.35,3.55)
pill(s,"PREPARA → EJECUTA → REGISTRA",8.8,6.35,3.7,CYAN)
footer(s,15)

# 16 Psychology
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"MENTALIDAD","La técnica falla cuando la emoción dirige")
cards(s,[
("MIEDO / FOMO","No entrar de forma válida o perseguir velas rápidas.",RED),
("EUFORIA","Aumentar contratos después de una racha positiva.",GOLD),
("FRUSTACIÓN","Venganza, duplicar riesgo y saltarse confirmaciones.",CYAN),
("SESGOS","Recencia, confirmación y ilusión de control.",MINT)
])
pill(s,"OPERAR CON PROBABILIDADES, NO CERTEZA",7.85,6.30,4.65,GOLD)
footer(s,16)

# 17 Warnings
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s); title(s,"CIERRE RESPONSABLE","Riesgo y transparencia")
rect(s,.65,2.20,11.85,3.45,NAVY2,True)
bullet_list(s,["Los ejemplos son hipotéticos y no garantizan aprobación, rentabilidad ni retiros.","Las reglas de FundedNext, los programas y recompensas pueden cambiar.","Verifica siempre el panel oficial, Help Futures y los términos vigentes.","El trading de futuros implica riesgo real de pérdida y no es adecuado para todos."],1.0,2.75,11.0,16,WHITE,RED)
pill(s,"EDUCACIÓN • DISCIPLINA • CONTROL",8.95,6.20,3.55,GOLD)
footer(s,17)

# 18 CTA
s=prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s)
pill(s,"SIGUIENTE PASO",.65,.55,1.55,MINT)
text(s,"DOMINA EL PROCESO",.65,1.35,11.5,.75,39,WHITE,True)
text(s,"ANTES DE BUSCAR EL RESULTADO",.65,2.10,11.5,.75,39,CYAN,True)
text(s,"Descarga la guía, completa el checklist y practica el cálculo de riesgo antes de abrir una operación real.",.65,3.35,10.5,.95,20,GRAY)
rect(s,.65,4.75,7.05,1.15,NAVY2,True)
text(s,"14 capítulos  •  Estrategia práctica  •  3 herramientas",.95,5.10,6.45,.35,17,WHITE,True)
text(s,"Futures Trading con FundedNext",.65,6.35,6.5,.32,14,MINT,True)
text(s,"Kenia Garcia",9.25,6.32,3.1,.32,14,WHITE,True,PP_ALIGN.RIGHT)
footer(s,18)

# save
prs.save(OUT)
print(OUT)
print("slides=", len(prs.slides))

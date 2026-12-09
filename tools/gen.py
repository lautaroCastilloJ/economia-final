import json,math
import os
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(HERE,'..','src','parts','svg.json')
INK="#1b1f2a";BLUE="#1d3fbf";RED="#d0342c";GR="#8a92a3"
def head(w,h,title): return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{title}" style="width:100%;height:auto;display:block;font-family:Schibsted Grotesk,system-ui,sans-serif;font-size:13px">'
def axes(ox,oy,w,h,xl,yl):
    return (f'<path d="M{ox},{oy-h} V{oy} H{ox+w}" fill="none" stroke="{INK}" stroke-width="1.5"/>'
            f'<text x="{ox+w}" y="{oy+18}" text-anchor="end" fill="{INK}">{xl}</text>'+
            (f'<text x="{ox-6}" y="{oy-h-6}" fill="{INK}">{yl}</text>' if len(yl)>1 else f'<text x="{ox-14}" y="{oy-h+10}" fill="{INK}">{yl}</text>'))
def fpp(ox,oy,rx,ry,col,lab,dash=False,ang=38):
    d=f'M{ox},{oy-ry} A{rx},{ry} 0 0 1 {ox+rx},{oy}'
    s=f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.4" {"stroke-dasharray=\'6 5\'" if dash else ""}/>'
    a=math.radians(ang); x=ox+rx*math.sin(a); y=oy-ry*math.cos(a)
    s+=f'<text x="{x+8}" y="{y-6}" fill="{col}" font-weight="700">{lab}</text>'
    return s
def yon(ox,oy,rx,ry,x): return oy-ry*math.sqrt(max(0,1-((x-ox)/rx)**2))
S={}
# 2.4 pivote por mejora tecnológica en vestidos
ox,oy=48,228; svg=head(380,262,"FPP que se desplaza hacia el exterior por el lado de los vestidos")+axes(ox,oy,310,200,"Vestidos","Alimentos")
svg+=fpp(ox,oy,180,165,INK,"FPP1",ang=62)+fpp(ox,oy,285,165,BLUE,"FPP2",ang=38)
x=ox+110; y1=yon(ox,oy,180,165,x); y2=yon(ox,oy,285,165,x)
svg+=f'<path d="M{x},{oy} V{y2}" stroke="{GR}" stroke-dasharray="4 4"/><path d="M{ox},{y1} H{x}" stroke="{GR}" stroke-dasharray="4 4"/><path d="M{ox},{y2} H{x}" stroke="{GR}" stroke-dasharray="4 4"/>'
svg+=f'<circle cx="{x}" cy="{y1}" r="4.5" fill="{INK}"/><circle cx="{x}" cy="{y2}" r="4.5" fill="{RED}"/><text x="{x+8}" y="{y1+14}" fill="{INK}">A</text><text x="{x+8}" y="{y2-6}" fill="{RED}" font-weight="700">B</text>'
svg+=f'<text x="{ox-8}" y="{y1+4}" text-anchor="end" fill="{INK}">a1</text><text x="{ox-8}" y="{y2+4}" text-anchor="end" fill="{RED}">a2</text><text x="{x}" y="{oy+18}" text-anchor="middle" fill="{INK}">v1</text>'
svg+=f'<path d="M{ox+188},{oy-14} h82" stroke="{BLUE}" stroke-width="1.6" marker-end="url(#ar)"/><defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="{BLUE}"/></marker></defs>'
S["fpp-pivote"]=svg+'</svg>'
# 2.5 cuatro paneles
def panel(px,py,kind,title):
    ox,oy=px+30,py+168; s=f'<text x="{px+4}" y="{py+14}" fill="{INK}" font-weight="700">{title}</text>'+axes(ox,oy,150,125,"X","Y")
    if kind=="in": s+=fpp(ox,oy,130,110,INK,"FPP1")+fpp(ox,oy,90,76,BLUE,"FPP2")
    if kind=="piv": s+=fpp(ox,oy,95,110,INK,"FPP1",ang=62)+fpp(ox,oy,140,110,BLUE,"FPP2",ang=30)
    if kind=="out": s+=fpp(ox,oy,90,76,INK,"FPP1")+fpp(ox,oy,135,114,BLUE,"FPP2")
    if kind=="dent":
        s+=fpp(ox,oy,130,110,INK,"FPP")
        x0,y0=ox+55,oy-48; x1=ox+130*math.sin(math.radians(46)); y1=oy-110*math.cos(math.radians(46))
        s+=f'<circle cx="{x0}" cy="{y0}" r="4.5" fill="{RED}"/><text x="{x0-14}" y="{y0+16}" fill="{RED}" font-weight="700">H</text><path d="M{x0+4},{y0-4} L{x1-6},{y1+6}" stroke="{RED}" stroke-width="1.6" marker-end="url(#ar2)"/><circle cx="{x1}" cy="{y1}" r="4.5" fill="{INK}"/><text x="{x1+6}" y="{y1+4}" fill="{INK}">C</text>'
    return s
svg=head(430,400,"Cuatro desplazamientos de la FPP")+f'<defs><marker id="ar2" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="{RED}"/></marker></defs>'
svg+=panel(0,0,"in","a) Menos recursos")+panel(220,0,"piv","b) Mejora en el bien X")+panel(0,200,"out","c) y e) Hacia afuera")+panel(220,200,"dent","d) Recursos desocupados")
S["fpp-casos"]=svg+'</svg>'
json.dump(S,open(OUT,'w'),ensure_ascii=False)
print({k:len(v) for k,v in S.items()})
# ---------- oferta y demanda ----------
def line(x1,y1,x2,y2,col,w=2.4,dash=False): return f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{col}" stroke-width="{w}" fill="none" {"stroke-dasharray=\'6 5\'" if dash else ""}/>'
def lab(x,y,t,col=INK,anchor="start",bold=True): return f'<text x="{x}" y="{y}" fill="{col}" text-anchor="{anchor}" {"font-weight=\'700\'" if bold else ""}>{t}</text>'
def inter(L1,L2):
    (x1,y1,x2,y2),(x3,y3,x4,y4)=L1,L2
    d=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4); t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/d
    return x1+t*(x2-x1), y1+t*(y2-y1)
def eqpt(ox,oy,p,name,pl,ql,col=INK):
    x,y=p
    return (f'<path d="M{ox},{y:.1f} H{x:.1f} V{oy}" stroke="{GR}" stroke-dasharray="4 4" fill="none"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{col}"/>'+lab(x+7,y-7,name,col)+lab(ox-7,y+4,pl,col,"end",False)+lab(x,oy+17,ql,col,"middle",False))
def sdpanel(px,py,title,curves,pts,arrows=[],W=190,H=150):
    ox,oy=px+34,py+24+H
    s=(lab(px+4,py+14,title) if title else '')+f'<path d="M{ox},{oy-H} V{oy} H{ox+W}" fill="none" stroke="{INK}" stroke-width="1.5"/>'+lab(ox-10,oy-H+10,"P",INK,"end",False)+lab(ox+W,oy+17,"Q",INK,"end",False)
    L={}
    for name,(x1,y1,x2,y2),col,dash in curves:
        a=(ox+x1,oy-y1,ox+x2,oy-y2); L[name]=a; s+=line(*a,col,dash=dash)+lab(a[2]+4,a[3]+(4 if y2<y1 else 0),name,col)
    for (c1,c2,n,pl,ql,col) in pts: s+=eqpt(ox,oy,inter(L[c1],L[c2]),n,pl,ql,col)
    for (x1,y1,x2,y2,col) in arrows: s+=f'<path d="M{ox+x1},{oy-y1} L{ox+x2},{oy-y2}" stroke="{col}" stroke-width="1.8" marker-end="url(#ab)"/>'
    return s
DEFS=f'<defs><marker id="ab" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="{BLUE}"/></marker></defs>'
D1=(10,140,130,20); O1=(40,20,170,140)
def sh(c,dx): return (c[0]+dx,c[1],c[2]+dx,c[3])
# movimiento vs desplazamiento
svg=head(490,230,"Movimiento a lo largo de la demanda y desplazamiento de la demanda")+DEFS
svg+=sdpanel(0,0,"Movimiento a lo largo",[("D",D1,INK,False)],[],[])
# points along D1 manual
ox,oy=34,174
for (t,nm,pl,ql) in [(0.3,"A","P1","Q1"),(0.65,"B","P2","Q2")]:
    x=ox+10+t*120; y=oy-(140-t*120); svg+=eqpt(ox,oy,(x,y),nm,pl,ql)
svg+=f'<path d="M{ox+10+0.3*120+10},{oy-(140-0.3*120)+12} L{ox+10+0.65*120-8},{oy-(140-0.65*120)-4}" stroke="{BLUE}" stroke-width="1.8" marker-end="url(#ab)"/>'
svg+=sdpanel(245,0,"Desplazamiento",[("D1",D1,INK,False),("D2",sh(D1,50),BLUE,False)],[],[(80,80,122,80,BLUE)])
S["dem-mov-desp"]=svg+'</svg>'
# bien inferior: aumenta renta -> D a la izquierda
svg=head(300,230,"Aumento de la renta en un bien inferior: la demanda se desplaza a la izquierda")+DEFS
svg+=sdpanel(20,0,"",[("O",O1,INK,False),("D1",sh(D1,45),INK,False),("D2",sh(D1,0),BLUE,False)],[("O","D1","E1","P1","Q1",INK),("O","D2","E2","P2","Q2",RED)],[(150,40,118,40,BLUE)])
S["eq-inferior"]=svg+'</svg>'
# materia prima: oferta a la izquierda
svg=head(300,230,"Suba de la materia prima: la oferta se desplaza a la izquierda")+DEFS
svg+=sdpanel(20,0,"",[("D",sh(D1,20),INK,False),("O1",sh(O1,15),INK,False),("O2",sh(O1,-30),BLUE,False)],[("D","O1","E1","P1","Q1",INK),("D","O2","E2","P2","Q2",RED)],[(165,128,132,128,BLUE)])
S["eq-oferta-izq"]=svg+'</svg>'
# cuatro casos de demanda (3.5)
svg=head(490,440,"Cuatro cambios en la demanda")+DEFS
svg+=sdpanel(0,0,"a) Sube la renta (normal)",[("D1",D1,INK,False),("D2",sh(D1,45),BLUE,False)],[],[(70,80,108,80,BLUE)])
svg+=sdpanel(245,0,"b) Sube el precio del bien",[("D",D1,INK,False)],[],[])
ox,oy=245+34,174
for (t,nm,pl,ql) in [(0.65,"A","P1","Q1"),(0.3,"B","P2","Q2")]:
    x=ox+10+t*120; y=oy-(140-t*120); svg+=eqpt(ox,oy,(x,y),nm,pl,ql)
svg+=f'<path d="M{ox+10+0.65*120-10},{oy-(140-0.65*120)-8} L{ox+10+0.3*120+10},{oy-(140-0.3*120)+4}" stroke="{BLUE}" stroke-width="1.8" marker-end="url(#ab)"/>'
svg+=sdpanel(0,220,"c) Baja el complementario",[("D1",D1,INK,False),("D2",sh(D1,45),BLUE,False)],[],[(70,80,108,80,BLUE)])
svg+=sdpanel(245,220,"d) Sube el sustitutivo",[("D1",D1,INK,False),("D2",sh(D1,45),BLUE,False)],[],[(70,80,108,80,BLUE)])
S["dem-casos"]=svg+'</svg>'
json.dump(S,open(OUT,'w'),ensure_ascii=False)
# precio maximo superior al equilibrio
svg=head(320,240,"Precio máximo fijado por encima del precio de equilibrio: no tiene efecto")+DEFS
svg+=sdpanel(20,0,"",[("D",D1,INK,False),("O",O1,INK,False)],[("D","O","E","Pe","Qe",INK)],[])
ox,oy=54,174
svg+=f'<path d="M{ox},{oy-118} H{ox+190}" stroke="{RED}" stroke-width="2" stroke-dasharray="7 5"/>'+lab(ox-7,oy-114,"Pmáx",RED,"end",True)+lab(ox+186,oy-124,"Precio máximo",RED,"end",False)
S["pmax-superior"]=svg+'</svg>'
json.dump(S,open(OUT,'w'),ensure_ascii=False)
# ---------- PIB: lo que mide y lo que no ----------
def box(x,y,w,h,title,items,col,fill):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{col}" stroke-width="1.5"/>'+lab(x+12,y+22,title,col)
    for i,t in enumerate(items): s+=f'<text x="{x+12}" y="{y+46+i*20}" fill="{INK}">• {t}</text>'
    return s
svg=head(480,250,"Qué suma el PIB y qué queda afuera")
svg+=box(4,4,228,240,"Lo que suma el PIB",["Bienes y servicios finales","A precios de mercado","Producidos dentro del país","En un período (un año)","Incluye empresas extranjeras"],BLUE,"#eef2ff")
svg+=box(248,4,228,240,"Lo que queda afuera",["Economía sumergida","Autoconsumo","Trabajo doméstico","Trabajo voluntario","Actividades ilegales","Bienes intermedios","Bienes de segunda mano","Compras de bonos y acciones"],RED,"#fff1f0")
S["pib-mide"]=svg+'</svg>'
# ---------- IDH ----------
svg=head(480,250,"Las tres dimensiones del IDH y sus rangos")
for i,(t,a,b) in enumerate([("Salud","Esperanza de vida","al nacer"),("Educación","Alfabetización y","nivel de estudios"),("Nivel de vida","PIB per cápita","ajustado por precios")]):
    x=4+i*160
    svg+=f'<rect x="{x}" y="4" width="152" height="84" rx="8" fill="#eef2ff" stroke="{BLUE}" stroke-width="1.5"/>'+lab(x+10,26,t,BLUE)+f'<text x="{x+10}" y="50" fill="{INK}">{a}</text><text x="{x+10}" y="68" fill="{INK}">{b}</text>'
    svg+=f'<path d="M{x+76},88 V118" stroke="{INK}" stroke-width="1.5" marker-end="url(#ak)"/>'
svg+=f'<defs><marker id="ak" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="{INK}"/></marker></defs>'
svg+=lab(240,140,"IDH, entre 0 y 1",INK,"middle")
x0,x1=20,460; y=170
for a,b,c,t in [(0,0.5,"#f6c6c0","Bajo: menor a 0,50"),(0.5,0.8,"#f9e3a8","Medio: 0,50 a 0,80"),(0.8,1,"#c6e6c6","Alto: más de 0,80")]:
    xa=x0+a*(x1-x0); xb=x0+b*(x1-x0)
    svg+=f'<rect x="{xa:.0f}" y="{y}" width="{xb-xa:.0f}" height="26" fill="{c}" stroke="#fff"/>'+f'<text x="{(xa+xb)/2:.0f}" y="{y+46+(18 if b==1 else 0)}" text-anchor="middle" fill="{INK}">{t}</text>'
for v in [0,0.5,0.8,1]:
    xv=x0+v*(x1-x0); svg+=f'<text x="{xv:.0f}" y="{y-6}" text-anchor="middle" fill="{GR}">{str(v).replace(".",",")}</text>'
S["idh"]=svg+'</svg>'
json.dump(S,open(OUT,'w'),ensure_ascii=False)
# ---------- balanza de pagos ----------
svg=head(480,240,"Estructura de la balanza de pagos")
svg+=f'<rect x="150" y="4" width="180" height="34" rx="8" fill="{BLUE}"/>'+f'<text x="240" y="26" text-anchor="middle" fill="#fff" font-weight="700">Balanza de pagos</text>'
cols=[("Cuenta corriente",["Bienes","Servicios","Ingreso primario","Ingreso secundario"]),("Cuenta capital",["Transferencias","   de capital","Activos no","   producidos"]),("Cuenta financiera",["Inversión directa","Inversión de cartera","Otra inversión","Activos de reserva"])]
for i,(t,items) in enumerate(cols):
    x=4+i*160; svg+=f'<path d="M240,38 L{x+76},62" stroke="{GR}" stroke-width="1.4"/>'
    svg+=f'<rect x="{x}" y="62" width="152" height="140" rx="8" fill="#eef2ff" stroke="{BLUE}" stroke-width="1.5"/>'+lab(x+10,84,t,BLUE)
    for j,it in enumerate(items): svg+=f'<text x="{x+10}" y="{108+j*20}" fill="{INK}">{("" if it.startswith(" ") else "• ")+it.strip()}</text>'
svg+=f'<text x="240" y="226" text-anchor="middle" fill="{GR}">+ Errores y omisiones netos (ajuste estadístico)</text>'
S["balanza"]=svg+'</svg>'
json.dump(S,open(OUT,'w'),ensure_ascii=False)

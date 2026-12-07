import sys, json, math
import os
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(HERE,'..','src','parts','redraw.json')
sys.path.insert(0,HERE)
from plot import *
R={}
# ---------- modelo de costos de la empresa (Temas 6 y 7) ----------
CF=40
CMg=lambda q: q*q-8*q+20
CVMe=lambda q: q*q/3-4*q+20 if q>0.05 else None
CTMe=lambda q: (q*q/3-4*q+20+CF/q) if q>0.4 else None
CFMe=lambda q: CF/q if q>0.4 else None
qN=7.17; pN=CTMe(qN)          # punto de nivelación ~14
qC=6.0; pC=CVMe(6)             # punto de cierre = 8
qof=lambda p: 4+math.sqrt(p-4) # oferta: tramo creciente del CMg
def costs(p,col_cmg=INK,col_ct=INK,col_cv=INK,labels=("CMg","CTMe","CVMe"),xmax=10.2,lw=2.4):
    p.curve(CMg,2.3,xmax,col_cmg,lw).curve(CTMe,2.4,xmax,col_ct,lw).curve(CVMe,1.0,xmax,col_cv,lw)
    if labels[0]: p.text(qof(min(p.yr[1]-1,CMg(xmax))),min(p.yr[1]-1,CMg(xmax)),labels[0],col_cmg,6,4,bold=True)
    if labels[1]: p.text(xmax,CTMe(xmax),labels[1],col_ct,6,4,bold=True)
    if labels[2]: p.text(xmax,CVMe(xmax),labels[2],col_cv,6,4,bold=True)
    return p

# T7-s15: beneficio positivo, nulo y negativo
p=P(150,40,300,220,(0,11),(0,26)).axes("X","P, CMg|CTMe, CVMe")
costs(p,BLUE,INK,GR,labels=("CMg","CTMe",""),xmax=9.9)
p.text(1.1,CVMe(1.1),"CVMe",GR,-4,-6,"start",True)
for (pp,lab,nm,col) in [(20,"P1","A",GRN),(pN,"P2","B",INK),(11,"P3","C",RED)]:
    q=qof(pp); p.proj(q,pp,None,lab); p.dot(q,pp,nm,col,-16,-8)
p.xtick(qof(11)-0.2,"X3").xtick(qN,"X2").xtick(qof(20)+0.15,"X1")
p.text(qN,pN,"Punto de nivelación",INK,10,22)
p.ptext(8,p.Y(20)+4,"Beneficio positivo",GRN).ptext(8,p.Y(pN)+4,"B° = 0",INK).ptext(8,p.Y(11)+4,"Beneficio negativo",RED)
R["t7-s15"]=(head(530,295,"Beneficio positivo con P1, nulo en el punto de nivelación con P2 y negativo con P3")+p.svg().replace(f'x="{p.X(0)-6:.1f}"',f'x="{p.X(0)-6:.1f}"')+'</svg>')

# T7-s16: ganancias totales
p=P(50,30,360,230,(0,11),(0,26)).axes("Q","Precio")
P0=20; q0=qof(P0); ct=CTMe(q0)
p.area([(0,ct),(q0,ct),(q0,P0),(0,P0)],"#f5d90a",0.55)
p.curve(CMg,2.3,10.2,RED).curve(CTMe,2.4,10.2,PUR).curve(CVMe,1,10.2,BRN)
p.hline(P0,0,10.4,BLUE,False,2.6).text(10.4,P0,"IM = P*",BLUE,6,4,bold=True)
p.vline(q0,0,P0).dot(q0,P0,None,RED).dot(q0,ct,None,PUR).ytick(P0,"P*").xtick(q0,"Q*").ytick(ct,"CMe")
p.text(qof(25),25,"CM",RED,8,4,bold=True).text(10.2,CTMe(10.2),"CMe",PUR,6,4,bold=True).text(10.2,CVMe(10.2),"CVMe",BRN,6,10,bold=True)
p.text(q0/2,(ct+P0)/2,"Ganancias totales",INK,0,5,"middle",True)
R["t7-s16"]=head(520,290,"Ganancias totales: el rectángulo entre el precio P* y el costo medio hasta Q*")+p.svg()+'</svg>'

# T7-s18: pérdidas totales y punto de cierre
p=P(50,30,360,230,(0,11),(0,26)).axes("Q","Precio")
P0=11; q0=qof(P0); ct=CTMe(q0)
p.area([(0,P0),(q0,P0),(q0,ct),(0,ct)],"#36c9e0",0.5)
p.curve(CMg,2.3,10.2,RED).curve(CTMe,2.4,10.2,PUR).curve(CVMe,1,10.2,BRN)
p.hline(P0,0,10.4,BLUE,False,2.6).text(10.4,P0,"IM = P*",BLUE,6,4,bold=True)
p.vline(q0,0,ct).dot(q0,ct,None,PUR).dot(q0,P0,None,RED).ytick(P0,"P*").xtick(q0,"Q*").ytick(ct,"CMe")
p.dot(qC,pC,None,GRN,r=5.5).arrow(7.6,4.2,qC+0.15,pC-0.4).text(7.7,3.4,"Punto de cierre",INK,0,0,"start",True)
p.text(qof(25),25,"CM",RED,8,4,bold=True).text(10.2,CTMe(10.2),"CMe",PUR,6,4,bold=True).text(10.2,CVMe(10.2),"CVMe",BRN,6,10,bold=True)
p.text(q0/2,(ct+P0)/2,"Pérdidas totales",INK,0,5,"middle",True)
R["t7-s18"]=head(520,290,"Pérdidas totales entre el costo medio y el precio, y punto de cierre en el mínimo del CVMe")+p.svg()+'</svg>'

# T7-s19: zonas de beneficios y pérdidas
p=P(96,40,276,230,(0,11),(0,26)).axes("X","P, CMg|CTMe, CVMe")
costs(p,INK,INK,GR,labels=("CMg","CTMe",""),xmax=9.6)
p.text(1.1,CVMe(1.1),"CVMe",GR,-4,-6,"start",True)
for (pp,nm,lab,txt,col) in [(20,"A","P1","Beneficio extraordinario",GRN),(pN,"B","P2","Beneficio normal o nulo",INK),(11,"C","P3","Pérdidas menores que CF",ORG),(pC,"D","P4","Pérdidas = CF (cierre)",RED)]:
    q=qof(pp); p.hline(pp,0,11,GR); p.ytick(pp,lab); p.dot(q,pp,nm,col,-16,-7); p.ptext(p.X(11)+8,p.Y(pp)+4,txt,col)
p.vline(qof(11),0,11).vline(qC,0,pC).xtick(qof(11)+0.1,"X3").xtick(qC-0.1,"X4")
R["t7-s19"]=head(565,305,"Zonas de beneficios y pérdidas según el precio: A beneficio extraordinario, B punto de nivelación, C pérdidas menores que el costo fijo, D punto de cierre")+p.svg()+'</svg>'

# T7-s20: curva de oferta = CMg sobre el mínimo del CVMe
p=P(92,40,320,230,(0,11),(0,26)).axes("X","P, CMg|CTMe, CVMe")
p.curve(CTMe,2.4,10.2,GR).curve(CVMe,1,10.2,GR).curve(CMg,2.5,qC,INK,1.6,True).curve(CMg,qC,qof(25.5),BLUE,4)
p.dot(qC,pC,None,BLUE).dot(qN,pN,None,INK)
p.text(10.2,CTMe(10.2),"CTMe",INK,6,4,bold=True).text(10.2,CVMe(10.2),"CVMe",INK,6,4,bold=True).text(qof(25),25,"CMg = oferta",BLUE,8,6,bold=True)
p.text(qC,pC,"Punto de cierre",INK,10,18).text(qN,pN,"Punto de nivelación",INK,-12,-12,"end")
R["t7-s20"]=head(520,305,"La curva de oferta de la empresa es el tramo del CMg por encima del mínimo del CVMe")+p.svg()+'</svg>'

# T7-s11: CMg como oferta
f=lambda x: 2+0.25*x*x
p=P(70,30,330,220,(0,10),(0,26)).axes("X","P|CMg")
p.curve(f,1,9.6,INK).text(9.1,f(9.1),"CMg = oferta de la empresa",INK,-8,-8,"end",True)
for x,nm,pl,xl in [(5,"A","P1","X1"),(7,"B","P2","X2")]: p.proj(x,f(x),xl,pl); p.dot(x,f(x),nm,BLUE,-16,-6)
R["t7-s11"]=head(460,285,"Curva de costo marginal como oferta: al precio P1 se produce X1 y al precio P2 se produce X2")+p.svg()+'</svg>'

# T7-s10: máximo beneficio (arriba CMg y precio, abajo beneficio)
P0=20
top=P(70,36,330,170,(0,10.5),(0,34)).axes("X","P|CMg")
top.curve(CMg,2.6,9.3,INK).hline(P0,0,10.5,BLUE,False,2.2).text(0.3,P0,"P = IMe = IMg = d",BLUE,0,-8,"start",True)
for x,lab in [(5,"X1"),(8,"X2"),(9.2,"X3")]: top.vline(x,0,max(P0,CMg(x)) if x!=8 else P0).xtick(x,lab)
top.dot(5,CMg(5),"CMg(X1)",INK,8,14).dot(8,P0,"A",RED,8,16).dot(9.2,CMg(9.2),"CMg(X3)",INK,-10,4,"end")
B=lambda q: P0*q-(CF+q**3/3-4*q*q+20*q)
bot=P(70,256,330,150,(0,10.5),(-45,55)).axes("X","Beneficio")
bot.hline(0,0,10.5,GR,False,1).curve(B,0,10.4,RED)
for x in (5,8,9.2): bot.vline(x,B(x),55).dot(x,B(x),None,INK if x!=8 else RED)
bot.text(8,B(8),"Beneficio máximo",RED,0,-10,"middle",True)
R["t7-s10"]=head(470,436,"Máximo beneficio: el precio corta al CMg creciente en A, que corresponde al máximo de la curva de beneficio en X2")+top.svg()+bot.svg()+'</svg>'

exec(open(os.path.join(HERE,'redraw6.py')).read())
exec(open(os.path.join(HERE,'redraw_rest.py')).read())
exec(open(os.path.join(HERE,'redraw_t1.py')).read())
json.dump(R,open(OUT,'w'),ensure_ascii=False)
print(list(R))

# ---------- Tema 2: FPP ----------
def fpp(rx,ry): return lambda x: ry*math.sqrt(max(0,1-(x/rx)**2)) if x<=rx else None
f=fpp(8,8)
p=P(80,34,330,220,(0,10),(0,10)).axes("Bienes de consumo","Bienes de|capital")
p.curve(f,0,8,BLUE,2.6,n=120); xa=4.2; ya=f(xa)
p.hline(ya,0,xa,GRN,False,1.6).vline(xa,0,ya,GRN,False,1.6).ytick(ya,"Ka",GRN).xtick(xa,"Ca",GRN)
p.dot(xa,ya,"A",INK,-4,-10).dot(7,6.2,"B",INK,8,-4).dot(5.4,4,"C",INK,8,14)
p.text(7.2,7.4,"Inalcanzable",GR,0,0,"start").text(2.4,2.6,"Ineficiente",GR,0,0,"start")
R["t2-s30"]=head(470,300,"FPP entre bienes de capital y de consumo: A sobre la curva, B fuera e inalcanzable, C dentro e ineficiente")+p.svg()+'</svg>'

p=P(80,34,330,230,(0,10),(0,10)).axes("Bienes de consumo","Bienes de|capital")
for rx,ry,col,lab in [(9.6,9.4,GRN,"R 2010"),(8.6,8.4,BLUE,"M 2010"),(7.4,7.2,RED,"P 2010"),(6,5.6,INK,"2000")]:
    g=fpp(rx,ry); p.curve(g,0,rx,col,2.6,n=120); p.text(0.15,ry,lab,col,4,-6,"start",True)
g=fpp(6,5.6)
for x,col,lab in [(2.2,GRN,"R"),(3.6,BLUE,"M"),(4.7,RED,"P")]: p.dot(x,g(x),lab,col,6,-6)
R["t2-s34"]=head(470,305,"Crecimiento: tres países comparten la FPP en 2000; el que más invierte en capital (R) expande más su frontera en 2010")+p.svg()+'</svg>'

# ---------- Tema 4: precios máximo y mínimo ----------
D=lambda q: 24-2*q; O=lambda q: 4+2*q
def sd(title_pr,pr,kind):
    p=P(70,34,330,220,(0,11),(0,26)).axes("Cantidad","Precio")
    p.curve(D,0.5,10.5,RED).curve(O,0,10.5,BLUE).text(10.5,D(10.5),"Demanda",RED,4,4,"start",True).text(10,O(10),"Oferta",BLUE,6,4,"start",True)
    p.dot(5,14,"E",INK,8,4).proj(5,14,"Qe","Pe")
    qo=(pr-4)/2; qd=(24-pr)/2
    p.hline(pr,0,11,ORG,False,2.2).ytick(pr,title_pr,ORG)
    if kind=="max":
        p.dot(qo,pr,None,BLUE).dot(qd,pr,None,RED).vline(qo,0,pr).vline(qd,0,pr).xtick(qo,"Qo").xtick(qd,"Qd")
        p.text((qo+qd)/2,pr,"Exceso de demanda (escasez)",INK,0,22,"middle",True)
    else:
        p.dot(qd,pr,None,RED).dot(qo,pr,None,BLUE).vline(qd,0,pr).vline(qo,0,pr).xtick(qd,"Qd").xtick(qo,"Qo")
        p.text((qo+qd)/2,pr,"Exceso de oferta (excedente)",INK,0,-10,"middle",True)
    return p.svg()
R["t4-s06"]=head(490,290,"Precio máximo por debajo del equilibrio: la cantidad ofrecida es menor que la demandada y hay escasez")+sd("Pmáx",9,"max")+'</svg>'
R["t4-s08"]=head(490,290,"Precio mínimo por encima del equilibrio: la cantidad ofrecida supera a la demandada y hay excedente")+sd("Pmín",19,"min")+'</svg>'
p=P(70,34,330,220,(0,11),(0,26)).axes("X","Px")
p.curve(D,0.5,10.5,INK).curve(O,0,10.5,INK).text(10.5,D(10.5),"D",INK,4,4,"start",True).text(10,O(10),"O",INK,6,4,"start",True)
p.dot(5,14,"E",INK,8,4).proj(5,14,"Xe","Pe")
for pr,lab,txt,dy in [(19,"P1","Excedente",-10),(9,"P2","Escasez",22)]:
    qo=(pr-4)/2; qd=(24-pr)/2; p.hline(pr,0,max(qo,qd)); p.ytick(pr,lab); p.dot(qo,pr,None,BLUE,r=4).dot(qd,pr,None,RED,r=4); p.vline(qo,0,pr); p.vline(qd,0,pr)
    p.text((qo+qd)/2,pr,txt,ORG if lab=="P1" else RED,0,dy,"middle",True)
for x,l in [(2.5,"X₁ᵈ  X₂ᵒ"),(7.5,"X₁ᵒ  X₂ᵈ")]: p.xtick(x,l)
R["t4-s09"]=head(490,290,"Con P1 por encima del equilibrio hay excedente; con P2 por debajo hay escasez")+p.svg()+'</svg>'

# ---------- Tema 5: elasticidad ----------
a=P(50,34,170,170,(0,10),(0,10)).axes("X","Px"); a.vline(5,0,9.4,INK,False,2.6).text(5,9.4,"D",INK,6,4,"start",True).text(5.4,6.5,"ηp = 0",INK,4,0,"start",True)
b=P(290,34,170,170,(0,10),(0,10)).axes("X","Px"); b.hline(5,0,9.6,INK,False,2.6).text(9.6,5,"D",INK,-4,-8,"end",True).text(5,6.8,"ηp = ∞",INK,0,0,"middle",True)
R["t5-s17"]=(head(500,250,"Casos extremos: demanda vertical con elasticidad cero y demanda horizontal con elasticidad infinita")+a.svg()+b.svg()
            +'<text x="135" y="242" text-anchor="middle" fill="#1b1f2a">(a) Perfectamente inelástica</text><text x="375" y="242" text-anchor="middle" fill="#1b1f2a">(b) Perfectamente elástica</text></svg>')
p=P(60,34,300,220,(0,10),(0,10)).axes("X","Px")
p.curve(lambda x: 8/x,0.85,9.8,INK,2.6).text(9.8,8/9.8,"D",INK,4,4,"start",True).text(4.2,5,"ηp = 1",INK,0,0,"start",True)
p.proj(2,4,"X1","P1").proj(4,2,"X2","P2").dot(2,4,None).dot(4,2,None)
R["t5-s21"]=head(430,290,"Demanda con forma de hipérbola equilátera: P por X es constante y la elasticidad es unitaria en todos los puntos")+p.svg()+'</svg>'
top=P(70,34,330,170,(0,9),(0,4.6)).axes("X","Px")
top.curve(lambda x:4-x/2,0,8,INK,2.6).dot(4,2,"M",INK,6,-8).proj(4,2,None,"P")
for x,t in [(0.05,"ηp = ∞"),(2,"ηp > 1"),(4,"ηp = 1"),(6,"ηp < 1"),(7.95,"ηp = 0")]: top.text(x,4-x/2,t,INK,8,-10 if x!=4 else -22,"start" if x<7 else "end",False)
top.vline(4,0,2).vline(8,0,0)
bot=P(70,256,330,150,(0,9),(0,9.5)).axes("X","Ingresos")
bot.curve(lambda x:4*x-x*x/2,0,8,BLUE,2.6).dot(4,8,"IT máximo",BLUE,8,-6).vline(4,0,8)
bot.text(1.6,4*1.6-1.28,"Tramo elástico",GRN,-6,-8,"end",False).text(6.6,4*6.6-6.6**2/2,"Tramo inelástico",RED,8,-6,"start",False)
bot.xtick(4,"4").xtick(8,"8")
R["t5-s22"]=head(480,440,"La demanda rectilínea es elástica arriba y inelástica abajo, con elasticidad unitaria en el punto medio, donde el ingreso total es máximo")+top.svg()+bot.svg()+'</svg>'
a=P(60,34,170,170,(0,10),(0,10)).axes("Cantidad","Precio")
a.vline(5,0,9.4,INK,False,2.6).text(5,9.4,"S",INK,6,4,"start",True).hline(3.5,0,5).hline(7,0,5).ytick(3.5,"P1").ytick(7,"P2").arrow(2,3.9,2,6.6,INK)
b=P(300,34,170,170,(0,10),(0,10)).axes("Cantidad","Precio"); b.hline(5,0,9.6,INK,False,2.6).text(9.6,5,"S",INK,-4,-8,"end",True)
R["t5-s44"]=(head(510,250,"Oferta perfectamente inelástica, vertical, y oferta perfectamente elástica, horizontal")+a.svg()+b.svg()
            +'<text x="145" y="244" text-anchor="middle" fill="#1b1f2a">(a) Perfectamente inelástica</text><text x="385" y="244" text-anchor="middle" fill="#1b1f2a">(b) Perfectamente elástica</text></svg>')

# ---------- Tema 12: Lorenz y Gini ----------
L=[(0,0),(20,4),(40,12),(60,22),(80,42),(100,100)]
p=P(70,34,270,250,(0,100),(0,100)).axes("","% ingreso")
p.area([(0,0)]+L[1:]+[(100,100)],"#f39c4a",0.55).area(L+[(100,0)],"#36c9e0",0.4)
p.poly([(0,0),(100,100)],GRN,2.4).poly(L,RED,2.6).poly([(0,0),(100,0),(100,100)],BLUE,2.6)
for x,y in L[1:-1]: p.dot(x,y,None,RED,r=3.5)
p.text(62,36,"A",INK,0,0,"middle",True,16).text(86,14,"B",INK,0,0,"middle",True,16)
for v in (20,40,60,80,100): p.xtick(v,str(v)); p.ytick(v,str(v))
p.ptext(p.X(50),p.Y(0)+34,"% población",INK,"middle")
p.ptext(p.X(30),p.Y(88),"Gini = A / (A + B)",INK,"middle",True)
leg=""
for i,(col,t) in enumerate([(GRN,"Línea de perfecta igualdad"),(RED,"Curva de Lorenz"),(BLUE,"Línea de total desigualdad")]):
    y=60+i*26; leg+=f'<path d="M360,{y} h26" stroke="{col}" stroke-width="3"/><text x="392" y="{y+4}" fill="{INK}">{t}</text>'
leg+=f'<rect x="360" y="{60+3*26-8}" width="26" height="14" fill="#f39c4a" fill-opacity=".55"/><text x="392" y="{60+3*26+4}" fill="{INK}">A: desigualdad</text>'
R["t12-s26"]=head(560,330,"Curva de Lorenz de los quintiles del ejemplo: el área A entre la igualdad y la curva sobre el total A más B es el Gini, 0,48")+p.svg()+leg+'</svg>'

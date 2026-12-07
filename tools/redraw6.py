# ---------- Tema 6: producción y costos ----------
PT=lambda L: -L**3+9*L*L
PMg=lambda L: -3*L*L+18*L
PMe=lambda L: -L*L+9*L if L>0 else None
# T6-s22: ley de rendimientos decrecientes
top=P(80,34,330,150,(0,7.4),(0,115)).axes("L (recurso variable)","Producto|total")
top.curve(PT,0,3,GRN).curve(PT,3,6,RED).curve(PT,6,7.3,BLUE).vline(3,0,PT(3)).vline(6,0,PT(6))
top.text(7.2,PT(7.2),"PT",INK,6,4,bold=True)
bot=P(80,236,330,150,(0,7.4),(-25,30)).axes("L (recurso variable)","Producto|marginal")
bot.hline(0,0,7.4,GR,False,1).curve(PMg,0,3,GRN).curve(PMg,3,6,RED).curve(PMg,6,7.3,BLUE).vline(3,PMg(3),30).vline(6,0,30)
bot.text(5.2,PMg(5.2),"PMg",RED,8,4,"start",True)
bot.text(1.5,PMg(1.5),"crecientes",GRN,0,-10,"middle",True).text(4.5,PMg(4.5),"decrecientes",RED,4,-12,"start",True).text(6.55,4,"negativos",BLUE,0,0,"middle",True)
R["t6-s22"]=head(470,420,"Ley de rendimientos decrecientes: el producto total crece cada vez más lento desde L=3 y el producto marginal baja hasta hacerse negativo")+top.svg()+bot.svg()+'</svg>'

# T6-s23: producto total, medio y marginal con A, B y C
top=P(80,34,330,170,(0,7.4),(0,118)).axes("L","Producto|total")
top.curve(PT,0,7.2,INK).text(7.2,PT(7.2),"PT",INK,6,4,"start",True)
top.poly([(0,0),(5.6,PMe(4.5)*5.6)],GR,1.4,True)
top.dot(3,PT(3),"A",INK,-16,-4).dot(4.5,PT(4.5),"B",INK,-16,-6).dot(6,PT(6),"C",INK,-4,-10,"end")
for L in (3,4.5,6): top.vline(L,0,PT(L))
top.xtick(3,"L1").xtick(4.5,"L2").xtick(6,"L3")
bot=P(80,256,330,170,(0,7.4),(-18,30)).axes("L","PMe, PMg")
bot.hline(0,0,7.4,GR,False,1).curve(PMe,0.05,7.2,ORG).curve(PMg,0,6.75,RED)
for L in (3,4.5,6): bot.vline(L,-18,30)
bot.dot(3,PMg(3),"A",RED,6,-8).dot(4.5,PMe(4.5),"B",INK,-16,-6).dot(6,0,"C",INK,8,-6)
bot.text(7.1,PMe(7.1),"PMe",ORG,4,-6,"start",True).text(6.6,PMg(6.6),"PMg",RED,-8,4,"end",True)
bot.text(4.5,PMe(4.5),"Óptimo técnico",INK,8,-22,"start",True).text(6,0,"Máximo técnico",INK,8,16,"start",True)
bot.xtick(3,"L1").xtick(4.5,"L2").xtick(6,"L3")
R["t6-s23"]=head(470,460,"Producto total, medio y marginal: A inflexión, B óptimo técnico donde PMg corta al PMe en su máximo, C máximo técnico donde PMg es cero")+top.svg()+bot.svg()+'</svg>'

# T6-s30: curvas de costos de corto plazo
p=P(92,34,320,230,(0,11),(0,26)).axes("Q","Costos|por unidad")
p.curve(CFMe,1.7,10.2,GRN).curve(CVMe,1,10.2,RED).curve(CTMe,2.4,10.2,BLUE).curve(CMg,2.3,qof(25.5),PUR)
p.dot(qC,pC,None,PUR).dot(qN,pN,None,PUR)
p.text(10.2,CTMe(10.2),"CTMe",BLUE,6,4,bold=True).text(10.2,CVMe(10.2),"CVMe",RED,6,4,bold=True).text(10.2,CFMe(10.2),"CFMe",GRN,6,4,bold=True).text(qof(25),25,"CMg",PUR,8,4,bold=True)
p.text(qC,pC,"mín. CVMe",INK,0,22,"middle").text(qN,pN,"mín. CTMe",INK,-8,-16,"end")
R["t6-s30"]=head(500,300,"Curvas de costo de corto plazo: el CMg corta al CVMe y al CTMe en sus mínimos y el CFMe baja siempre")+p.svg()+'</svg>'

# T6-s34: PMg y CMg en espejo
top=P(70,34,330,130,(0,7.4),(0,30)).axes("L","PMg")
top.curve(PMg,0.15,6.6,RED,3).vline(3,0,30).dot(3,PMg(3),"máximo",RED,8,-6)
bot=P(70,214,330,130,(0,11),(0,26)).axes("Q","CMg")
bot.curve(CMg,1.6,qof(25),BLUE,3).vline(4,0,26).dot(4,4,"mínimo",BLUE,8,14)
R["t6-s34"]=head(460,370,"Relación inversa: cuando el producto marginal llega a su máximo, el costo marginal llega a su mínimo")+top.svg()+bot.svg()+'</svg>'

# T6-s36: cuatro paneles productividad-costos
def pan(px,py,kind):
    if kind=="cm":
        p=P(px,py,170,110,(0,11),(0,26)).axes("Q","CMg")
        p.curve(CMg,1.6,qof(25),RED).vline(4,0,26).dot(4,4,"mín",RED,6,14)
    if kind=="cvme":
        p=P(px,py,170,110,(0,11),(0,26)).axes("Q","CMg, CVMe")
        p.curve(CMg,1.6,qof(25),RED).curve(CVMe,1,10.6,BLUE).vline(6,0,26).dot(6,8,"mín",BLUE,6,16)
        p.text(10.6,CVMe(10.6),"CVMe",BLUE,-2,-8,"end",True)
    if kind=="pmg":
        p=P(px,py,170,110,(0,7.4),(0,30)).axes("L","PMg")
        p.curve(PMg,0.15,6.4,GRN).vline(3,0,30).dot(3,27,"máx",GRN,6,-4)
    if kind=="pme":
        p=P(px,py,170,110,(0,7.4),(0,30)).axes("L","PMg, PMe")
        p.curve(PMg,0.15,6.4,GRN).curve(PMe,0.1,7.2,BLUE).vline(4.5,0,30).dot(4.5,PMe(4.5),"máx",BLUE,6,-6)
        p.text(7.2,PMe(7.2),"PMe",BLUE,-2,-8,"end",True)
    return p.svg()
R["t6-s36"]=(head(500,340,"El mínimo del CMg corresponde al máximo del PMg, y el mínimo del CVMe al máximo del PMe, donde se cortan las curvas")
            +pan(54,34,"cm")+pan(300,34,"cvme")+pan(54,206,"pmg")+pan(300,206,"pme")+'</svg>')

# T6-s37: cambio tecnológico, costos y oferta
pm2=lambda L: PMg(L)*1.35
cm2=lambda q: CMg(q*1.25)*0.85+1
A=P(54,206,170,110,(0,7.4),(0,40)).axes("L","PMg")
A.curve(PMg,0.15,6.4,GRN).curve(pm2,0.15,6.3,ORG).arrow(3,PMg(3)+3,3,pm2(3)-2,GR,"g").text(5.8,pm2(5.8),"PMg*",ORG,2,-6,"start",True).text(6.2,PMg(6.2),"PMg",GRN,4,4,"start",True)
B=P(54,34,170,110,(0,11),(0,26)).axes("Q","CMg")
B.curve(CMg,1.6,qof(25),RED).curve(lambda q: CMg(q/1.2)-1.2,2.0,10.4,ORG).arrow(6.7,CMg(6.7)-1,6.7,CMg(6.7/1.2)+0.5,GR,"g")
B.text(qof(24),24,"CMg",RED,-8,0,"end",True).text(10.3,CMg(10.3/1.2)-1.2,"CMg*",ORG,4,10,"start",True)
C=P(300,34,170,110,(0,11),(0,26)).axes("Q","P")
C.curve(lambda q: 4+(q-1.5)*2.4,2,9,RED).curve(lambda q: 4+(q-3.5)*2.4,4,10.4,ORG).arrow(5,4+(5-1.5)*2.4,6.4,4+(5-1.5)*2.4,GR,"g")
C.text(9,4+(9-1.5)*2.4,"Oferta",RED,-4,-8,"end",True).text(8.5,4+(8.5-3.5)*2.4,"Oferta*",ORG,6,14,"start",True)
leg=('<text x="300" y="230" fill="#1b1f2a" font-weight="700">(1) Cambio tecnológico</text><text x="300" y="250" fill="#1b1f2a">Sube el producto marginal.</text>'
     '<text x="300" y="276" fill="#1b1f2a" font-weight="700">(2) Disminuyen los costos</text><text x="300" y="296" fill="#1b1f2a">Baja el costo marginal.</text>'
     '<text x="300" y="322" fill="#1b1f2a" font-weight="700">(3) Aumenta la oferta</text>')
R["t6-s37"]=head(500,345,"Un cambio tecnológico sube el producto marginal, baja el costo marginal y desplaza la oferta a la derecha")+A.svg()+B.svg()+C.svg()+leg+'</svg>'

import math
INK="#1b1f2a"; BLUE="#1d3fbf"; RED="#d0342c"; GRN="#1f8a4c"; PUR="#7a3aa6"; ORG="#e07b00"; BRN="#8a2a1c"; GR="#8a92a3"; CY="#1aa3c4"
HALO='paint-order="stroke" stroke="#fff" stroke-width="3.5" stroke-linejoin="round"'

def head(w,h,title):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{title}" style="width:100%;height:auto;display:block;'
            f'font-family:Schibsted Grotesk,system-ui,sans-serif;font-size:13px">'
            '<defs>'+''.join(f'<marker id="m{n}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="{c}"/></marker>' for n,c in [("k",INK),("b",BLUE),("r",RED),("g",GR)])+'</defs>')

class P:
    def __init__(s,px,py,w,h,xr,yr):
        s.px,s.py,s.w,s.h,s.xr,s.yr=px,py,w,h,xr,yr; s.o=[]
    def X(s,x): return s.px+(x-s.xr[0])/(s.xr[1]-s.xr[0])*s.w
    def Y(s,y): return s.py+s.h-(y-s.yr[0])/(s.yr[1]-s.yr[0])*s.h
    def axes(s,xl="",yl="",yl2=None,arrow=True):
        x0,y0=s.X(s.xr[0]),s.Y(s.yr[0]); m='marker-end="url(#mk)"' if arrow else ''
        s.o.append(f'<path d="M{x0:.1f},{y0:.1f} H{s.px+s.w+6:.1f}" stroke="{INK}" stroke-width="1.5" fill="none" {m}/>')
        s.o.append(f'<path d="M{x0:.1f},{y0:.1f} V{s.py-6:.1f}" stroke="{INK}" stroke-width="1.5" fill="none" {m}/>')
        if xl: s.o.append(f'<text x="{s.px+s.w+4:.1f}" y="{y0+17:.1f}" text-anchor="end" fill="{INK}">{xl}</text>')
        if yl:
            for i,l in enumerate(yl.split("|")): s.o.append(f'<text x="{x0-6:.1f}" y="{s.py-10+i*15:.1f}" text-anchor="end" fill="{INK}">{l}</text>')
        return s
    def curve(s,f,a,b,col=INK,w=2.4,dash=False,n=90):
        pts=[];segs=[]
        for i in range(n+1):
            x=a+(b-a)*i/n; y=f(x)
            if y is None or y<s.yr[0]-1e-9 or y>s.yr[1]+1e-9:
                if pts: segs.append(pts); pts=[]
                continue
            pts.append((s.X(x),s.Y(y)))
        if pts: segs.append(pts)
        for sg in segs:
            if len(sg)>1: s.o.append(f'<path d="M'+" L".join(f"{x:.1f},{y:.1f}" for x,y in sg)+f'" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" {"stroke-dasharray=\'6 5\'" if dash else ""}/>')
        return s
    def poly(s,pts,col=INK,w=2.4,dash=False,fill="none",op=1):
        d="M"+" L".join(f"{s.X(x):.1f},{s.Y(y):.1f}" for x,y in pts)
        if fill!="none": d+="Z"
        s.o.append(f'<path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{col}" stroke-width="{w}" {"stroke-dasharray=\'6 5\'" if dash else ""}/>')
        return s
    def area(s,pts,fill,op=0.45):
        s.o.append(f'<path d="M'+" L".join(f"{s.X(x):.1f},{s.Y(y):.1f}" for x,y in pts)+f'Z" fill="{fill}" fill-opacity="{op}" stroke="none"/>'); return s
    def hline(s,y,a=None,b=None,col=GR,dash=True,w=1.2):
        a=s.xr[0] if a is None else a; b=s.xr[1] if b is None else b
        s.o.append(f'<path d="M{s.X(a):.1f},{s.Y(y):.1f} H{s.X(b):.1f}" stroke="{col}" stroke-width="{w}" {"stroke-dasharray=\'4 4\'" if dash else ""}/>'); return s
    def vline(s,x,a=None,b=None,col=GR,dash=True,w=1.2):
        a=s.yr[0] if a is None else a; b=s.yr[1] if b is None else b
        s.o.append(f'<path d="M{s.X(x):.1f},{s.Y(a):.1f} V{s.Y(b):.1f}" stroke="{col}" stroke-width="{w}" {"stroke-dasharray=\'4 4\'" if dash else ""}/>'); return s
    def proj(s,x,y,xl=None,yl=None,col=GR,lc=INK):
        s.hline(y,s.xr[0],x,col); s.vline(x,s.yr[0],y,col)
        if yl: s.ytick(y,yl,lc)
        if xl: s.xtick(x,xl,lc)
        return s
    def ytick(s,y,t,col=INK): s.o.append(f'<text x="{s.X(s.xr[0])-6:.1f}" y="{s.Y(y)+4:.1f}" text-anchor="end" fill="{col}">{t}</text>'); return s
    def xtick(s,x,t,col=INK): s.o.append(f'<text x="{s.X(x):.1f}" y="{s.Y(s.yr[0])+17:.1f}" text-anchor="middle" fill="{col}">{t}</text>'); return s
    def dot(s,x,y,t=None,col=INK,dx=7,dy=-7,anchor="start",r=4.5,bold=True):
        s.o.append(f'<circle cx="{s.X(x):.1f}" cy="{s.Y(y):.1f}" r="{r}" fill="{col}"/>')
        if t: s.text(x,y,t,col,dx,dy,anchor,bold)
        return s
    def text(s,x,y,t,col=INK,dx=0,dy=0,anchor="start",bold=False,size=None):
        st=f'font-size="{size}"' if size else ''
        s.o.append(f'<text x="{s.X(x)+dx:.1f}" y="{s.Y(y)+dy:.1f}" text-anchor="{anchor}" fill="{col}" {"font-weight=\'700\'" if bold else ""} {st} {HALO}>{t}</text>'); return s
    def ptext(s,x,y,t,col=INK,anchor="start",bold=False):
        s.o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{col}" {"font-weight=\'700\'" if bold else ""} {HALO}>{t}</text>'); return s
    def arrow(s,x1,y1,x2,y2,col=INK,m="k",w=1.6):
        s.o.append(f'<path d="M{s.X(x1):.1f},{s.Y(y1):.1f} L{s.X(x2):.1f},{s.Y(y2):.1f}" stroke="{col}" stroke-width="{w}" marker-end="url(#m{m})"/>'); return s
    def title(s,t,col=INK): s.o.append(f'<text x="{s.px-30:.1f}" y="{s.py-24:.1f}" fill="{col}" font-weight="700">{t}</text>'); return s
    def svg(s): return "".join(s.o)

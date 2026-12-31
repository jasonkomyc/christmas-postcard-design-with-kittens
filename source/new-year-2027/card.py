import sys
fmt=sys.argv[1]
L={'land':(1875,1275,'bg_land.jpg'),'45':(1080,1350,'bg_45.jpg'),'916':(1080,1920,'bg_916.jpg')}
w,h,bg=L[fmt]
H1="Happy New Year 2027"
MSG="Giving hope to a new generation that<br>tomorrow will be better than yesterday"
T1="“We do Everything for Students… except Study!” <b>~ MalaysianYouthCommunity</b>"
T2="“Real Vibes, Real Stories, Real Youth” <b>~ YouthSocial.Asia</b>"
# land coordinates are on the 1875x1275 bleed page (trim starts at 37.5)
C={
'land':dict(al='left',x=148,h1=(86,112),msg=(42,56,268),logos=(412,62,37,34),tag=(29,41,500)),
'45': dict(al='center',x=540,h1=(84,56),msg=(40,52,192),logos=(326,58,35,32),tag=(27,38,408)),
'916':dict(al='center',x=540,h1=(86,262),msg=(41,54,400),logos=(542,60,36,33),tag=(27,38,628)),
}[fmt]
def pos(top): return f"left:{C['x']}px;top:{top}px;text-align:{C['al']};"+("transform:translateX(-50%);" if C['al']=='center' else "")
o=[f'<!doctype html><meta charset=utf-8><title>MYC.my and YouthSocial.Asia New Year 2027 card</title><link rel=stylesheet href=base.css><style>body{{width:{w}px;height:{h}px}}</style><div class=card style="width:{w}px;height:{h}px"><img class=bg src={bg} alt="">']
s,t=C['h1']; o.append(f'<div class="t h" style="{pos(t)}font-size:{s}px">{H1}</div>')
s,lh,t=C['msg']; o.append(f'<div class="t msg" style="{pos(t)}font-size:{s}px;line-height:{lh}px">{MSG}</div>')
t,m,y,f=C['logos']
o.append(f'<div class=logos style="{pos(t)}"><img src=../assets/myc_blue.png style="height:{m}px;margin-top:{m*.28:.0f}px"><span style="font-size:{f}px;margin:0 {f*.6:.0f}px">&amp;</span><img src=../assets/ys_horizontal.png style="height:{y}px"></div>')
s,lh,t=C['tag']; o.append(f'<div class="t tag" style="{pos(t)}font-size:{s}px;line-height:{lh}px">{T1}<br>{T2}</div>')
o.append('</div>')
open(f'card_{fmt}.html','w').write('\n'.join(o))

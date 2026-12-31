import sys
fmt=sys.argv[1]
L={
'land':(1875,1275,'bg_land.jpg'),'45':(1080,1350,'bg_45.jpg'),'916':(1080,1920,'bg_916.jpg')}
w,h,bg=L[fmt]
story="One last fish biscuit. Two best friends.<br>So, of course, they shared it."
theme="A gentle reminder: ’tis the season<br>of giving, from the heart."
greet="Love, care and a season of<br>new opportunities for giving in 2027"
if fmt=='45': greet=greet.replace('<br>',' ')
C={
#        h1size h1top  h2size h2top  story(size,top) theme  greet sign(top,myc h, ys h, font)
'land':dict(al='left',x=130,h1=(108,160),h2=(84,294),story=(36,430,52),theme=(46,572,62),greet=(36,730,52),sign=(876,64,37,34)),
'45': dict(al='center',x=540,h1=(94,92),h2=(67,196),story=(31,282,42),theme=(39,382,49),greet=(31,498,42),sign=(558,54,34,30)),
'916':dict(al='center',x=540,h1=(104,264),h2=(78,388),story=(35,496,49),theme=(44,612,57),greet=(35,746,49),sign=(862,62,38,33)),
}[fmt]
def pos(top): return f"left:{C['x']}px;top:{top}px;text-align:{C['al']};"+("transform:translateX(-50%);" if C['al']=='center' else "")
o=[f'<!doctype html><meta charset=utf-8><title>MYC.my and YouthSocial.Asia Christmas postcard, version 2</title><link rel=stylesheet href=base.css><style>body{{width:{w}px;height:{h}px}}</style><div class=card style="width:{w}px;height:{h}px"><img class=bg src={bg} alt="">']
o.append(f'<div class="t h" style="{pos(C["h1"][1])}font-size:{C["h1"][0]}px">Merry Christmas</div>')
o.append(f'<div class="t h" style="{pos(C["h2"][1])}font-size:{C["h2"][0]}px">&amp; Happy New Year</div>')
for k,txt in(('story',story),('theme',theme),('greet',greet)):
    s,t,lh=C[k]; o.append(f'<div class="t {k}" style="{pos(t)}font-size:{s}px;line-height:{lh}px">{txt}</div>')
t,m,y,f=C['sign']
inline=C['al']=='center'
inner=f'<div style="display:flex;align-items:center;white-space:nowrap;width:max-content"><span style="font-size:{f}px;margin-right:{f*.6:.0f}px">from Team</span><img src=../assets/myc_blue.png style="height:{m}px;margin-top:{m*.28:.0f}px"><span style="font-size:{f}px;margin:0 {f*.55:.0f}px">&amp;</span><img src=../assets/ys_horizontal.png style="height:{y}px"></div>' if inline else f'<div style="font-size:{f}px;line-height:1.2;margin-bottom:{f*.5:.0f}px">from Team</div><div style="display:flex;align-items:center;justify-content:{"center" if C["al"]=="center" else "flex-start"}"><img src=../assets/myc_blue.png style="height:{m}px;margin-top:{m*.2:.0f}px"><span style="font-size:{f}px;margin:0 {f*.7:.0f}px">&amp;</span><img src=../assets/ys_horizontal.png style="height:{y}px"></div>'
o.append(f'<div class=sign style="display:block;{pos(t)}">{inner}</div></div>')
open(f'card_{fmt}.html','w').write('\n'.join(o))

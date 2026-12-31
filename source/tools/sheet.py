import sys
from PIL import Image
out=sys.argv[1];h=int(sys.argv[2]);ims=[]
for f in sys.argv[3:]:
    i=Image.open(f).convert('RGB');print(f,i.size);ims.append(i.resize((round(i.width*h/i.height),h),Image.LANCZOS))
o=Image.new('RGB',(sum(i.width for i in ims)+10*len(ims),h),'grey');x=0
for i in ims:o.paste(i,(x,0));x+=i.width+10
o.save(out,quality=90)

import sys,glob,re
from PIL import Image
d=sys.argv[1]
for part in ['p1','p2','bonus']:
    fs=sorted(glob.glob(f'{d}/{part}-*.png'),key=lambda x:int(re.findall(r'-(\d+)\.png',x)[0]))
    if not fs: continue
    ims=[Image.open(f).resize((432,540)) for f in fs]
    cols=4; rows=(len(ims)+cols-1)//cols
    c=Image.new('RGB',(cols*452+20,rows*560+20),'white')
    for i,im in enumerate(ims): c.paste(im,(20+(i%cols)*452,20+(i//cols)*560))
    c.save(f'{d}/planche-{part}.png')

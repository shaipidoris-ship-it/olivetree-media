import sys, importlib
from PIL import Image
mod, fn = sys.argv[1], sys.argv[2]; ts = [float(x) for x in sys.argv[3:]]
S = getattr(importlib.import_module(mod), fn)()
ims = []
for i, t in enumerate(ts):
    s = S.render(t); p = '/tmp/claude-0/-home-claude-olivetree-media/4abc5b1e-c794-5e9c-b0e4-826e7b9ba328/scratchpad/st_%s_%d.png' % (fn, i); s.write_to_png(p); ims.append(Image.open(p).convert('RGB').resize((640, 360)))
cols = 3; rows = (len(ims)+cols-1)//cols
c = Image.new('RGB', (640*cols, 360*rows))
for i, im in enumerate(ims): c.paste(im, ((i % cols)*640, (i//cols)*360))
c.save('/tmp/claude-0/-home-claude-olivetree-media/4abc5b1e-c794-5e9c-b0e4-826e7b9ba328/scratchpad/cs_%s.png' % fn); print('ok', fn)

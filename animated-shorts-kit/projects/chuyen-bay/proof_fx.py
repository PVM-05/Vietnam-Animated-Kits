from post import *
out=Path("Review-FX");out.mkdir(exist_ok=True)
for f in map(int,sys.argv[1:]):
 im=typography(art(f),f,False)
 assert im.std()>12
 Image.fromarray(im).save(out/f"{f:04}.png")
 print(f,flush=True)

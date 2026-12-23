from post import *
out=Path("Duyet-S3-S7");out.mkdir(exist_ok=True)
frames=[701,729,751,836,850,891,906,927,1020,1100,1143,1231,1382,1432,1458,1527,1608,1620,1638,1662,1685,1702,1818,1884,1982]
for f in (map(int,sys.argv[1:]) if sys.argv[1:] else frames):
 im=typography(art(f),f,False)
 assert im.std()>12
 Image.fromarray(im).save(out/f"{f:04}.png")
 print(f,flush=True)

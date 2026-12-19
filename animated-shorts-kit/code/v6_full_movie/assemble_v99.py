"""Review only the selected motion tests. Existing reference images stay in private storage."""
from pathlib import Path
from PIL import Image
import subprocess
import json

ROOT=Path(__file__).resolve().parents[1]/'out'/'v99'/'beats'
REF=Path('E:/remotion-tmp/study_tree')
GROUPS={'reaction':(224,232),'pan':(238,258)}


def encode(name,start,end):
    count=end-start+1
    dest=ROOT/(name+'.mp4')
    tmp=dest.with_suffix('.part.mp4')
    for f in range(start,end+1):
        with Image.open(ROOT/'beats'/f'f{f:04d}.png') as image:
            if image.size!=(1080,1920):
                raise ValueError((f,image.size))
            image.verify()
    subprocess.run(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','png',
                    '-i','pipe:0','-frames:v',str(count),'-an',
                    '-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
                    '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
                    '-c:v','libx264','-crf','14','-preset','medium','-movflags','+faststart',str(tmp)],check=True,
                   input=b''.join((ROOT/'beats'/f'f{f:04d}.png').read_bytes() for f in range(start,end+1)))
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames',
        '-show_entries','stream=width,height,nb_read_frames,r_frame_rate,duration',
        '-of','json',str(tmp)]))['streams'][0]
    if (info['width'],info['height'],int(info['nb_read_frames']),info['r_frame_rate'])!=(1080,1920,count,'30/1'):
        raise ValueError(info)
    tmp.replace(dest)
    print(name,info)


if __name__=='__main__':
    for name,span in GROUPS.items():
        encode(name,*span)

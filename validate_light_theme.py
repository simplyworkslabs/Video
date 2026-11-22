import json, subprocess
from pathlib import Path

root=Path(__file__).resolve().parent
original=root/'Stock_Loss_Recovery_Explained_YouTube_Short.mp4'
light=root/'Stock_Loss_Recovery_Explained_Light_Theme.mp4'

def probe(path):
    p=subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',path],check=True,capture_output=True,text=True)
    return json.loads(p.stdout)
def audio_md5(path):
    p=subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-i',path,'-map','0:a:0','-c','copy','-f','md5','-'],check=True,capture_output=True,text=True)
    return p.stdout.strip()

j=probe(light); v=next(x for x in j['streams'] if x['codec_type']=='video'); a=next(x for x in j['streams'] if x['codec_type']=='audio'); d=float(j['format']['duration'])
assert (int(v['width']),int(v['height']))==(1080,1920)
assert v['codec_name']=='h264' and a['codec_name']=='aac' and 89.5<=d<=90.5
assert original.exists() and original.stat().st_size>0
assert audio_md5(original)==audio_md5(light)
for name in ['preview_opening.png','preview_calculation.png','preview_recovery_chart.png','preview_closing.png']:
    assert (root/name).stat().st_size>10000
print(json.dumps({'video':light.name,'resolution':'1080x1920','duration_seconds':d,'video_codec':'h264','audio_codec':'aac','audio_preserved_bit_for_bit':True,'original_preserved':True},indent=2))

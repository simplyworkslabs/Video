import json,subprocess
from pathlib import Path
r=Path(__file__).resolve().parent;v=r/'Stock_Loss_Recovery_Explained_YouTube_Short.mp4';t=r/'thumbnail.png'
p=subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',v],check=True,capture_output=True,text=True);j=json.loads(p.stdout)
vs=next(x for x in j['streams'] if x['codec_type']=='video');a=[x for x in j['streams'] if x['codec_type']=='audio'];d=float(j['format']['duration'])
assert (int(vs['width']),int(vs['height']))==(1080,1920) and vs['codec_name']=='h264' and 89.5<=d<=90.5 and a[0]['codec_name']=='aac' and t.stat().st_size>10000
print(json.dumps({'video':v.name,'resolution':'1080x1920','duration_seconds':d,'video_codec':vs['codec_name'],'audio_codec':a[0]['codec_name'],'thumbnail_bytes':t.stat().st_size},indent=2))

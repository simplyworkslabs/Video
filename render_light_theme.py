from __future__ import annotations
import argparse, json, shutil
from pathlib import Path
import generate_video as g

ROOT=Path(__file__).resolve().parent
BUILD=ROOT/'build'
ORIGINAL=ROOT/'Stock_Loss_Recovery_Explained_YouTube_Short.mp4'
OUTPUT=ROOT/'Stock_Loss_Recovery_Explained_Light_Theme.mp4'

def subtitle_filter():
    srt=str((ROOT/'subtitles.srt').resolve()).replace('\\','/').replace(':',r'\:')
    style='FontName=Segoe UI,FontSize=9,PrimaryColour=&H00473224,BackColour=&H28FFFFFF,OutlineColour=&H00F0E8E2,BorderStyle=3,Outline=1,Shadow=0,MarginV=45,Alignment=2'
    return f"subtitles='{srt}':force_style='{style}'"

def extract_previews(silent):
    points=[('preview_opening.png',6.5),('preview_calculation.png',30),('preview_recovery_chart.png',68),('preview_closing.png',88)]
    for name,sec in points:
        g.run(['ffmpeg','-y','-ss',str(sec),'-i',silent,'-frames:v','1','-update','1',ROOT/name])

def main(previews_only=False):
    if not ORIGINAL.exists(): raise SystemExit('Original video is required so its audio can be preserved unchanged.')
    BUILD.mkdir(exist_ok=True); cfg=json.loads((ROOT/'config.json').read_text(encoding='utf-8'))
    parts=g.make_scenes(cfg,'light','light_scene')
    listing=BUILD/'light_video_concat.txt'; listing.write_text(''.join(f"file '{p.as_posix()}'\n" for p in parts),encoding='utf-8')
    silent=BUILD/'light_silent.mp4'; g.run(['ffmpeg','-y','-f','concat','-safe','0','-i',listing,'-c','copy',silent])
    extract_previews(silent)
    if previews_only:
        print('Generated light-theme previews.'); return
    temp=BUILD/'light_captioned.mp4'
    g.run(['ffmpeg','-y','-i',silent,'-i',ORIGINAL,'-vf',subtitle_filter(),'-map','0:v','-map','1:a:0','-c:v','libx264','-preset','medium','-crf','18','-c:a','copy','-shortest','-movflags','+faststart',temp])
    shutil.copy2(temp,OUTPUT); print('Rendered',OUTPUT)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--previews-only',action='store_true');a=p.parse_args();main(a.previews_only)

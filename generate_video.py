from __future__ import annotations
import json, math, os, shutil, subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parent; BUILD=ROOT/'build'
OUT=ROOT/'Stock_Loss_Recovery_Explained_YouTube_Short.mp4'
FB='C\\:/Windows/Fonts/segoeuib.ttf'; FR='C\\:/Windows/Fonts/segoeui.ttf'
BOX_COLOR='08111FCC'
DEFAULT_TEXT_COLOR='FFFFFF'

def run(a):
    a=list(map(str,a))
    if a and a[0]=='ffmpeg': a[1:1]=['-hide_banner','-loglevel','warning']
    print('+',' '.join(map(str,a[:7])), '...' if len(a)>7 else '')
    subprocess.run(a,cwd=ROOT,check=True)

def E(s): return s.replace('\\',r'\\').replace("'",r"\'").replace(':',r'\:')
def T(s,y,z,c=None,x='(w-text_w)/2',box=False,en=None,font=FB):
    c=c or DEFAULT_TEXT_COLOR
    q=f"drawtext=fontfile='{font}':text='{E(s)}':expansion=none:fontsize={z}:fontcolor=0x{c}:x={x}:y={y}"
    if box:q+=f':box=1:boxcolor=0x{BOX_COLOR}:boxborderw=22'
    if en:q+=f":enable='{en}'"
    return q
def theme_palette(cfg,name=None):
    name=name or cfg.get('active_theme','dark'); t=cfg['themes'][name]
    return {**t,'white':t['primary_text'],'gray':t['secondary_text'],'red':t['loss'],
            'green':t['gain'],'gold':t['highlight'],'blue':t['accent'],'name':name}

def base(title,n,c): return [
    f"drawbox=x=0:y=0:w=iw:h=16:color=0x{c['accent']}:t=fill",
    f"drawbox=x=70:y=120:w=940:h=112:color=0x{c['border']}:t=fill",
    f"drawbox=x=73:y=123:w=934:h=106:color=0x{c['card']}:t=fill",T(title,148,42,c['secondary_text']),T(f'{n}/8',1750,28,c['accent'],'920'),
    f"drawbox=x=70:y=1795:w=940:h=5:color=0x{c['border']}:t=fill",f"drawbox=x=70:y=1795:w={int(940*n/8)}:h=5:color=0x{c['accent']}:t=fill"]

def filters(n,c,title):
    global BOX_COLOR,DEFAULT_TEXT_COLOR
    BOX_COLOR=c['card']+'E8' if c['name']=='light' else c['subtitle_background']+'CC'
    DEFAULT_TEXT_COLOR=c['primary_text']
    f=base(title,n,c)
    if n==1:f += [T('DOWN 20%',400,94,c['red'],en='gte(t,0.2)'),T('+',550,70,c['gray']),T('UP 20%',660,94,c['green'],en='gte(t,1.7)'),T('= BREAK EVEN?',830,70,en='gte(t,3.1)'),T('NO',1050,150,c['red'],en='gte(t,5.2)'),T('YOU ARE STILL DOWN 4%',1280,58,c['gold'],box=True,en='gte(t,6.0)')]
    elif n==2:f += [T('$100',350,160),T('STARTING INVESTMENT',535,38,c['gray']),f"drawbox=x=180:y=700:w=720:h=78:color=0x{c['border']}:t=fill",f"drawbox=x=180:y=700:w='max(576,720-144*min(t/4,1))':h=78:color=0x{c['loss']}:t=fill",T('-20%',825,90,c['red'],en='gte(t,2)'),T('$100 x 0.80 = $80',1030,62,c['gold'],box=True,en='gte(t,4.4)'),T('DAY 1: -20%  ->  $80',1290,70,en='gte(t,6.5)')]
    elif n==3:f += [T('NEW STARTING POINT',350,38,c['gray']),T('$80',420,150,c['red']),T('20% OF $80 = $16',690,68,c['green'],en='gte(t,2)'), f"drawbox=x=170:y=860:w=740:h=4:color=0x{c['border']}:t=fill",T('$80 + $16 = $96',980,72,c['gold'],box=True,en='gte(t,5.1)'),T('NOT 20% OF THE ORIGINAL $100',1190,42,c['red'],en='gte(t,7.3)'),T('DAY 2: +20%  ->  $96',1390,66,c['green'],en='gte(t,9)')]
    elif n==4:f += [T('$100',360,72,x='245'),T('$96',400,72,c['green'],x='710'),f"drawbox=x=180:y=500:w=280:h=730:color=0x{c['accent']}:t=fill",f"drawbox=x=640:y=529:w=280:h=701:color=0x{c['gain']}:t=fill",T('START',1260,38,c['gray'],'255'),T('FINISH',1260,38,c['gray'],'705'),T('$4 LOSS',1360,55,c['red'],en='gte(t,4)'),T('NET RETURN: -4%',1450,68,c['red'],box=True,en='gte(t,5.8)')]
    elif n==5:f += [T('20% OF $100',370,55,c['gray']),T('= $20 LOST',470,82,c['red']),T('20% OF $80',720,55,c['gray']),T('= $16 GAINED',820,82,c['green']),f"drawbox=x=160:y=1030:w=760:h=4:color=0x{c['border']}:t=fill",T('$20 - $16 = $4',1170,78,c['gold'],box=True,en='gte(t,4.3)'),T('LESS MONEY IS WORKING FOR YOU',1400,45,en='gte(t,6.4)')]
    elif n==6:
        f += [T('LOSS',320,38,c['gray'],'225'),T('GAIN TO RECOVER',320,38,c['gray'],'565')]
        for k,(loss,gain) in enumerate([('-10%','+11.11%'),('-20%','+25%'),('-30%','+42.86%'),('-50%','+100%'),('-80%','+400%')]):
            y=420+k*180; en=f'gte(t,{1+k*1.9:.1f})'; f += [f"drawbox=x=120:y={y-30}:w=840:h=132:color=0x{c['border']}:t=fill:enable='{en}'",f"drawbox=x=123:y={y-27}:w=834:h=126:color=0x{c['card']}:t=fill:enable='{en}'",T(loss,y,60,c['red'],'220',en=en),T(gain,y,60,c['green'],'630',en=en)]
        f += [T('$100  ->  $50  ->  $100',1320,62,c['gold'],box=True,en='gte(t,11)'),T('A 50% LOSS NEEDS A 100% GAIN',1450,42,en='gte(t,12.5)')]
    elif n==7:f += [T('LOSSES AND GAINS',420,70),T('ARE NOT',570,60,c['gray']),T('SYMMETRICAL',690,100,c['gold']),f"drawbox=x=160:y=900:w=760:h=4:color=0x{c['border']}:t=fill",T('BIGGER LOSS',1020,52,c['red'],'170'),T('BIGGER RECOVERY',1020,52,c['green'],'570'),T('PROTECTING YOUR CAPITAL MATTERS',1280,48,box=True,en='gte(t,5)'),T('Risk cannot be eliminated.',1430,32,c['gray'])]
    else:f += [T('DOWN 20%',420,82,c['red']),T('->',585,74,c['gray']),T('UP 20%',700,82,c['green']),T('->',865,74,c['gray']),T('NET -4%',980,125,c['red'],box=True),T('UNDERSTAND THE MATH.',1240,50),T('INVEST SMARTER.',1320,50,c['blue']),T('FOLLOW FOR SIMPLE MONEY LESSONS',1440,35,c['gray'],en='gte(t,4.2)'),T('For educational purposes only. Not financial advice.',1700,24,c['gray'])]
    return f

def math_check():
    assert math.isclose(100*.8*1.2,96) and math.isclose((96-100)/100*100,-4)
    for loss,ans in {10:11.11,20:25,30:42.86,50:100,80:400}.items(): assert round(loss/(100-loss)*100,2)==ans

def make_scenes(cfg,theme_name=None,prefix='scene'):
    parts=[]
    c=theme_palette(cfg,theme_name)
    for s in cfg['scenes']:
        n=s['id']; d=s['end']-s['start']; out=BUILD/f'{prefix}_{n:02}.mp4'
        if os.environ.get('VIDEO_USE_CACHE')=='1' and out.exists(): parts.append(out); continue
        fade_color=c['background_top']; vf=','.join(filters(n,c,s['title'])+[f'fade=t=in:st=0:d=0.22:color=0x{fade_color}',f'fade=t=out:st={d-0.22}:d=0.22:color=0x{fade_color}','format=yuv420p'])
        if c['name']=='light': source=f"gradients=s=1080x1920:r={cfg['fps']}:d={d}:c0=0x{c['background_top']}:c1=0x{c['background_middle']}:c2=0x{c['background_bottom']}:n=3:x0=0:y0=0:x1=0:y1=1920:speed=0"
        else: source=f"color=c=0x{c['background_top']}:s=1080x1920:r={cfg['fps']}:d={d}"
        run(['ffmpeg','-y','-f','lavfi','-i',source,'-vf',vf,'-an','-c:v','libx264','-preset','veryfast','-crf','18','-movflags','+faststart',out]);parts.append(out)
    return parts

def make_voice(cfg):
    blocks=(ROOT/'narration_script.txt').read_text(encoding='utf-8').strip().split('\n\n'); parts=[]
    engine=cfg.get('voice_engine','flite')
    edge_exe=ROOT/'.venv'/'Scripts'/'edge-tts.exe'
    if engine=='edge_tts' and not edge_exe.exists():
        raise SystemExit('Neural voice is not installed. Run: powershell -ExecutionPolicy Bypass -File install_neural_voice.ps1')
    for b,s in zip(blocks,cfg['scenes']):
        speech=b.split('\n',1)[1].replace('!','.').replace('—','-'); txt=BUILD/f"voice_{s['id']:02}.txt";txt.write_text(speech,encoding='utf-8')
        d=s['end']-s['start']; wav=BUILD/f"voice_{s['id']:02}.wav"
        if engine=='edge_tts':
            mp3=BUILD/f"voice_{s['id']:02}.mp3"
            run([edge_exe,'--voice',cfg.get('edge_voice','en-US-AvaNeural'),'--rate',cfg.get('edge_rate','+8%'),'--text',speech,'--write-media',mp3])
            run(['ffmpeg','-y','-i',mp3,'-af',f'apad,atrim=0:{d},afade=t=in:d=0.04,afade=t=out:st={d-0.12}:d=0.1','-ar','48000','-ac','1',wav])
        else:
            voice_path=txt.as_posix().replace(':',r'\:'); src=f"flite=textfile='{voice_path}':voice={cfg.get('fallback_voice','slt')}"
            run(['ffmpeg','-y','-f','lavfi','-i',src,'-af',f'atempo=1.15,apad,atrim=0:{d},afade=t=in:d=0.04,afade=t=out:st={d-0.12}:d=0.1','-ar','48000','-ac','1',wav])
        parts.append(wav)
    lst=BUILD/'audio_concat.txt';lst.write_text(''.join(f"file '{p.as_posix()}'\n" for p in parts),encoding='utf-8'); full=BUILD/'narration.wav'
    run(['ffmpeg','-y','-f','concat','-safe','0','-i',lst,'-c','copy',full]);return full

def thumbnail():
    vf=','.join(['drawbox=x=0:y=0:w=iw:h=ih:color=0x101827:t=fill','drawbox=x=0:y=0:w=iw:h=20:color=0x60A5FA:t=fill',T('DOWN 20%',230,112,'EF4444'),T('+',420,88,'CBD5E1'),T('UP 20%',565,112,'22C55E'),T('=',750,100,'CBD5E1'),T('-4%?!',870,190,'FBBF24',box=True),'drawbox=x=150:y=1250:w=210:h=420:color=0x60A5FA:t=fill','drawbox=x=435:y=1334:w=210:h=336:color=0xEF4444:t=fill','drawbox=x=720:y=1348:w=210:h=322:color=0x22C55E:t=fill',T('$100',1700,42,x='205'),T('$80',1700,42,x='505'),T('$96',1700,42,x='790'),T('THE PERCENTAGE TRAP',1820,32,'CBD5E1')])
    run(['ffmpeg','-y','-f','lavfi','-i','color=c=0x101827:s=1080x1920:d=1','-vf',vf,'-frames:v','1','-update','1',ROOT/'thumbnail.png'])

def render():
    if not shutil.which('ffmpeg') or not shutil.which('ffprobe'):raise SystemExit('FFmpeg and FFprobe must be on PATH')
    math_check();BUILD.mkdir(exist_ok=True);cfg=json.loads((ROOT/'config.json').read_text())
    parts=make_scenes(cfg,'dark','scene'); lst=BUILD/'video_concat.txt';lst.write_text(''.join(f"file '{p.as_posix()}'\n" for p in parts));silent=BUILD/'silent.mp4'
    run(['ffmpeg','-y','-f','concat','-safe','0','-i',lst,'-c','copy',silent]); voice=make_voice(cfg)
    music='0.012*sin(2*PI*110*t)+0.009*sin(2*PI*164.81*t)+0.006*sin(2*PI*220*t)'
    temp=BUILD/'mixed.mp4';run(['ffmpeg','-y','-i',silent,'-i',voice,'-f','lavfi','-t','90','-i',f'aevalsrc={music}:s=48000','-filter_complex','[1:a]volume=1.7[n];[2:a]volume=.28,afade=t=in:d=2,afade=t=out:st=87:d=3[m];[n][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=7[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',temp])
    srt=str((ROOT/'subtitles.srt').resolve()).replace('\\','/').replace(':',r'\:');style='FontName=Segoe UI,FontSize=9,PrimaryColour=&H00FFFFFF,OutlineColour=&HCC08111F,BorderStyle=3,Outline=1,Shadow=0,MarginV=45,Alignment=2'
    run(['ffmpeg','-y','-i',temp,'-vf',f"subtitles='{srt}':force_style='{style}'",'-map','0:v','-map','0:a:0','-c:v','libx264','-preset','medium','-crf','18','-c:a','copy','-movflags','+faststart',OUT]);thumbnail();print('Rendered',OUT)
if __name__=='__main__':render()

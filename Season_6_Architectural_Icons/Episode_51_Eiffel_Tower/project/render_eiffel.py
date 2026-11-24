"""Build one clean visual master and independently render six localized finals."""
import argparse
import asyncio
from datetime import datetime, timezone
import importlib.metadata
import re
import subprocess
import sys

from edge_tts.exceptions import NoAudioReceived

from editorial import LANGUAGES
from prepare import HERE, SECTIONS, make_editorial, read, sha, write, write_script
from soundtrack import make as make_sound

sys.path[:0] = [str(HERE.parents[1]/"Season_05_Wonders_of_the_World/shared"),str(HERE.parents[1]/"Food_Science_Explained/shared")]
import bilingual_qa
import cinematic_bilingual as cinema
import neural_narration as speech
import overlay_policy
import production
from picture import approved_assets, assemble_picture

PICTURE = HERE/"visuals/visual_master/picture_179.mp4"
MASTER_QA = "qa/visual_master.json"
ENDING_TITLE_Y = 180
RUSSIAN_FALLBACK = "ru-RU-DmitryNeural"
TAGS = {"en":"eng","zh":"zho","de":"deu","es":"spa","pt":"por","ru":"rus"}
LOCAL_NOTICE = re.compile(
    r"KI[\s‐‑-]*(?:GENERIERT|ERSTELLT)|(?:GENERAD[OA]|GERAD[OA])\s+(?:POR|CON|COM)\s+(?:IA|AI)\b|"
    r"СОЗДАН[ОАЫ]?\s+ИИ|AI[\s‐‑-]*GENERATED|AI\s+FOOTAGE", re.I)

def check_text(values):
    overlay_policy.check_strings(values)
    if any(LOCAL_NOTICE.search(value) for value in values):
        raise ValueError("Prohibited production notice in localized typography.")


def assert_picture(path):
    info = production.probe(path)
    v = info["streams"][0]
    expected = ("h264",1080,1920,"30/1","30/1",5370,"yuv420p","1:1",179.0)
    observed = (v["codec_name"],v["width"],v["height"],v["avg_frame_rate"],v["r_frame_rate"],
                int(v["nb_frames"]),v["pix_fmt"],v["sample_aspect_ratio"],float(info["format"]["duration"]))
    if observed != expected:
        raise ValueError(f"Picture specification differs: {observed}")
    return info


def master(story, approved):
    if sum(s["frames"] for s in story) != 5370 or read("project/render_config.json")["sections"] != SECTIONS:
        raise ValueError("Picture timing differs from the six fixed sections.")
    identity = {"storyboard":sha(HERE/"scripts/storyboard.json"),
                "picture_recipe":sha(HERE/"project/picture.py"),
                "selected_images":{shot:asset["sha256"] for shot,(_,asset) in approved.items() if shot!="thumbnail"}}
    if PICTURE.is_file() and (HERE/MASTER_QA).is_file():
        r = read(MASTER_QA)
        if r.get("inputs") == identity and r.get("sha256") == sha(PICTURE):
            assert_picture(PICTURE)
            return PICTURE
    (HERE / "visuals/animated_shots").mkdir(parents=True, exist_ok=True)
    assemble_picture(HERE,production,story,approved)
    assert_picture(PICTURE)
    decoded = subprocess.run(["ffmpeg","-hide_banner","-xerror","-i",str(PICTURE),"-vf",
                              "blackdetect=d=0:pix_th=0.05","-an","-f","null","-"],
                             check=True,capture_output=True,text=True)
    if "black_start:" in decoded.stderr:
        raise ValueError("Black interval in clean picture master.")
    write(MASTER_QA,dict(inputs=identity,file=str(PICTURE),sha256=sha(PICTURE),duration=179,frames=5370,
                         full_decode="PASS",black_intervals=[],checked_at=datetime.now(timezone.utc).isoformat()))
    return PICTURE


def thumbnails(approved, codes):
    source = approved["thumbnail"][0]
    for code in codes:
        template = read(f"typography/{code}.json")
        headline = template["thumbnail"].splitlines()
        check_text(headline)
        filters = ["scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos","crop=1080:1920"]
        for row,line in enumerate(headline):
            y = 165+76*row
            size = 92 if code=="zh" else 70
            stroke = ":borderw=2:bordercolor=white" if code=="zh" else ":borderw=1:bordercolor=black@0.68"
            ivory = cinema.text_filter(HERE,line,code,y,size).replace("fontcolor=white","fontcolor=0xFFF4E2")
            filters.append(ivory+stroke+
                           ":box=1:boxcolor=black@0.30:boxborderw=8")
        target = HERE/f"thumbnails/Episode_51_{code.upper()}_Thumbnail.png"
        target.parent.mkdir(parents=True,exist_ok=True)
        production.ff(["-i",source,"-vf",",".join(filters),"-frames:v",1,"-update",1,target])


def title_filter(code, shot_id, title):
    y = ENDING_TITLE_Y if shot_id=="26" else 265
    sizes = {"05":66, "07":46, "09":52, "16":60, "26":41}
    size = sizes[shot_id] + (5 if code=="zh" else 0)
    first_line_words = {"en":3, "de":3, "es":3, "pt":3, "ru":2}.get(code)
    if shot_id=="07" and first_line_words:
        words = title.split(maxsplit=first_line_words)
        title = " ".join(words[:-1]) + "\n" + words[-1]
    draw = cinema.text_filter(HERE,title,code,y,size).replace("fontcolor=white","fontcolor=0xFFF4E2")
    if code == "zh":
        draw = draw.replace("shadowx=2:shadowy=2","shadowx=4:shadowy=4")
        return draw + ":borderw=1:bordercolor=0xFFF4E2"
    draw = draw.replace("arial.ttf","arialbd.ttf")
    return draw + ":line_spacing=8:borderw=2:bordercolor=black@0.58"


def text_filters(code, story, srt):
    title_map = read(f"typography/{code}.json")["titles"]
    check_text([*title_map.values(),srt.read_text(encoding="utf-8")])
    output = []
    for shot in story:
        title = title_map.get(shot["id"])
        if not title:
            continue
        start = shot["start"]+.65
        end = shot["start"]+3.45 if shot["id"]!="26" else 176.9
        output.append(title_filter(code,shot["id"],title)+
                      f":enable='gte(n,{round(start*30)})*lt(n,{round(end*30)})'")
    escaped = srt.as_posix().replace(":",r"\:")
    font = "Noto Sans SC" if code=="zh" else "Arial"
    output.append(f"subtitles='{escaped}':force_style='FontName={font},FontSize=8,Bold=1,PrimaryColour=&H00FFFFFF,"
                  "OutlineColour=&H00191714,Outline=1.2,Shadow=1,MarginL=25,MarginR=25,MarginV=30'")
    overlay_policy.check_filters(output)
    return output


def encode(code, story, voice, bed, srt, mixed, partial):
    filters = text_filters(code,story,srt)
    mix = ("[0:a]loudnorm=I=-16:TP=-2:LRA=8,aresample=48000,aformat=channel_layouts=stereo,asplit=2[v][key];"
           "[1:a]aresample=48000,aformat=channel_layouts=stereo[bed];"
           "[bed][key]sidechaincompress=threshold=0.025:ratio=4:attack=20:release=400[b];"
           "[v][b]amix=inputs=2:duration=first:normalize=0,aresample=192000,"
           "alimiter=limit=0.70:level=0:latency=1,aresample=48000,volume=-1dB,"
           "apad,atrim=duration=179[a]")
    production.ff(["-i",voice,"-i",bed,"-filter_complex",mix,"-map","[a]","-ar",48000,"-ac",2,"-c:a","pcm_s24le",mixed])
    production.ff(["-i",PICTURE,"-i",mixed,"-vf",",".join(filters),"-map","0:v:0","-map","1:a:0",
                   "-frames:v",5370,"-t",179,"-c:v","libx264","-preset","fast","-crf",18,"-pix_fmt","yuv420p",
                   "-c:a","aac","-b:a","192k","-metadata:s:a:0",f"language={TAGS[code]}","-movflags","+faststart",partial])


def measure_true_peak(path):
    decoded = subprocess.run(
        ["ffmpeg","-hide_banner","-nostats","-xerror","-i",str(path),"-vn",
         "-af","ebur128=peak=true:framelog=verbose","-f","null","-"],
        check=True,capture_output=True,text=True,
    )
    summary = re.search(r"True peak:\s*Peak:\s*(-?\d+(?:\.\d+)?) dBFS",decoded.stderr)
    if not summary or float(summary[1]) >= 0:
        raise ValueError("A valid nonclipping true-peak measurement is required.")
    return float(summary[1])


def picture_compare(code, path):
    stats = HERE/f"qa/{code}_picture.ssim"
    escaped = stats.as_posix().replace(":",r"\:")
    mask = ("drawbox=x=0:y=155:w=1080:h=90:color=black:t=fill,"
            "drawbox=x=0:y=245:w=1080:h=155:color=black:t=fill,"
            "drawbox=x=0:y=1510:w=1080:h=410:color=black:t=fill")
    graph = f"[0:v]{mask}[a];[1:v]{mask}[b];[a][b]ssim=stats_file='{escaped}'[v]"
    subprocess.run(["ffmpeg","-v","error","-xerror","-i",str(path),"-i",str(PICTURE),
                    "-filter_complex",graph,"-map","[v]","-an","-f","null","-"],check=True)
    values = [float(x) for x in re.findall(r"All:([\d.]+)",stats.read_text(encoding="utf-8"))]
    if len(values)!=5370 or min(values)<.96 or sum(values)/len(values)<.98:
        raise ValueError("Picture differs substantially from the master outside the text regions.")
    return dict(frames=len(values),minimum_ssim=min(values),mean_ssim=sum(values)/len(values),
                scope="Every frame, outside designated title and caption areas. Not exhaustive OCR.")


def proof_frames(code, partial, story):
    folder = HERE/f"previews/{code}/"
    folder.mkdir(parents=True,exist_ok=True)
    # Frame starts give a rapid check across every cut.
    for s in story:
        production.ff(["-ss",s["start"],"-i",partial,"-frames:v",1,"-update",1,folder/f"shot_{s['id']}.jpg"])
        if code in s["titles"]:
            production.ff(["-ss",s["start"]+1.2,"-i",partial,"-frames:v",1,"-update",1,folder/f"title_{s['id']}.jpg"])
    return folder.relative_to(HERE).as_posix()


def final_name(code):
    return HERE/f"output/Episode_51_Eiffel_Tower_{code.upper()}_Final.mp4"


class SpeechUnavailable(RuntimeError):
    """The speech service repeatedly returned an empty response for this voice."""

    def __init__(self, voice, text, attempts):
        super().__init__(f"Edge TTS returned no audio for {voice} after {attempts} attempts.")
        self.text = text


async def record_with_retry(text, path, voice, rate, probe):
    delays = (1, 3, 8, 16, None)
    for delay in delays:
        try:
            await speech.record(text, path, voice, rate, probe)
            return
        except NoAudioReceived as error:
            if delay is None:
                raise SpeechUnavailable(voice, text, len(delays)) from error
            print(f"Edge TTS returned no audio for {voice}. Retrying in {delay}s.", flush=True)
            await asyncio.sleep(delay)


def build_narration(code, offline):
    relative = f"project/timeline_{code}.json"
    timeline = read(relative)
    texts = [(b["shot"],b["text"]) for b in timeline["blocks"]]
    texts.extend((shot, text) for shot, variants in timeline["editorial_fallbacks"].items()
                 for text in variants)
    for shot, text in texts:
        if not speech.core(text) or re.search(r"\?{2,}|(?<=\w)\?(?=\w)|\ufffd", text):
            raise ValueError(f"{code.upper()} shot {shot} contains invalid narration text.")
    try:
        return speech.build(HERE, code, production, offline, recorder=record_with_retry)
    except SpeechUnavailable as error:
        if code != "ru" or offline:
            raise
        timeline = read(relative)
        if (timeline["voice"] != LANGUAGES["ru"]["voice"]
                or timeline["blocks"][0]["text"] != error.text):
            raise
        original_voice = timeline["voice"]
        timeline["voice"] = RUSSIAN_FALLBACK
        write(relative, timeline)
        write("qa/voice_ru_fallback.json", dict(original_voice=original_voice, voice=RUSSIAN_FALLBACK,
              reason=str(error), at=datetime.now(timezone.utc).isoformat()))
        print(f"RU: using {RUSSIAN_FALLBACK} for the entire narration.", flush=True)
        return speech.build(HERE, code, production, offline, recorder=record_with_retry)


def language(code, story, bed, offline, voice_only, validated_foundation):
    final = final_name(code)
    report_name = f"qa/technical_{code}.json"
    timeline_path = HERE/f"project/timeline_{code}.json"
    typography_path = HERE/f"typography/{code}.json"
    wav = HERE/f"audio/narration_{code}/narration_{code}.wav"
    srt_path = HERE/f"subtitles/Episode_51_{code.upper()}.srt"
    if not voice_only and all(p.is_file() for p in (final, HERE/report_name, wav, srt_path)):
        report = read(report_name)
        if (report.get("technical_pass") and report.get("sha256")==sha(final)
                and report.get("picture_sha256")==validated_foundation and report.get("timeline_sha256")==sha(timeline_path)
                and report.get("typography_sha256")==sha(typography_path) and report.get("bed_sha256")==sha(bed)
                and report.get("narration_sha256")==sha(wav) and report.get("captions_sha256")==sha(srt_path)):
            print(f"{code.upper()}: validated final already exists.",flush=True)
            return
    voice,srt = build_narration(code,offline)
    timeline = read(f"project/timeline_{code}.json")
    measured = read(f"qa/voice_{code}_timing.json")
    if len(measured)!=26 or not all(row["text"]==block["text"] and row["rate"]=="+0%" and
                                  row["voice"]==timeline["voice"] and
                                  row["recorded_seconds"] <= block["end"]-block["start"]
                                  for row,block in zip(measured,timeline["blocks"],strict=True)):
        raise ValueError("Narration timing record does not cover the complete script.")
    caption_report = bilingual_qa.captions(srt)
    fragments = [line for cue in srt.read_text(encoding="utf-8").strip().split("\n\n") for line in cue.splitlines()[2:]]
    if speech.core("".join(fragments)) != speech.core("".join(b["text"] for b in timeline["blocks"])):
        raise ValueError("Subtitle text differs from the complete narration.")
    write_script(code,timeline,measured)
    if voice_only:
        return
    final.parent.mkdir(parents=True,exist_ok=True)
    partial = final.with_name(f"{final.stem}.pending.mp4")
    mixed = voice.with_name(f"mix_{code}.wav")
    encode(code,story,voice,bed,srt,mixed,partial)
    report = bilingual_qa.inspect(partial,black_duration=0)
    info = assert_picture(partial)
    audio = next(a for a in info["streams"] if a["codec_type"]=="audio")
    if audio["channels"]!=2 or audio.get("tags",{}).get("language")!=TAGS[code]:
        raise ValueError("Wrong audio channel count or language metadata.")
    if abs(float(audio["duration"])-179)>1/float(audio["sample_rate"]) or abs(float(audio["start_time"]))>1e-6:
        raise ValueError("AAC presentation does not cover the exact edit without padding.")
    report["true_peak_dbtp"] = measure_true_peak(partial)
    report["picture"] = picture_compare(code,partial)
    report["proofs"] = proof_frames(code,partial,story)
    if sha(PICTURE)!=validated_foundation:
        raise ValueError("The shared visual master changed during encoding.")
    digest = sha(partial)
    partial.replace(final)
    report.update(file=str(final),sha256=digest,picture_sha256=validated_foundation,technical_pass=True,
                  captions=caption_report,locale=timeline["locale"],voice=timeline["voice"],
                  tts_client=importlib.metadata.version("edge-tts"),recordings=len(measured),narration_sha256=sha(voice),
                  captions_sha256=sha(srt),
                  mix_sha256=sha(mixed),presented_audio_seconds=float(audio["duration"]),
                  timeline_sha256=sha(timeline_path),typography_sha256=sha(typography_path),bed_sha256=sha(bed),
                  native_listening_review="Pending")
    write(report_name,report)
    (HERE/f"qa/{code}_build_failure.json").unlink(missing_ok=True)
    print(f"{code.upper()}: validated {final.name}",flush=True)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--language",choices=["all",*LANGUAGES],default="all")
    parser.add_argument("--offline",action="store_true")
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--visuals-only",action="store_true")
    mode.add_argument("--voices-only",action="store_true")
    args=parser.parse_args()
    make_editorial()
    codes=list(LANGUAGES) if args.language=="all" else [args.language]
    story=read("scripts/storyboard.json")
    bed=None
    identity=None
    if not args.voices_only:
        approved=approved_assets(HERE)
        thumbnails(approved,codes)
        bed=make_sound(HERE)
        master(story,approved)
        identity=read(MASTER_QA)["sha256"]
    if args.visuals_only:
        return
    errors=[]
    for code in codes:
        try:
            language(code,story,bed,args.offline,args.voices_only,identity)
        except (OSError,RuntimeError,ValueError,AssertionError,subprocess.CalledProcessError) as error:
            message=str(error) or type(error).__name__
            errors.append(f"{code.upper()}: {message}")
            write(f"qa/{code}_build_failure.json",dict(error=message,at=datetime.now(timezone.utc).isoformat()))
    if errors:
        raise SystemExit("\n".join(errors))


if __name__=="__main__":
    main()

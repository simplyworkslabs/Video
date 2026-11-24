"""Prepare the Eiffel Tower frame edit and six localizations."""
import hashlib
import json
from pathlib import Path
from shutil import copyfile
import struct

from editorial import LANGUAGES

HERE = Path(__file__).resolve().parents[1]
TIMES = [0,3,8,13,18,25,32,39,46,52,59,65,70,77,85,92,100,108,116,124,130,136,144,151,158,165,179]
SECTIONS = [[0,3],[3,18],[18,70],[70,100],[100,165],[165,179]]
TITLE_SHOTS = [5,7,9,16,26]
DISCLOSURE = "https://support.google.com/youtube/answer/14328491"
PUBLISHING = {
    "en": ("Search tags", "Pinned comment", "YouTube AI disclosure"),
    "zh": ("搜索标签", "置顶评论", "上传时请披露 AI 生成内容"),
    "de": ("Suchbegriffe", "Angepinnter Kommentar", "KI-Nutzung beim Upload offenlegen"),
    "es": ("Etiquetas de búsqueda", "Comentario fijado", "Declara el uso de IA al subir el video"),
    "pt": ("Tags de busca", "Comentário fixado", "Informe o uso de IA ao enviar o vídeo"),
    "ru": ("Поисковые теги", "Закреплённый комментарий", "Укажите использование ИИ при загрузке"),
}


def read(relative):
    return json.loads((HERE / relative).read_text(encoding="utf-8-sig"))


def write(relative, value):
    path = HERE / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value if isinstance(value,str) else json.dumps(value,ensure_ascii=False,indent=2)+"\n",
                    encoding="utf-8")


def sha(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def stamp(seconds):
    ms = round(seconds * 1000)
    return f"{ms//60000:02}:{ms//1000%60:02}.{ms%1000:03}"


def write_script(code, timeline, measured=None):
    loc = LANGUAGES[code]
    duration = (f"{sum(x['recorded_seconds'] for x in measured):.2f} s of measured clips in a 179 s narration WAV."
                if measured else "Draft timing. Durations will be measured from the original speech.")
    parts = [f"# {loc['title']}", "", f"{loc['locale']} · {timeline['voice']} · natural rate", "",
             loc["pronunciation"], "",
             "Delivery is intimate at the opening, quietly authoritative through the geology and reflective at the close. Keep the opening beats of both reveals free of narration.",
             "", duration, "", "[the Eiffel Tower fact check](../research/fact_check.md).", ""]
    for a,b in SECTIONS:
        parts.extend([f"## {stamp(a)}–{stamp(b)}", ""])
        for i, x in enumerate(timeline["blocks"]):
            if a <= x["start"] < b:
                end = x["start"] + measured[i]["recorded_seconds"] if measured else x["end"]
                parts.append(f"- {stamp(x['start'])}–{stamp(end)} · {x['text']}")
        parts.append("")
    if measured:
        reports = [f"voice_{code}_{kind}_adjustments.json" for kind in ("editorial","window")]
        parts.extend(["## Timing adjustments", ""] + [f"- [Timing record](../qa/{name})" for name in reports
                                                       if (HERE/"qa"/name).is_file()] + [""])
    write(f"scripts/narration_{code}.md","\n".join(parts)+"\n")


def make_editorial():
    briefs = read("project/shot_briefs.json")
    shots = []
    for i, (brief,start,end) in enumerate(zip(briefs,TIMES[:-1],TIMES[1:],strict=True),1):
        titles = {code: loc["titles"][TITLE_SHOTS.index(i)] for code,loc in LANGUAGES.items()} if i in TITLE_SHOTS else {}
        sound = ("Score expansion" if i in (5,20,21) else
                 "Workshop rhythm and restrained ironworking Foley" if 13 <= i <= 16 else "Original score and low ambience")
        motion = {"pull":"pullback","up":"rise"}.get(brief["motion"],brief["motion"])
        shots.append(dict(brief,start=start,end=end,frames=(end-start)*30,crop_x=.5,titles=titles,sound=sound,motion=motion))
    write("scripts/storyboard.json", shots)
    write("project/render_config.json", dict(episode=51,destination="Eiffel Tower, Paris, France",output_prefix="Episode_51_Eiffel_Tower",
          runtime=179,fps=30,width=1080,height=1920,frames=5370,sections=SECTIONS,required_languages=list(LANGUAGES),
          score_name="eiffel_original_mix_bed.wav",persistent_labels=False,
          thumbnail_titles={code:[loc["thumbnail"],loc["titles"][0]] for code,loc in LANGUAGES.items()}))
    for code,loc in LANGUAGES.items():
        path = f"project/timeline_{code}.json"
        if not (HERE/path).is_file():
            blocks = []
            for i,(shot,line) in enumerate(zip(shots,loc["lines"],strict=True),1):
                start = shot["start"] + {1:0,5:1.5,20:2.0,21:2.4,26:.5}.get(i,.10)
                end = shot["end"] - (2.25 if i==26 else .10)
                blocks.append(dict(shot=shot["id"],start=round(start,3),end=round(end,3),text=line))
            write(path,dict(episode=51,language=code,locale=loc["locale"],voice=loc["voice"],rate="+0%",
                            runtime=179,sections=SECTIONS,blocks=blocks,fit_within_sections=True,
                            launcher="run_episode_51.ps1",
                            editorial_fallbacks={f"{i:02}":[line] for i,line in loc["short"].items()}))
        if not (HERE/f"scripts/narration_{code}.md").is_file():
            write_script(code,read(path))
        if not (HERE/f"typography/{code}.json").is_file():
            write(f"typography/{code}.json",dict(titles={f"{n:02}":loc["titles"][i] for i,n in enumerate(TITLE_SHOTS)},
                                               thumbnail=loc["thumbnail"], locale=loc["locale"]))
        tags, comment, disclosure = PUBLISHING[code]
        write(f"metadata/youtube_{code}.md",f"# {loc['title']}\n\n{loc['description']}\n\n{loc['disclosure']}\n\n"
              f"{loc['hashtags']}\n\n**{tags}**\n\n{loc['tags']}\n\n"
              f"**{comment}**\n\n{loc['comment']}\n\n[{disclosure}]({DISCLOSURE})\n\n"
              f"[PNG](../thumbnails/Episode_51_{code.upper()}_Thumbnail.png)\n")


def register_images():
    calls = []
    for record in sorted((HERE/"manifests/image_calls").glob("*.json")):
        call = json.loads(record.read_text(encoding="utf-8-sig"))
        slot, candidate = call["key"].rsplit("_c",1)
        calls.append(dict(shot=slot,candidate=int(candidate),prompt=call["prompt"],
                          generation_date=call["generated_at"],provider_output=call["provider_output"]))
    selection = read("project/selection.json")
    shot_ids = {f"{i:02}" for i in range(1,27) } | {"thumbnail"}
    if set(selection) != shot_ids:
        raise ValueError("Select all 26 shots plus the thumbnail.")
    assets = []
    for call in calls:
        shot = call["shot"]
        asset_id = f"{shot}_c{call['candidate']}"
        relative = f"visuals/candidate_images/{asset_id}.png"
        path = HERE/relative
        with path.open("rb") as stream:
            header = stream.read(24)
        if not header.startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError(f"Expected generated PNG: {path}")
        w,h = struct.unpack(">II",header[16:24])
        selected = selection[shot] == asset_id
        assets.append(dict(id=asset_id,shot=shot,candidate=call["candidate"],prompt=call["prompt"],
                           generation_date=call["generation_date"],service="OpenAI built-in image generation",
                           model="Version not exposed",seed=None,provider_output=call["provider_output"],
                           output_file=relative,width=w,height=h,sha256=sha(path),
                           selected=selected,status="APPROVED" if selected else "NOT SELECTED",
                           terms="https://openai.com/policies/terms-of-use/"))
    if not set(selection.values()) <= {a["id"] for a in assets}:
        raise ValueError("A selected image is missing from the generation records.")
    counts = {shot:sum(a["shot"]==shot for a in assets) for shot in sorted(shot_ids)}
    for slot,count in counts.items():
        required = 3 if slot in {"05","20","21","thumbnail"} else 2
        if count < required:
            raise ValueError(f"Shot {slot} requires {required} generated candidates. Found {count}.")
    approved_folder = HERE/"visuals/selected_images"
    approved_folder.mkdir(parents=True,exist_ok=True)
    for asset in assets:
        if asset["selected"]:
            approved_file = approved_folder/f"{asset['shot']}.png"
            copyfile(HERE/asset["output_file"],approved_file)
            asset["selected_file"] = approved_file.relative_to(HERE).as_posix()
    write("manifests/generation_calls.json",calls)
    write("manifests/ai_generation_manifest.json",dict(episode=51,assets=assets,counts=counts,selected=selection,
          selection_review="See qa/visual_qa.md.",animation="Controlled FFmpeg digital camera moves",
          image_to_video_model=None,
          reference_assets=read("visuals/architectural_reference/reference_manifest.json")))
    write("manifests/asset_provenance.json",dict(episode=51,image_manifest="manifests/ai_generation_manifest.json",
          storyboard="scripts/storyboard.json",voice_provider="Edge TTS at natural rate; recordings logged by the runner",
          soundtrack=["audio/music/eiffel_score.wav","audio/sound_effects/eiffel_foley.wav","audio/music/eiffel_original_mix_bed.wav"],
          text_fonts=["Arial","Noto Sans SC"],rights="manifests/commercial_use.md"))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--register-images",action="store_true")
    args = parser.parse_args()
    make_editorial()
    if args.register_images:
        register_images()

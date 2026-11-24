"""Assemble the 26 original generated plates into a shared picture master."""
import hashlib
import json
import subprocess

from cinematic_ai import camera
from prepare import read, sha, write


def approved_assets(here):
    manifest = read("manifests/ai_generation_manifest.json")
    selection = read("project/selection.json")
    expected = {f"{i:02}" for i in range(1,27)} | {"thumbnail"}
    if manifest["episode"] != 51 or set(selection) != expected:
        raise ValueError("The edit requires 26 selected shots and one thumbnail.")
    records = {asset["id"]:asset for asset in manifest["assets"]}
    directory = (here/"visuals/selected_images").resolve()
    result = {}
    for shot,identifier in selection.items():
        asset = records[identifier]
        path = (here/asset["selected_file"]).resolve()
        if (asset["shot"] != shot or not asset["selected"] or asset["status"] != "APPROVED"
                or not path.is_relative_to(directory) or sha(path) != asset["sha256"]):
            raise ValueError(f"Invalid selected image: {identifier}")
        result[shot] = path,asset
    return result


def valid_clip(common, path, frames):
    if not path.is_file():
        return False
    try:
        video = common.probe(path)["streams"][0]
        return int(video["nb_frames"]) == frames and video["avg_frame_rate"] == "30/1"
    except (KeyError,ValueError,IndexError,OSError,subprocess.CalledProcessError):
        return False


def plate(common, folder, shot, image, asset):
    frames = shot["frames"]
    motion = shot["motion"]
    move = camera("lateral" if motion in ("left", "right") else motion, frames)
    if motion == "left":
        move = move.replace("(0.2+0.6*", "(0.8-0.6*")
    if shot["id"] in ("01", "20", "21"):
        # Move around the existing geometry using overscan, with no generated intermediate terrain.
        progress = f"on/{frames-1}"
        zoom, vertical = {
            "01": ("1.08", f"0.87-0.73*{progress}"),
            "20": (f"1.13-0.08*{progress}", f"0.90-0.80*{progress}"),
            "21": (f"1.09-0.08*{progress}", "0.10"),
        }[shot["id"]]
        move = (f"zoompan=z='{zoom}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*({vertical})':"
                f"d={frames}:s=1080x1920:fps=30")
    picture = ("scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,crop=2160:3840,"
               + move + ",setsar=1,format=yuv420p")
    identity = hashlib.sha256(json.dumps([asset["sha256"],picture]).encode()).hexdigest()[:16]
    target = folder/f"{shot['id']}_{identity}.mp4"
    if valid_clip(common,target,frames):
        return target
    pending = target.with_suffix(".pending.mp4")
    common.ff(["-i",image,"-vf",picture,"-frames:v",frames,"-an","-c:v","libx264","-preset","fast",
               "-crf","18","-pix_fmt","yuv420p","-video_track_timescale","15360",pending])
    if not valid_clip(common,pending,frames):
        raise ValueError(f"Unexpected clip timing: {target.name}")
    pending.replace(target)
    return target


def assemble_picture(here, common, story, approved):
    folder = here/"visuals/animated_shots"
    parts = []
    records = []
    for shot in story:
        image,asset = approved[shot["id"]]
        clip = plate(common,folder,shot,image,asset)
        parts.append(clip)
        records.append(dict(shot=shot["id"],frames=shot["frames"],start=shot["start"],end=shot["end"],
                            motion=shot["motion"],clip=clip.relative_to(here).as_posix(),
                            source=asset["id"],source_sha256=asset["sha256"]))
    listing = here/"project/cache/concat.txt"
    write(listing.relative_to(here),"".join(f"file '{clip.as_posix()}'\n" for clip in parts))
    output = here/"visuals/visual_master/picture_179.mp4"
    output.parent.mkdir(parents=True,exist_ok=True)
    pending = output.with_suffix(".pending.mp4")
    common.ff(["-f","concat","-safe","0","-i",listing,"-c","copy",pending])
    if not valid_clip(common,pending,5370):
        raise ValueError("The master did not produce 5,370 frames at 30 fps.")
    pending.replace(output)
    write("qa/visual_inputs.json",records)
    return output

"""Build and check the undubbed proof from the shared picture and original soundtrack."""
import subprocess

import numpy as np

from render_eiffel import HERE, PICTURE, assert_picture, bilingual_qa, measure_true_peak, production, read, sha, write
from review_candidates import sheet


PREVIEW = HERE/"previews/Episode_51_Eiffel_Tower_Picture_and_Score.mp4"


def sample(path, name, seconds, folder):
    destination = folder/f"{name}.jpg"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{seconds:.9f}","-i",str(path),
                    "-frames:v","1","-update","1",str(destination)],check=True)
    return destination


def check_shot_motion(path, storyboard):
    positions = []
    for shot in storyboard:
        first = round(shot["start"]*30)
        frame_count = shot["frames"]
        positions.extend((first+frame_count//3,first+2*frame_count//3))
    selector = "+".join(f"eq(n\\,{index})" for index in positions)
    raw = subprocess.check_output([
        "ffmpeg","-v","error","-i",str(path),"-vf",f"select={selector},scale=270:480,format=gray",
        "-fps_mode","passthrough","-an","-f","rawvideo","-",
    ])
    pixels = np.frombuffer(raw,dtype=np.uint8).reshape(26,2,480,270).astype(np.float32)
    differences = np.mean(np.abs(pixels[:,1]-pixels[:,0]),axis=(1,2))
    if np.any(differences<=0.10):
        raise ValueError("A sampled shot has negligible visible frame movement.")
    result = [dict(shot=shot["id"],sample_frames=positions[2*i:2*i+2],
                   mean_luma_change=round(float(differences[i]),3))
              for i,shot in enumerate(storyboard)]
    write("qa/motion_sampling.json",dict(scope="Two interior frames in each shot",shots=result))


def main():
    bed = HERE/"audio/music/eiffel_original_mix_bed.wav"
    pending = PREVIEW.with_suffix(".pending.mp4")
    production.ff(["-i",PICTURE,"-i",bed,"-map","0:v:0","-map","1:a:0","-c:v","copy",
                   "-c:a","aac","-b:a","192k","-ar",48000,"-t",179,"-movflags","+faststart",pending])
    info = assert_picture(pending)
    audio = next(stream for stream in info["streams"] if stream["codec_type"]=="audio")
    if (audio["codec_name"]!="aac" or audio["channels"]!=2 or
            float(audio["start_time"])!=0 or float(audio["duration"])!=179):
        raise ValueError("Unexpected audio presentation in the picture-and-score preview.")
    report = bilingual_qa.inspect(pending,black_duration=0)
    report["true_peak_dbtp"] = measure_true_peak(pending)
    pending.replace(PREVIEW)
    proof = HERE/"previews/proofs"
    proof.mkdir(parents=True,exist_ok=True)
    storyboard = read("scripts/storyboard.json")
    check_shot_motion(PREVIEW,storyboard)
    cuts = [sample(PREVIEW,f"shot_{row['id']}",row["start"],proof) for row in storyboard]
    sheet(cuts,"encoded_shot_boundaries",cols=7)
    effect = [sample(PREVIEW,f"panorama_{t:03}",t,proof) for t in (104,111,119,124,127,133)]
    sheet(effect,"encoded_eiffel_climax",cols=3,width=244,height=434)
    covers = sorted((HERE/"thumbnails").glob("Episode_51_??_Thumbnail.png"))
    if len(covers)!=6:
        raise ValueError("Expected all six cover images.")
    sheet(covers,"localized_covers",cols=6,width=175,height=310)
    report.update(file=str(PREVIEW),sha256=sha(PREVIEW),presented_audio_seconds=179,
                  purpose="Undubbed picture, score and effects proof")
    write("qa/picture_and_score_preview.json",report)
    print(f"Validated {PREVIEW.name}.")


if __name__ == "__main__":
    main()

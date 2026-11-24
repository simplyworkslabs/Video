"""Build candidate comparison sheets for editorial review."""
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parents[1]
CANDIDATES = HERE / "visuals/candidate_images"
OUT = HERE / "previews/candidate_review"


def sheet(files, name, cols=6, width=154, height=274):
    if not files:
        return
    OUT.mkdir(parents=True,exist_ok=True)
    args = ["ffmpeg","-hide_banner","-loglevel","error","-y","-filter_complex_threads","4"]
    filters=[]
    grid=[]
    for i,p in enumerate(files):
        args.extend(["-threads","1","-i",str(p)])
        filters.append(f"[{i}:v]scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},"
                       f"setsar=1,drawtext=fontfile='C\\:/Windows/Fonts/arial.ttf':text={p.stem}:"
                       f"x=6:y=6:fontsize=14:fontcolor=white:box=1:boxcolor=black@0.65:boxborderw=3[v{i}]")
        grid.append(f"{(i%cols)*width}_{(i//cols)*height}")
    joined = "".join(f"[v{i}]" for i in range(len(files)))
    filters.append(f"{joined}xstack=inputs={len(files)}:layout={'|'.join(grid)}:fill=black[grid]")
    args += ["-filter_complex",";".join(filters),"-map","[grid]","-frames:v","1","-update","1",str(OUT / f"{name}.jpg")]
    subprocess.run(args,check=True)


if __name__ == "__main__":
    for candidate in (1,2):
        sheet(sorted(CANDIDATES.glob(f"[0-9][0-9]_c{candidate}.png")),f"candidate_{candidate}")
    hero = [p for key in ("05","20","21","thumbnail") for p in sorted(CANDIDATES.glob(f"{key}_c*.png"))]
    sheet(hero,"reveals_and_covers",cols=3,width=224,height=398)

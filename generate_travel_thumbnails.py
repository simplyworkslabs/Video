"""Make the four city-labeled covers from each episode's existing artwork."""

import argparse
from hashlib import file_digest
from io import BytesIO
import json
import math
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile

from PIL import Image, ImageDraw, ImageFont, ImageOps
from PIL.PngImagePlugin import PngInfo


ROOT = Path(__file__).resolve().parent
DESTINATIONS = (
    "Munich", "Budapest", "Berlin", "London", "Rome", "Zurich", "Edinburgh",
    "Lisbon", "Madrid", "Istanbul", "New_York_City", "Washington_DC", "Las_Vegas",
)
LANGUAGES = {
    "en-US": ("English", "EN"),
    "de-DE": ("German", "DE"),
    "zh-CN": ("Simplified-Chinese", "ZH"),
    "ru-RU": ("Russian", "RU"),
}
SIZE = (1080, 1920)
FONTS = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
ARTWORK_CREDITS = ("Artist", "Source", "License")
THUMBNAIL_MARKER = "Travel city cover v1"


def checksum(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def read_editions(destinations=DESTINATIONS, selected_locale=None):
    editions = []
    for city in destinations:
        episode = ROOT / "output" / city
        output = episode / "output"
        for locale, (language, code) in LANGUAGES.items():
            if selected_locale is not None and locale != selected_locale:
                continue
            source = episode / "languages" / locale / "thumbnail-text-free.png"
            metadata = source.with_name("publishing.json")
            title = json.loads(metadata.read_text(encoding="utf-8-sig"))["title"]
            name = re.split(r"｜|\s+[—–]\s+", title, maxsplit=1)[0].strip()
            if not name or name == title:
                raise ValueError(f"Could not find the city name in {metadata}.")
            videos = sorted(output.glob(f"*_{code}.mp4"))
            if len(videos) != 1:
                raise ValueError(f"Expected one final {code} video under {output}.")
            target = output / language / "thumbnail.png"
            editions.append((city, locale, name, source, videos[0], target))
    return editions


def cover_background(source, city):
    if city == "Las_Vegas":
        archive = ROOT / "output" / city
        records = archive / "assets" / "authentic" / "loc-source-records.json"
        photo = json.loads(records.read_text(encoding="utf-8-sig"))["strip-dusk"]
        path = archive / photo["path"]
        if checksum(path) != photo["sha256"]:
            raise ValueError(f"Archive photograph changed: {path}")
        with Image.open(path) as original:
            background = ImageOps.fit(original.convert("RGB"), SIZE,
                                      method=Image.Resampling.LANCZOS, centering=(.32, .5))
            info = {
                "Artist": photo["creator"],
                "Source": photo["source_url"],
                "License": photo["license_url"],
                "Description": f'{photo["attribution"]}. {photo["license"]}. Portrait crop.',
                "icc_profile": original.info.get("icc_profile"),
            }
        return background, info
    with Image.open(source) as original:
        if original.size != SIZE:
            raise ValueError(f"Unexpected cover dimensions for {source}: {original.size}")
        return original.convert("RGB"), original.info.copy()


def render_cover(source, city_name, city, locale):
    width, height = SIZE
    baseline = round(height * (.85 if city == "Lisbon" else .77))
    font_path = FONTS / ("msyhbd.ttc" if locale == "zh-CN" else "segoeuib.ttf")
    font = ImageFont.truetype(str(font_path), 132)
    text_width = font.getlength(city_name)
    if text_width > width - 165:
        size = math.floor(font.size * (width - 165) / text_width)
        font = ImageFont.truetype(str(font_path), size)
    unknown = bytes(font.getmask("\U0010ffff"))
    if any(bytes(font.getmask(char)) == unknown for char in set(city_name) if not char.isspace()):
        raise ValueError(f"Missing font glyph for {city_name}.")

    background, source_info = cover_background(source, city)

    shade = Image.new("L", (1, height))
    shade.putdata([round(176 * math.exp(-((y - baseline) / 290) ** 2)) for y in range(height)])
    cover = Image.composite(Image.new("RGB", SIZE), background, shade.resize(SIZE))
    draw = ImageDraw.Draw(cover)
    draw.text((width / 2, baseline), city_name, anchor="mm",
              font=font, fill="#fff8e8", stroke_width=2, stroke_fill="#181817")

    metadata = PngInfo()
    for field in ARTWORK_CREDITS:
        if field in source_info:
            metadata.add_itxt(field, source_info[field])
    metadata.add_itxt("Title", city_name)
    metadata.add_itxt("Language", locale)
    metadata.add_itxt("Generator", THUMBNAIL_MARKER)
    original_description = source_info.get("Description", "")
    metadata.add_itxt("Description", f"{original_description} Localized city name added.".strip())
    result = BytesIO()
    cover.save(result, format="PNG", pnginfo=metadata, icc_profile=source_info.get("icc_profile"))
    payload = result.getvalue()
    with Image.open(BytesIO(payload)) as check:
        check.load()
        if check.size != SIZE or check.info.get("Title") != city_name:
            raise RuntimeError(f"Could not verify the generated cover for {city_name}.")
        if any(check.info.get(k) != source_info.get(k) for k in ARTWORK_CREDITS):
            raise RuntimeError(f"Photo credits changed for {city_name}.")
    return payload


def install_cover(target, payload):
    if target.exists():
        if target.read_bytes() == payload:
            return "verified"
        with Image.open(target) as old_cover:
            if old_cover.info.get("Generator") != THUMBNAIL_MARKER:
                raise FileExistsError(f"An existing cover already occupies {target}.")
    target.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=target.parent, prefix="thumbnail-", suffix=".pending", delete=False) as stream:
        pending = Path(stream.name)
        stream.write(payload)
    try:
        pending.replace(target)
    finally:
        pending.unlink(missing_ok=True)
    return "written"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--city", choices=(*DESTINATIONS, "Barcelona", "Florence", "Chicago", "San_Francisco", "Athens", "Venice", "Amsterdam", "Copenhagen", "Stockholm", "Vienna", "Prague", "Paris", "Dublin", "Sydney"),
                        help="Rebuild only this destination.")
    parser.add_argument("--language", choices=LANGUAGES, help="Rebuild only this language.")
    options = parser.parse_args()
    destinations = (options.city,) if options.city else tuple(
        city for city in DESTINATIONS if (ROOT / "output" / city).is_dir()
    )
    if not destinations:
        parser.error("No default destination projects exist. Use --city to select a project.")
    editions = read_editions(destinations, options.language)
    checked_inputs = {p: checksum(p) for row in editions for p in (row[3], row[4])}
    for city, locale, name, source, _, target in editions:
        status = install_cover(target, render_cover(source, name, city, locale))
        print(f"{status.capitalize()} {target.relative_to(ROOT)}", flush=True)
    for path, digest in checked_inputs.items():
        if checksum(path) != digest:
            raise RuntimeError(f"An input changed during thumbnail generation: {path}")
    print(f"Verified {len(editions)} thumbnails across {len(destinations)} destinations. "
          "Source artwork and MP4s match their original hashes.", flush=True)


if __name__ == "__main__":
    main()

"""Local image evidence. No network, metadata export or semantic similarity score."""

import argparse, json, warnings
from pathlib import Path
from PIL import Image, ImageOps, ImageStat, ImageChops

Image.MAX_IMAGE_PIXELS = 24000000
warnings.simplefilter("error", Image.DecompressionBombWarning)


def load(path):
    if not path.is_file() or path.stat().st_size > 32 * 1024**2:
        raise ValueError("Expected a local still image up to 32 MiB")
    with Image.open(path, formats=["PNG", "JPEG", "WEBP"]) as src:
        if getattr(src, "is_animated", False):
            raise ValueError("Select a single frame first")
        img = ImageOps.exif_transpose(src).convert("RGBA")
        size = img.size
        img.thumbnail((768, 768), Image.Resampling.LANCZOS)
        if min(img.size) < 12:
            raise ValueError("Image too narrow for region analysis")
        return (
            Image.alpha_composite(Image.new("RGBA", img.size, "white"), img).convert(
                "RGB"
            ),
            size,
        )


def stats(im):
    gray = im.convert("L")
    w, h = im.size
    st = ImageStat.Stat(gray)

    def delta(dx, dy):
        return ImageStat.Stat(
            ImageChops.difference(
                gray.crop((dx, dy, w, h)), gray.crop((0, 0, w - dx, h - dy))
            )
        ).mean[0]

    return {
        "mean_luma": round(st.mean[0], 2),
        "luma_sd": round(st.stddev[0], 2),
        "local_variation": round((delta(1, 0) + delta(0, 1)) / 2, 2),
    }


def regions(im):
    w, h = im.size
    for y in range(3):
        for x in range(3):
            yield im.crop((x * w // 3, y * h // 3, (x + 1) * w // 3, (y + 1) * h // 3))


def describe(im, size):
    q = im.quantize(8)
    p = q.getpalette()
    w, h = im.size
    return {
        "source_size": size,
        "sample_size": im.size,
        "palette": [
            {
                "hex": "#%02x%02x%02x" % tuple(p[3 * i : 3 * i + 3]),
                "share": round(n / (w * h), 5),
            }
            for n, i in sorted(q.getcolors(), reverse=True)
        ],
        "regions": [stats(r) for r in regions(im)],
    }


def probe(path, compare=None):
    im, size = load(path)
    out = {
        "reference": describe(im, size),
        "limits": "3x3 row-major from top left. White matte, approximate RGB, no ICC conversion. Luma and variation are 0..255 pixel statistics, not materials or style judgments.",
    }
    if compare:
        b, s = load(compare)
        out["candidate"] = describe(b, s)
        if size[0] * s[1] != size[1] * s[0]:
            raise ValueError("Match aspect ratio first; no implicit stretching")
        diff = ImageChops.difference(im, b.resize(im.size, Image.Resampling.LANCZOS))
        out["regional_rgb_mae"] = [
            round(sum(ImageStat.Stat(r).mean) / 3, 3) for r in regions(diff)
        ]
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("image", type=Path)
    a.add_argument("--compare", type=Path)
    args = a.parse_args()
    print(json.dumps(probe(args.image, args.compare), indent=2))

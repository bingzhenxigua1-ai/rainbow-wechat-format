#!/usr/bin/env python3
"""Stitch WeChat compatible cover regions into one 1283x383 image."""

from __future__ import annotations

import argparse
from io import BytesIO
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError as exc:  # pragma: no cover - environment dependent
    raise SystemExit("缺少 Pillow，请使用带 Pillow 的 Python 环境运行。") from exc


LEFT_SIZE = (900, 383)
RIGHT_SIZE = (383, 383)
FINAL_SIZE = (1283, 383)


def fit_cover(path: Path, size: tuple[int, int]) -> Image.Image:
    with Image.open(path) as source:
        image = ImageOps.exif_transpose(source).convert("RGBA")
    background = Image.new("RGB", image.size, "white")
    background.paste(image, mask=image.getchannel("A"))
    return ImageOps.fit(background, size, method=Image.Resampling.LANCZOS)


def encode_cover(image: Image.Image, path: Path, max_kb: int | None) -> bytes:
    fmt = Image.registered_extensions().get(path.suffix.lower())
    if not fmt:
        raise ValueError(f"无法识别输出格式 {path.suffix!r}")
    if max_kb is None:
        buf = BytesIO()
        image.save(buf, format=fmt)
        return buf.getvalue()
    if max_kb < 1 or fmt not in ("JPEG", "PNG"):
        raise ValueError("--max-kb 需要正整数，限 JPG 或 PNG 输出。")
    limit = max_kb * 1000
    # Only adjust JPEG quality. Never shrink the two regions to meet a byte limit.
    options = [{"optimize": True}]
    if fmt == "JPEG":
        options = [{"quality": q, "optimize": True} for q in range(95, 14, -5)]
    for params in options:
        buf = BytesIO()
        image.save(buf, format=fmt, **params)
        if buf.tell() <= limit:
            return buf.getvalue()
    raise ValueError(f"当前格式和质量范围无法满足 {limit} B 上限，未写入文件。")


def stitch(
    left_path: Path, right_path: Path, output_path: Path, *, max_kb: int | None = None
) -> None:
    if output_path.exists() and any(output_path.samefile(p) for p in (left_path, right_path)):
        raise ValueError("输出文件与输入图相同，请另选输出路径。")
    canvas = Image.new("RGB", FINAL_SIZE, "white")
    canvas.paste(fit_cover(left_path, LEFT_SIZE), (0, 0))
    canvas.paste(fit_cover(right_path, RIGHT_SIZE), (LEFT_SIZE[0], 0))
    data = encode_cover(canvas, output_path, max_kb)
    with Image.open(BytesIO(data)) as check:
        check.load()
        if check.size != FINAL_SIZE:
            raise ValueError(f"编码后尺寸为 {check.size}，应为 {FINAL_SIZE}")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(data)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left", type=Path, help="左侧 900x383 大封面图片")
    parser.add_argument("right", type=Path, help="右侧 383x383 小封面图片")
    parser.add_argument("--output", type=Path, required=True, help="输出 1283x383 拼接图")
    parser.add_argument("--max-kb", type=int, help="可选的文件大小上限，每 KB 计 1000 字节")
    args = parser.parse_args()
    output = args.output.expanduser().resolve()
    try:
        stitch(args.left.expanduser(), args.right.expanduser(), output, max_kb=args.max_kb)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"已生成 {output}，{FINAL_SIZE[0]}x{FINAL_SIZE[1]}，{output.stat().st_size} B")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

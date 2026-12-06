#!/usr/bin/env python3
"""Run the BuildVision site-hazard detector with onnxruntime alone (no torch, no ultralytics).

    pip install onnxruntime numpy pillow
    python predict_onnx.py site.jpg [--conf 0.35] [--out boxes.jpg]

Prints one line per detection and, with --out, writes the image with boxes drawn.
"""
from __future__ import annotations

import argparse
import json
import pathlib

import numpy as np
import onnxruntime as ort
from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
CONFIG = json.loads((HERE / "config.json").read_text())
CLASSES = CONFIG["classes"]
SIZE = CONFIG["imgsz"]


def letterbox(image: Image.Image, size: int):
    scale = min(size / image.width, size / image.height)
    w, h = round(image.width * scale), round(image.height * scale)
    dx, dy = (size - w) // 2, (size - h) // 2
    canvas = Image.new("RGB", (size, size), (114, 114, 114))
    canvas.paste(image.resize((w, h), Image.BILINEAR), (dx, dy))
    return np.asarray(canvas, dtype=np.float32).transpose(2, 0, 1)[None] / 255.0, scale, dx, dy


def iou(a, b):
    x1, y1 = max(a[0], b[0]), max(a[1], b[1])
    x2, y2 = min(a[2], b[2]), min(a[3], b[3])
    inter = max(0.0, x2 - x1) * max(0.0, y2 - y1)
    union = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter
    return inter / union if union > 0 else 0.0


def detect(session, image: Image.Image, conf: float = 0.35, iou_threshold: float = 0.45):
    x, scale, dx, dy = letterbox(image.convert("RGB"), SIZE)
    out = session.run(None, {session.get_inputs()[0].name: x})[0][0]   # [4 + classes, anchors]
    scores = out[4:]
    cls = scores.argmax(0)
    best = scores.max(0)
    keep = best >= conf
    boxes = []
    for cx, cy, w, h, c, s in zip(*out[:4, keep], cls[keep], best[keep]):
        x1, y1 = (cx - w / 2 - dx) / scale, (cy - h / 2 - dy) / scale
        x2, y2 = (cx + w / 2 - dx) / scale, (cy + h / 2 - dy) / scale
        boxes.append((float(s), int(c), [float(x1), float(y1), float(x2), float(y2)]))
    kept = []
    for s, c, b in sorted(boxes, reverse=True):   # class-aware NMS
        if all(k[1] != c or iou(k[2], b) <= iou_threshold for k in kept):
            kept.append((s, c, b))
    return [{"label": CLASSES[c], "score": round(s, 3), "box_xyxy": [round(v, 1) for v in b]} for s, c, b in kept]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--conf", type=float, default=0.35)
    ap.add_argument("--out")
    args = ap.parse_args()
    session = ort.InferenceSession(str(HERE / CONFIG["onnx"]), providers=["CPUExecutionProvider"])
    image = Image.open(args.image)
    detections = detect(session, image, args.conf)
    for d in detections:
        print(f"{d['label']:<16} {d['score']:.2f}  {d['box_xyxy']}")
    if args.out:
        draw = ImageDraw.Draw(image := image.convert("RGB"))
        for d in detections:
            bad = d["label"].startswith("no-")
            draw.rectangle(d["box_xyxy"], outline=(230, 50, 50) if bad else (40, 180, 90), width=3)
            draw.text((d["box_xyxy"][0] + 3, d["box_xyxy"][1] + 2), f"{d['label']} {d['score']:.2f}", fill=(255, 255, 255))
        image.save(args.out)


if __name__ == "__main__":
    main()

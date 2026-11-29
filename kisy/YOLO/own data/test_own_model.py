#!/usr/bin/env python3
"""Step 4 - test the trained model live on the webcam.

Run from the yolo/ folder:  venv/bin/python "own data/test_own_model.py"
Press q (or Esc) in the video window to quit.

Options:
    --weights PATH   model to load (default: runs/train/weights/best.pt)
    --camera N       webcam index (default: 0)
    --conf F         confidence threshold (default: 0.25)
    --imgsz N        inference size (default: 640)
    --no-show        run without a window (headless), Ctrl+C to stop
"""
import argparse
import sys
from pathlib import Path

from ultralytics import YOLO

ROOT = Path(__file__).resolve().parent


def parse_args():
    ap = argparse.ArgumentParser(description="Live webcam test of the trained model")
    ap.add_argument("--weights", default=str(ROOT / "runs" / "train" / "weights" / "best.pt"))
    ap.add_argument("--camera", type=int, default=0)
    ap.add_argument("--conf", type=float, default=0.25)
    ap.add_argument("--imgsz", type=int, default=640)
    ap.add_argument("--no-show", action="store_true")
    return ap.parse_args()


def main():
    args = parse_args()

    weights = Path(args.weights)
    if not weights.exists():
        sys.exit(f"! weights not found: {weights}\n"
                 f"  train first: venv/bin/python \"own data/train_own_model.py\"")

    try:
        import cv2
    except ImportError:
        sys.exit("! opencv is missing, install it: venv/bin/pip install opencv-python")

    model = YOLO(str(weights))
    print(f"model: {weights}")
    print(f"classes: {model.names}")

    cap = cv2.VideoCapture(args.camera)
    if not cap.isOpened():
        sys.exit(f"! cannot open camera {args.camera}\n"
                 f"  try another index with --camera 1, or allow camera access for your terminal")

    print("webcam running - press q in the window to quit" if not args.no_show
          else "webcam running - press Ctrl+C to quit")
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                print("! frame grab failed, stopping")
                break

            result = model(frame, conf=args.conf, imgsz=args.imgsz, verbose=False)[0]

            if not args.no_show:
                cv2.imshow("own model - press q to quit", result.plot())
                if cv2.waitKey(1) & 0xFF in (ord("q"), 27):
                    break
    except KeyboardInterrupt:
        pass
    finally:
        cap.release()
        if not args.no_show:
            cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

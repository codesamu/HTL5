# HTL5

Fifth-year HTL (*5AHEL*) coursework: subject notes, an analog equalizer, and YOLOv8 exercises.

```
Obsidian-5AHEL/   Obsidian vault – one folder per subject (11 subjects, 50 notes)
HWE/Equalizer/    KiCad 10 – three-band audio equalizer with summing stage
kisy/YOLO/        YOLOv8 – COCO subset, own bottle/pen model, webcam demos
```

## Notes

Open `Obsidian-5AHEL/` as a vault. `5AHEL.md` links to every subject; each subject note
links to its topics and to the files in its `Dateien/` folder.

Subjects: Mathe, Deutsch, DIC, FSST, Labor, KSN, HWE, MTRS, English, Religion, Wirtschaft.

## Equalizer

Hierarchical KiCad 10 schematic. Input splits into high-pass (passive RLC), low-pass and
band-pass branches (`U1`, `U2` = TL072), added back by a summing stage (`U3`, `Rs1`–`Rs4`).

- 29 BOM items: 3 × TL072, 14 resistors, 8 capacitors, one 1.94 mH inductor, sources.
- `Equalizer.wbk` – ngspice AC sweep `.ac dec 100 100 100k`.
- Needs the school's `PCM_InHouse_Libary` / `…_Footprints` libraries.
- ERC: 12 violations, mostly unconnected pins and unplaced second op-amp units.
- No layout yet; `.kicad_pcb` is empty.

## YOLO

| Dataset | Classes | Train / Val |
| --- | --- | --- |
| `school_objects/` | bottle, cell phone, cup, book, laptop, scissors | 1500 / 1045 |
| `own data/dataset/` | bottle, pen | 806 / 201 |

```bash
cd kisy/YOLO
python3 -m venv venv && source venv/bin/activate
pip install ultralytics opencv-python

python download_dataset.py          # rebuild school_objects/ (absent from git)
python train.py                     # -> runs/detect/school_objects/weights/best.pt
python custom_webcam.py             # webcam demo, trained model
python webcamp.py                   # webcam demo, pretrained, person only

python "own data/prepare_dataset.py"
python "own data/train_own_model.py"      # -> own data/runs/train/weights/best.pt
python "own data/test_own_model.py" --camera 0 --conf 0.25
```

## Not in git

`school_objects/images/`, `school_objects/labels/`, `venv/`, `*.pt`, `runs/`, the raw
`.MOV`/`.MP4` videos (frames are committed), `fiftyone/`, and Obsidian's workspace files.
Rebuild them with the scripts above.

## Known issues

- Both `data.yaml` files contain a hard-coded `/Users/samuelfronthaler/HTL5/…` path — edit
  it after cloning.
- `HWE/Equalizer/.history` is committed as an embedded git repo (editor history).
- The `.gitignore` video patterns use `kisy/yolo/…`; they only match on a case-insensitive
  macOS filesystem.

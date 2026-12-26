# Repo instructions

This repo is the 5AHEL schoolwork folder: the Obsidian school vault (`Obsidian-5AHEL/`),
the HWE hardware projects (`HWE/`), and the KISY NLP and YOLO exercises (`kisy/`).
These instructions follow the machine-wide vault file at `~/notes/context/AGENTS.md`,
adapted for this repo.

## 1. Read before answering

Also look into `~/notes/context` for more context about everything. It is the personal
knowledge vault for this machine — homelab, hardware, design, code projects, writing.
Start at `~/notes/context/Home.md` and use `code_search` there. If a fact there
contradicts this repo, trust the repo for this repo and the vault for the rest.

The README and the notes describe the setup. Look first:

1. `README.md` — layout, how to rebuild the YOLO datasets, and known issues.
2. `Obsidian-5AHEL/5AHEL.md` — subject index, one link per subject (and `MISS` for
   the Diplomarbeit).
3. The subject note (`Mathe.md`, `HWE.md`, `KSN.md`, …) — links the topics and the
   files in its `Dateien/` folder.
4. The topic note itself. Notes are short and single-topic.

Folders: `Obsidian-5AHEL/<Fach>/`, `HWE/Equalizer/`, `HWE/Signalaufbereiter/`,
`kisy/NLP/`, `kisy/YOLO/`.

If a note exists, it wins over your assumption. If a note contradicts what you see in
the files or on the box, fix the note.

## 2. Update it in the same session

Any non-trivial work, finding, or decision gets written down before the session ends.
Same for corrections: if a stored fact is wrong, edit the note now.

House rules when writing:

- **One topic per note, ~100 lines max.** Past that, split by theme: the parent keeps the
  overview and a link table, the detail moves to siblings.
- **Unique filenames.** Wikilinks resolve by name, so a duplicate name captures every
  link. Name new notes `<Thema>.md` without repeating a name that exists elsewhere.
- **Link both ways.** A new note is linked from its subject note in the same pass it is
  written.
- **Frontmatter** on every note: `tags:`. Keep the vault's YAML style.
- **School notes are in German.** Match the language of the subject note you edit.
  Attachments go in that subject's `Dateien/` folder.
- **Tables for data, prose for judgement.** Don't mix them.
- **Units in `mm`** unless stated, including trace widths.
- **"Verified" means checked** against a file on this machine, a command, or a datasheet —
  not recalled. Put the command or path in the note.
- **Style:** short declarative sentences, no filler, no emoji in notes.

## 3. Never put secrets in the repo

The repo is pushed to GitHub (https://github.com/codesamu/HTL5.git). No passwords,
PSKs, API keys, tokens, or private keys in any note or file. Web logins are in the
browser's password store, SSH keys and passphrases in Bitwarden, and
`~/notes/context/Credentials.md` is the index of what exists and where. If a secret
ever lands in a file, remove it and tell the user which credential to rotate.

## 4. Back it up to GitHub after changing it

Commit and push whenever the repo changes:

```bash
git add -A
git commit -m "…"      # what changed and why, lowercase, short
git push origin main
```

- **Never rewrite history** (no `push --force`, no rebase of pushed commits) to remove
  a leaked secret — rotate the credential instead.
- Commit message style from the log: short lowercase words, e.g. `hwe fachnotiz`,
  `ksn + mathe`, `mtrs`, `packet tracer`.
- **Every commit must list Codebuff as co-author.** End the commit message with:

  ```
  🤖 Generated with Codebuff
  Co-Authored-By: Codebuff <noreply@codebuff.com>
  ```

- `.DS_Store`, `venv/`, `*.pt`, `runs/`, the raw YOLO videos, the YOLO dataset images
  and labels, and Obsidian `workspace*.json` / `.trash/` are gitignored on purpose.
- Rebuild the ignored YOLO data with `kisy/YOLO/download_dataset.py` (see README).

## 5. Quick facts, and where the detail lives

| Fact | Where |
|---|---|
| Subject index, one folder per subject | `Obsidian-5AHEL/5AHEL.md` |
| Equalizer: KiCad 10, hierarchical, 3× TL072, 29 BOM items, no layout yet | `HWE/Equalizer/` |
| Signalaufbereiter: noise filter + Schmitt trigger → ESP32 GPIO | `HWE/Signalaufbereiter/` |
| HWE needs the school's `PCM_InHouse_Libary` / `…_Footprints` libraries | `README.md` |
| YOLO datasets and scripts (`download_dataset.py`, `train.py`) | `kisy/YOLO/` |
| Model checkpoints (`*.pt`), training runs (`runs/`), `venv/` are not in git | `.gitignore` |
| Both `data.yaml` files hard-code `/Users/samuelfronthaler/HTL5/…` | `README.md` |
| Open items and accepted risks | `README.md` → Known issues |

---

This file is agent configuration, not a note: it has no frontmatter, belongs to no MOC,
and is linked from nothing.

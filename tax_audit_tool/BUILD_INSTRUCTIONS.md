# Build Instructions – Tax Audit Tool (.exe)

## Prerequisites

- Python 3.10+ (64-bit recommended)
- pip

## Step 1 – Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux
```

## Step 2 – Install Dependencies

```bash
pip install PyQt5 pyinstaller
```

## Step 3 – (Optional) Add Icon

Place your `.ico` file at `assets/icon.ico`.
If you don't have one, remove the `icon=` line from `build.spec`.

## Step 4 – Build Single EXE

### Option A: Using the spec file (recommended)

```bash
cd tax_audit_tool
pyinstaller build.spec
```

### Option B: One-liner command

```bash
pyinstaller --onefile --windowed --name TaxAuditTool \
  --icon assets/icon.ico \
  --add-data "samples;samples" \
  --add-data "assets;assets" \
  --hidden-import PyQt5.QtWidgets \
  --hidden-import PyQt5.QtCore \
  --hidden-import PyQt5.QtGui \
  main.py
```

> On Windows use semicolons (`;`) in `--add-data`.
> On Linux/macOS use colons (`:`).

## Step 5 – Find the EXE

Output is at:
```
dist\TaxAuditTool.exe
```

## Step 6 – Test

Run `TaxAuditTool.exe` — it requires no installation, runs fully offline.

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| `ModuleNotFoundError: PyQt5` | Run `pip install PyQt5` in the active venv |
| EXE opens then closes | Remove `--windowed` flag to see console errors |
| Large EXE size | Normal for PyQt5 (~50-80 MB); use UPX flag (`--upx-dir`) to compress |
| `RecursionError` during build | Add `import sys; sys.setrecursionlimit(5000)` to main.py |

---

## Directory Structure

```
tax_audit_tool/
├── main.py                   ← Entry point
├── build.spec                ← PyInstaller spec
├── requirements.txt
├── version_info.txt          ← Windows EXE metadata
├── assets/
│   └── icon.ico              ← Application icon (optional)
├── ui/
│   ├── main_window.py        ← Main window
│   ├── form_base.py          ← Base form (save/load/generate)
│   ├── form_3ca_ui.py        ← Form 3CA UI
│   ├── form_3cb_ui.py        ← Form 3CB UI
│   ├── form_3cd_ui.py        ← Form 3CD clause navigator
│   └── widgets.py            ← Reusable widgets
├── validation/
│   └── validators.py         ← PAN, date, amount validators
├── json_builder/
│   ├── schema_3ca.py         ← 3CA JSON builder
│   ├── schema_3cb.py         ← 3CB JSON builder
│   └── schema_3cd.py         ← 3CD JSON builder (44 clauses)
├── utils/
│   └── autofill.py           ← Auto-fill helper
└── samples/
    ├── sample_3ca.json
    ├── sample_3cb.json
    └── sample_3cd.json
```

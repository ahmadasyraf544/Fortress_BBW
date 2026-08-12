#!/usr/bin/env python3
"""
LabelImg Runner Script for Manual Annotation (YOLO Format)
-----------------------------------------------------------
Skrip ini membantu melancarkan LabelImg secara terus dengan tetapan 
predefined classes & folder imej yang betul.
"""

import sys
import os
import shutil
import subprocess
import argparse
from pathlib import Path

# Memastikan output terminal Windows menyokong UTF-8
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

def main():
    parser = argparse.ArgumentParser(description="Peluncur Automatik LabelImg")
    parser.add_argument("--user", type=str, default=None, choices=["ruben", "jezz", "oii"], help="Nama ahli pasukan (ruben / jezz / oii)")
    parser.add_argument("--images", type=str, default=None, help="Folder gambar (default: data/images)")
    parser.add_argument("--classes", type=str, default=None, help="Fail kelas (default: data/predefined_classes.txt)")
    parser.add_argument("--labels", type=str, default=None, help="Folder label output (default: data/labels)")
    args = parser.parse_args()

    # Tentukan root directory bagi workspace ini
    script_dir = Path(__file__).resolve().parent
    data_dir = script_dir / "data"

    if args.user:
        user_name = args.user.lower()
        images_dir = data_dir / "images" / user_name
        labels_dir = data_dir / "labels" / user_name
    else:
        images_dir = Path(args.images) if args.images else data_dir / "images"
        labels_dir = Path(args.labels) if args.labels else data_dir / "labels"

    classes_file = Path(args.classes) if args.classes else data_dir / "predefined_classes.txt"

    # Jika tiada user / args.images specified, tetapi subfolder user / train wujud
    if not args.user and not args.images:
        if (images_dir / "ruben").exists():
            print("[INFO] Pilihan ahli pasukan dikesan (ruben, jezz, oii).")
            print("Gunakan flag --user ruben / jezz / oii atau jalankan fail batch run_<nama>.bat.")
        elif (images_dir / "train").exists():
            images_dir = images_dir / "train"
            labels_dir = labels_dir / "train"

    # Pastikan folder wujud
    images_dir.mkdir(parents=True, exist_ok=True)
    labels_dir.mkdir(parents=True, exist_ok=True)

    if not classes_file.exists():
        print(f"[Ralat] Fail predefined_classes.txt tidak dijumpai di: {classes_file}")
        sys.exit(1)

    print("==================================================")
    print("      PELUNCUR ANNOTATION MANUAL - LABELIMG      ")
    print("==================================================")
    print(f"📁 Folder Gambar  : {images_dir}")
    print(f"📄 Fail Classes   : {classes_file}")
    print(f"💾 Folder Labels  : {labels_dir}")
    print("--------------------------------------------------")
    print("📌 PERINGATAN PENTING:")
    print("1. Di dalam LabelImg, pastikan format ditukar ke [YOLO] (bukan PascalVOC).")
    print("2. Tekan [Change Save Dir] dan pilih folder labels di atas jika belum terpilih.")
    print("3. Gunakan Shortcut Keyboard:")
    print("   - 'W' : Buat Bounding Box baru")
    print("   - 'D' : Gambar Seterusnya (Next)")
    print("   - 'A' : Gambar Sebelumnya (Prev)")
    print("   - 'Ctrl + S' : Simpan Label")
    print("==================================================\n")

    # Cari executable labelimg
    labelimg_bin = shutil.which("labelImg") or shutil.which("labelimg")

    # Jika menggunakan venv Python, cuba jalankan sebagai modul python jika executable direct tiada
    if labelimg_bin:
        cmd = [labelimg_bin, str(images_dir), str(classes_file), str(labels_dir)]
    else:
        cmd = [sys.executable, "-m", "labelImg", str(images_dir), str(classes_file), str(labels_dir)]

    try:
        subprocess.run(cmd, check=True)
    except FileNotFoundError:
        print("[Ralat] labelImg belum dipasang!")
        print("Sila jalankan perintah berikut dalam terminal VSCode terlebih dahulu:")
        print("\n    pip install -r requirements.txt\n")
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        # Jika keluar biasa (user close window), selalunya exit code 0/non-zero
        pass
    except Exception as e:
        print(f"[Ralat] Gagal melancarkan labelImg: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

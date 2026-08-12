#!/usr/bin/env python3
"""
Skrip Pembahagian Dataset untuk Pasukan (RUBEN, JEZZ, OII)
-----------------------------------------------------------
Skrip ini mengagihkan 4,504 imej & label secara seimbang (equal split)
kepada 3 orang ahli pasukan di dalam folder:
- data/images/ruben  &  data/labels/ruben
- data/images/jezz   &  data/labels/jezz
- data/images/oii    &  data/labels/oii
"""

import sys
import os
import shutil
import math
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

def main():
    workspace_dir = Path(__file__).resolve().parent
    data_dir = workspace_dir / "data"
    src_img_dir = data_dir / "images"
    src_lbl_dir = data_dir / "labels"

    team_members = ["ruben", "jezz", "oii"]

    print("==================================================")
    print("      PEMBAHAGIAN DATASET PASUKAN (3 AHIL)       ")
    print("==================================================")
    print(f"📌 Ahli Pasukan : {', '.join([m.upper() for m in team_members])}")
    print("--------------------------------------------------")

    # Kumpul semua imej dari data/images (termasuk train/val atau root)
    image_files = []
    for ext in ("*.jpg", "*.jpeg", "*.png"):
        image_files.extend(list(src_img_dir.rglob(ext)))

    # Tapis supaya elak kumpul balik fail dari folder ahli yang dah split
    image_files = [
        f for f in image_files 
        if not any(m in f.parts for m in team_members)
    ]

    # Susun mengikut nama fail untuk konsistensi
    image_files.sort(key=lambda x: x.name)
    total_imgs = len(image_files)

    print(f"[*] Jumlah Imej Sedia Ada : {total_imgs}")

    if total_imgs == 0:
        print("[!] Tiada gambar induk dijumpai untuk dibahagikan. Gambar mungkin sudah dibahagikan sebelum ini.")
        return

    # Kira saiz bahagian setiap ahli
    chunk_size = math.ceil(total_imgs / len(team_members))
    print(f"[*] Anggaran Imej per Ahli : ~{chunk_size} imej\n")

    summary = {}

    for idx, member in enumerate(team_members):
        start_i = idx * chunk_size
        end_i = min((idx + 1) * chunk_size, total_imgs)
        member_imgs = image_files[start_i:end_i]

        dst_img_user = src_img_dir / member
        dst_lbl_user = src_lbl_dir / member
        dst_img_user.mkdir(parents=True, exist_ok=True)
        dst_lbl_user.mkdir(parents=True, exist_ok=True)

        copied_img_count = 0
        copied_lbl_count = 0

        for img_path in member_imgs:
            # Pindahkan/Salin imej
            target_img = dst_img_user / img_path.name
            shutil.move(str(img_path), str(target_img))
            copied_img_count += 1

            # Cari label padanan
            lbl_name = img_path.stem + ".txt"
            # Cari label di bawah src_lbl_dir
            possible_lbl = list(src_lbl_dir.rglob(lbl_name))
            # Elak label yang dah dalam folder user
            possible_lbl = [l for l in possible_lbl if not any(m in l.parts for m in team_members)]

            if possible_lbl:
                lbl_src = possible_lbl[0]
                target_lbl = dst_lbl_user / lbl_name
                shutil.move(str(lbl_src), str(target_lbl))
                copied_lbl_count += 1

        summary[member] = (copied_img_count, copied_lbl_count)
        print(f"[+] {member.upper():<7} -> {copied_img_count} Imej | {copied_lbl_count} Labels")

    # Bersihkan folder kosong train/val jika ada
    for sub in ["train", "val"]:
        t_img = src_img_dir / sub
        t_lbl = src_lbl_dir / sub
        if t_img.exists() and not any(t_img.iterdir()):
            t_img.rmdir()
        if t_lbl.exists() and not any(t_lbl.iterdir()):
            t_lbl.rmdir()

    print("\n==================================================")
    print("✅ PEMBAHAGIAN BERJAYA SELESAI!")
    print("==================================================")
    for member, (i_cnt, l_cnt) in summary.items():
        print(f"  • {member.upper():<7} : data/images/{member} ({i_cnt} imej) & data/labels/{member} ({l_cnt} labels)")
    print("==================================================\n")

if __name__ == "__main__":
    main()

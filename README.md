# 🏷️ LabelImg Manual Annotation Workspace (YOLO Format)

A complete and user-friendly workspace for **manual image annotation** for the Maritime Ship / Boat Detection Project (YOLO Format) using **LabelImg** directly inside VSCode.

The existing dataset (4,504 images) has been **equally partitioned among 3 team members**:
- 👤 **RUBEN**: 1,502 images
- 👤 **JEZZ**: 1,502 images
- 👤 **OII**: 1,500 images

---

## 📁 Workspace Directory Structure

```text
labelimg_workspace/
├── data/
│   ├── images/                # Image folders split by team member
│   │   ├── ruben/             # 1,502 images assigned to Ruben
│   │   ├── jezz/              # 1,502 images assigned to Jezz
│   │   └── oii/               # 1,500 images assigned to Oii
│   ├── labels/                # YOLO annotation files (.txt)
│   │   ├── ruben/             # Annotation files for Ruben
│   │   ├── jezz/              # Annotation files for Jezz
│   │   └── oii/               # Annotation files for Oii
│   └── predefined_classes.txt # List of 9 target maritime classes
├── run_labelimg.py            # Automatic LabelImg launcher script
├── run_ruben.bat              # 1-Click launcher script for RUBEN
├── run_jezz.bat               # 1-Click launcher script for JEZZ
├── run_oii.bat                # 1-Click launcher script for OII
├── requirements.txt           # Required Python packages
├── .gitignore                 # Prevents temporary files & venv from being pushed to Git
└── README.md                  # Comprehensive guide (this file)
```

---

## 📋 List of 9 Target Classes

The `data/predefined_classes.txt` file contains the following 9 maritime target classes:
1. `Container Ship`
2. `Tanker`
3. `Cargo`
4. `Passenger Ferry`
5. `Yacht`
6. `Speedboat`
7. `Fishing Boat`
8. `Military_Local`
9. `Military_Foreign`

---

## 🚀 Step-by-Step Guide in VSCode Terminal

### Step 1: Open Project in VSCode & Open Terminal
1. *Clone* or *Download* this repository to your computer/laptop.
2. Open **VSCode** -> Click `File` -> `Open Folder...` -> Select the `labelimg_workspace` folder.
3. Open the **Terminal** in VSCode:
   - Shortcut: Press `Ctrl + ~` (or `Ctrl + ` `)
   - Menu: Click on `Terminal` -> `New Terminal`.

---

### Step 2: Create & Activate Virtual Environment (Venv)

Creating a virtual environment is strongly recommended to prevent Python library conflicts on your system.

#### 🔹 For Windows Users:
Run this command in the VSCode Terminal:
```powershell
python -m venv venv
```
Then activate the virtual environment:
```powershell
.\venv\Scripts\activate
```
*(Note: If you encounter an `Execution_Policies` restriction error in Windows PowerShell, run this command first: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process`, then run the activation command again).*

#### 🔹 For macOS / Linux Users:
Run this command in the VSCode Terminal:
```bash
python3 -m venv venv
source venv/bin/activate
```

When successfully activated, you will see `(venv)` displayed on the left side of your VSCode terminal prompt.

---

### Step 3: Install Dependencies (LabelImg & PyQt5)

Run this command in the terminal (with `(venv)` active):
```bash
pip install -r requirements.txt
```

---

### Step 4: Launch LabelImg per Team Member

Each team member has a specific command or `.bat` launcher file to open their assigned folder without interfering with others:

#### 👤 RUBEN:
- **VSCode Terminal:**
  ```bash
  python run_labelimg.py --user ruben
  ```
- **Windows (Double-click):** Double-click **`run_ruben.bat`**

#### 👤 JEZZ:
- **VSCode Terminal:**
  ```bash
  python run_labelimg.py --user jezz
  ```
- **Windows (Double-click):** Double-click **`run_jezz.bat`**

#### 👤 OII:
- **VSCode Terminal:**
  ```bash
  python run_labelimg.py --user oii
  ```
- **Windows (Double-click):** Double-click **`run_oii.bat`**

---

## 🎨 LabelImg GUI User Guide

When the LabelImg application window opens, follow these crucial configuration steps:

1. **MANDATORY: Switch Annotation Format to YOLO**
   - Look at the left control panel in LabelImg.
   - Find the format button (which usually displays `PascalVOC` by default).
   - Click the button until it explicitly displays **`YOLO`**.

2. **Set Label Save Directory (Change Save Dir):**
   - Click `Change Save Dir` on the left panel.
   - Select your assigned labels folder (e.g. `data/labels/ruben` if you are Ruben).

3. **How to Draw Bounding Boxes:**
   - Press **`W`** on your keyboard.
   - Click and drag your cursor around the boat / ship object in the image.
   - Select the appropriate class name from the pop-up list of 9 maritime classes.

4. **Enable Auto Save (Highly Recommended):**
   - On the top menu bar in LabelImg: Click `View` -> Check ✅ **`Auto Save`**.
   - Every time you press **`D`** (Next Image), your label edits will be automatically saved without needing manual saves.

5. **Key Keyboard Shortcuts:**
   | Shortcut | Action |
   | :--- | :--- |
   | **`W`** | Create a new Bounding Box (*Create RectBox*) |
   | **`D`** | Next Image (*Next Image*) |
   | **`A`** | Previous Image (*Prev Image*) |
   | **`Ctrl + S`** | Save label file manually (*Save*) |
   | **`Del`** | Delete selected Bounding Box |
   | **`Ctrl + +`** | Zoom in on image |
   | **`Ctrl + -`** | Zoom out of image |

---

## 📤 How to Commit & Upload Annotations to GitHub

After finishing your annotation work or when pushing updates to GitHub, execute these commands in the VSCode Terminal:

1. **Check modified files:**
   ```bash
   git status
   ```

2. **Fetch the latest changes from teammates first:**
   ```bash
   git pull origin main
   ```

3. **Stage updated label files:**
   ```bash
   git add data/labels/
   ```

4. **Commit with a descriptive message:**
   ```bash
   git commit -m "Update manual labels by [Your Name]"
   ```

5. **Push to GitHub:**
   ```bash
   git push origin main
   ```

---

## ❓ Troubleshooting

- **Error: `Execution of scripts is disabled on this system` (Windows PowerShell)**
  - **Solution:** Run this command in PowerShell:
    `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process`
    and re-run `.\venv\Scripts\activate`.

- **Error: `labelImg module not found`**
  - **Solution:** Ensure your virtual environment is active (showing `(venv)` in terminal) and run `pip install -r requirements.txt`.

- **Saved labels are not in YOLO format (saved as XML/PascalVOC)**
  - **Solution:** Make sure you click the format toggle button on the left panel in LabelImg until it shows **YOLO** before starting your annotations.

---
*Fortress BBW Project - Manual Labeling Workspace Setup*

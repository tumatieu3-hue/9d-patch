import os
import json
import shutil
import hashlib
import subprocess
from datetime import datetime

PUB_DIR = os.path.dirname(os.path.abspath(__file__))
CFG_PATH = os.path.join(PUB_DIR, "publish_config.json")
FILES_ROOT = os.path.join(PUB_DIR, "files")
MANIFEST_PATH = os.path.join(PUB_DIR, "custom_manifest.txt")
VER_FILE = os.path.join(PUB_DIR, ".patch_seq")

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    with open(CFG_PATH, "r", encoding="utf-8") as f:
        cfg = json.load(f)
    game_dir = cfg["game_dir"]
    rel_files = cfg["files"]

    seq = 1
    if os.path.exists(VER_FILE):
        try:
            seq = int(open(VER_FILE, "r").read().strip()) + 1
        except Exception:
            seq = 1
    with open(VER_FILE, "w", encoding="utf-8") as f:
        f.write(str(seq))

    ver_label = f"v{seq} ({datetime.now().strftime('%d/%m %H:%M')})"

    if os.path.exists(FILES_ROOT):
        shutil.rmtree(FILES_ROOT)
    os.makedirs(FILES_ROOT, exist_ok=True)

    lines = [
        f"VERSION={ver_label}",
        f"REV={seq}",
        "# Format: FILE|RelativePath|SHA256|DownloadURL_Or_RelativePath"
    ]

    oversized = []
    for rel in rel_files:
        src = os.path.join(game_dir, rel)
        if not os.path.exists(src):
            print(f"[BO QUA] Khong tim thay: {src}")
            continue

        sz_mb = os.path.getsize(src) / (1024 * 1024)
        if sz_mb > 95:
            oversized.append((rel, sz_mb))

        dst = os.path.join(FILES_ROOT, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        digest = sha256_file(dst)
        url_rel = "files/" + rel.replace("\\", "/")
        lines.append(f"FILE|{rel}|{digest}|{url_rel}")
        print(f"[OK] {rel} ({sz_mb:.2f} MB) sha256={digest[:12]}...")

    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"\nDa tao manifest {ver_label}: {MANIFEST_PATH}")
    if oversized:
        print("\n[CANH BAO] Cac file > 95 MB sau khong push duoc qua git thuong (can dung GitHub Releases):")
        for rel, mb in oversized:
            print(f"  - {rel}: {mb:.1f} MB")

    # Auto git commit & push if git repo with remote origin is initialized
    if os.path.exists(os.path.join(PUB_DIR, ".git")):
        remotes = subprocess.check_output(["git", "remote"], cwd=PUB_DIR, text=True).strip()
        if remotes:
            print("\nDang day ban cap nhat len GitHub...")
            subprocess.run(["git", "add", "-A"], cwd=PUB_DIR, check=True)
            st = subprocess.check_output(["git", "status", "--porcelain"], cwd=PUB_DIR, text=True).strip()
            if st:
                subprocess.run(["git", "commit", "-m", f"Update {ver_label}"], cwd=PUB_DIR, check=True)
                subprocess.run(["git", "push", "-u", "origin", "main"], cwd=PUB_DIR, check=True)
                print("[THANH CONG] Da day xong len GitHub! Cac may khac mo MiniLauncher la tu nhan.")
            else:
                print("Khong co thay doi moi so voi lan push truoc.")
        else:
            print("\nChua co GitHub remote trong thu muc nay. Xem file HuongDan_DongBo.txt de gan repo 1 lan.")
    else:
        print("\nChua khoi tao git trong D:\\SOFTWARE\\GAMES\\9D_PatchPublisher. Xem HuongDan_DongBo.txt de thiet lap 1 lan.")

if __name__ == "__main__":
    main()

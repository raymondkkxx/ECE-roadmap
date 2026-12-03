import os
import json

ROADMAP_DIR = r"C:\Users\raymond\Desktop\ECE-roadmap\roadmap"
FOLDERS = [
    "1.1-OS", "1.2-Data-Structure", "1.3-LeetCode", "1.4-Deep-Dive",
    "2.1-Java", "2.2-Spring-Boot", "2.3-React",
    "3.1-RAG", "3.2-LangChain", "3.3-LangGraph",
    "4.1-Docker", "4.2-Kubernetes_(K8s)", "4.3-Spring-Cloud",
    "5.1-Golang", "5.2-DevOps", "5.3-CI-CD", "5.4-Scrum",
    "6.1-CrewAI", "6.2-GenAI", "6.3-Agent", "6.4-Grafana",
]

PLACEHOLDERS = ["TODO", "TBD", "略", "占位", "..."]
MAX_BYTES = 20 * 1024 * 1024 * 1024


def get_dir_size(path):
    total = 0
    for root, _, files in os.walk(path):
        for f in files:
            fp = os.path.join(root, f)
            try:
                if not os.path.islink(fp):
                    total += os.path.getsize(fp)
            except OSError:
                pass
    return total


def main():
    errors = []

    # 1. Check root files
    for fname in ("INDEX.md", "manifest.json", "download_report.md"):
        fpath = os.path.join(ROADMAP_DIR, fname)
        if not os.path.isfile(fpath) or os.path.getsize(fpath) < 100:
            errors.append(f"Missing or too small root file: {fname}")

    # 2. Check all 21 folders
    for folder in FOLDERS:
        fdir = os.path.join(ROADMAP_DIR, folder)
        en_dir = os.path.join(fdir, "EN")
        zh_dir = os.path.join(fdir, "ZH")
        readme = os.path.join(fdir, "README.md")

        if not os.path.isdir(en_dir):
            errors.append(f"Missing EN/ in {folder}")
        elif not os.listdir(en_dir):
            errors.append(f"Empty EN/ in {folder}")

        if not os.path.isdir(zh_dir):
            errors.append(f"Missing ZH/ in {folder}")

        if not os.path.isfile(readme):
            errors.append(f"Missing README.md in {folder}")
        else:
            with open(readme, "r", encoding="utf-8") as f:
                content = f.read()
            if len(content) < 500:
                errors.append(f"README.md too short in {folder} ({len(content)} chars)")
            for kw in ("第一部分", "第二部分", "第三部分"):
                if kw not in content:
                    errors.append(f"README.md missing section '{kw}' in {folder}")
            for ph in ("TODO", "TBD", "占位符"):
                if ph in content:
                    errors.append(f"README.md contains placeholder '{ph}' in {folder}")

    # 3. Check total disk usage
    total_bytes = get_dir_size(ROADMAP_DIR)
    total_gb = total_bytes / (1024 ** 3)
    if total_bytes > MAX_BYTES:
        errors.append(f"Total size exceeds 20GB: {total_gb:.2f} GB")

    print(f"Verified 21 folders | Total disk usage: {total_gb:.2f} GB / 20.00 GB")
    if errors:
        print(f"AUDIT FAILED with {len(errors)} error(s):")
        for e in errors:
            print(f"  - {e}")
        raise SystemExit(1)
    else:
        print("AUDIT PASSED: All 21 directories, EN/ZH structure, READMEs, and root docs verified!")


if __name__ == "__main__":
    main()

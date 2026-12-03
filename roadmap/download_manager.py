import json
import os
import shutil
import stat
import subprocess
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

ROADMAP_DIR = r"C:\Users\raymond\Desktop\ECE-roadmap\roadmap"
MANIFEST_PATH = os.path.join(ROADMAP_DIR, "manifest.json")
REPORT_PATH = os.path.join(ROADMAP_DIR, "download_report.md")
PROXY = "http://127.0.0.1:7890"
MAX_BUDGET_BYTES = int(19.5 * 1024 * 1024 * 1024)  # 19.5 GB safety cap under 20 GB

FOLDERS = [
    "1.1-OS", "1.2-Data-Structure", "1.3-LeetCode", "1.4-Deep-Dive",
    "2.1-Java", "2.2-Spring-Boot", "2.3-React",
    "3.1-RAG", "3.2-LangChain", "3.3-LangGraph",
    "4.1-Docker", "4.2-Kubernetes_(K8s)", "4.3-Spring-Cloud",
    "5.1-Golang", "5.2-DevOps", "5.3-CI-CD", "5.4-Scrum",
    "6.1-CrewAI", "6.2-GenAI", "6.3-Agent", "6.4-Grafana",
]

budget_lock = threading.Lock()
stop_flag = False
total_bytes_used = 0


def get_dir_size(path):
    total = 0
    if not os.path.exists(path):
        return 0
    for root, _, files in os.walk(path):
        for f in files:
            fp = os.path.join(root, f)
            try:
                if not os.path.islink(fp):
                    total += os.path.getsize(fp)
            except OSError:
                pass
    return total


def format_size(num_bytes):
    if num_bytes >= 1024 ** 3:
        return f"{num_bytes / (1024 ** 3):.2f} GB"
    if num_bytes >= 1024 ** 2:
        return f"{num_bytes / (1024 ** 2):.2f} MB"
    return f"{num_bytes / 1024:.1f} KB"


def handle_remove_readonly(func, path, exc):
    os.chmod(path, stat.S_IWRITE)
    func(path)


def safe_rmtree(path):
    if os.path.exists(path):
        shutil.rmtree(path, onerror=handle_remove_readonly)


def ensure_dirs():
    for folder in FOLDERS:
        for lang in ("EN", "ZH"):
            os.makedirs(os.path.join(ROADMAP_DIR, folder, lang), exist_ok=True)


def download_item(item):
    global stop_flag
    folder = item["folder"]
    lang = item["lang"]
    title = item["title"]
    itype = item["type"]
    url = item["url"]
    dest_parent = os.path.join(ROADMAP_DIR, folder, lang)

    if itype == "external_link":
        return {**item, "status": "EXTERNAL_LINK", "size_bytes": 0, "message": "Recorded for README.md"}

    with budget_lock:
        if stop_flag or total_bytes_used >= MAX_BUDGET_BYTES:
            stop_flag = True
            return {**item, "status": "SKIPPED_BUDGET", "size_bytes": 0, "message": f"Budget limit reached ({format_size(total_bytes_used)})"}

    if itype == "git_repo":
        target_dir = os.path.join(dest_parent, title)
        if os.path.exists(target_dir) and os.path.exists(os.path.join(target_dir, ".git")):
            # Check if clone was actually complete (has HEAD and files other than .git)
            items = [x for x in os.listdir(target_dir) if x != ".git"]
            if items:
                sz = get_dir_size(target_dir)
                return {**item, "status": "EXISTS", "size_bytes": sz, "message": "Already present"}

        env = os.environ.copy()
        env["HTTP_PROXY"] = PROXY
        env["HTTPS_PROXY"] = PROXY
        env["GIT_TERMINAL_PROMPT"] = "0"

        for attempt in range(2):
            try:
                safe_rmtree(target_dir)
                res = subprocess.run(
                    ["git", "clone", "--depth", "1", "-c", "core.longpaths=true", url, target_dir],
                    capture_output=True,
                    text=True,
                    timeout=300,
                    env=env,
                )
                if res.returncode == 0:
                    sz = get_dir_size(target_dir)
                    if sz > 800 * 1024 * 1024:
                        safe_rmtree(target_dir)
                        return {**item, "status": "FAILED", "size_bytes": 0, "message": f"Exceeded 800MB ({format_size(sz)})"}
                    return {**item, "status": "SUCCESS", "size_bytes": sz, "message": "Cloned"}
                err_msg = res.stderr.strip().splitlines()[-1] if res.stderr.strip() else "git clone error"
            except Exception as e:
                err_msg = str(e)
            time.sleep(2)
        return {**item, "status": "FAILED", "size_bytes": 0, "message": err_msg[:200]}

    if itype == "direct_file":
        target_file = os.path.join(dest_parent, title)
        if os.path.exists(target_file) and os.path.getsize(target_file) >= 1024:
            return {**item, "status": "EXISTS", "size_bytes": os.path.getsize(target_file), "message": "Already present"}

        proxy_handler = urllib.request.ProxyHandler({"http": PROXY, "https": PROXY})
        opener = urllib.request.build_opener(proxy_handler)
        for attempt in range(2):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with opener.open(req, timeout=60) as resp:
                    ctype = resp.headers.get("Content-Type", "").lower()
                    if "text/html" in ctype and title.lower().endswith((".pdf", ".txt")):
                        return {**item, "status": "FAILED", "size_bytes": 0, "message": f"Got HTML instead of file ({ctype})"}
                    tmp_file = target_file + ".part"
                    total_written = 0
                    with open(tmp_file, "wb") as out:
                        while True:
                            chunk = resp.read(65536)
                            if not chunk:
                                break
                            out.write(chunk)
                            total_written += len(chunk)
                    if total_written < 1024:
                        os.remove(tmp_file)
                        return {**item, "status": "FAILED", "size_bytes": 0, "message": f"File too small ({total_written} bytes)"}
                    # Check PDF magic bytes if .pdf
                    if title.lower().endswith(".pdf"):
                        with open(tmp_file, "rb") as chk:
                            if chk.read(4) != b"%PDF":
                                os.remove(tmp_file)
                                return {**item, "status": "FAILED", "size_bytes": 0, "message": "Invalid PDF header"}
                    os.replace(tmp_file, target_file)
                    return {**item, "status": "SUCCESS", "size_bytes": total_written, "message": "Downloaded"}
            except Exception as e:
                err_msg = str(e)
            time.sleep(2)
        return {**item, "status": "FAILED", "size_bytes": 0, "message": err_msg[:200]}

    return {**item, "status": "FAILED", "size_bytes": 0, "message": "Unknown type"}


def main():
    global total_bytes_used
    ensure_dirs()
    total_bytes_used = get_dir_size(ROADMAP_DIR)
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    results = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futures = [ex.submit(download_item, item) for item in manifest]
        for fut in as_completed(futures):
            res = fut.result()
            results.append(res)
            if res["status"] == "SUCCESS":
                with budget_lock:
                    total_bytes_used += res["size_bytes"]
            print(f"[{res['status']}] {res['folder']}/{res['lang']}/{res['title']} ({format_size(res['size_bytes'])}) - {res['message']}")

    total_disk = get_dir_size(ROADMAP_DIR)
    success_cnt = sum(1 for r in results if r["status"] in ("SUCCESS", "EXISTS"))
    fail_cnt = sum(1 for r in results if r["status"] == "FAILED")
    ext_cnt = sum(1 for r in results if r["status"] == "EXTERNAL_LINK")

    # Sort results by folder, lang, title
    results.sort(key=lambda x: (x["folder"], x["lang"], x["title"]))

    lines = [
        "# Download Report",
        "",
        f"- **Total Manifest Items**: {len(results)}",
        f"- **Downloaded / Present**: {success_cnt}",
        f"- **Failed**: {fail_cnt}",
        f"- **External Links (Documented in README)**: {ext_cnt}",
        f"- **Total Disk Usage**: {format_size(total_disk)} (Budget: 20.00 GB)",
        "",
        "## Item Details",
        "",
        "| Folder | Lang | Title | Type | Status | Size | Message |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for r in results:
        lines.append(
            f"| `{r['folder']}` | {r['lang']} | `{r['title']}` | {r['type']} | **{r['status']}** | {format_size(r['size_bytes'])} | {r['message']} |"
        )

    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"\nReport written to {REPORT_PATH}")
    print(f"Summary: {success_cnt} OK, {fail_cnt} FAILED, {ext_cnt} EXTERNAL, Total disk: {format_size(total_disk)}")


if __name__ == "__main__":
    main()

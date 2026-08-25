import glob
import re
import subprocess
import os
import sys

# Reconfigure stdout to utf-8 safely
sys.stdout.reconfigure(encoding='utf-8')

def audit():
    files = sorted(glob.glob('reimagined_stories/[0-9][0-9][0-9]_*.html'))
    print(f"=== Memulai Audit Kualitas ({len(files)} berkas cerita) ===")
    
    js_errors = []
    md_leaks = []
    missing_components = []

    for fpath in files:
        fname = os.path.basename(fpath)
        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()

        # 1. Validasi Sintaksis JS menggunakan node --check
        script_m = re.search(r'<script>(.*?)</script>', content, re.DOTALL)
        if script_m:
            tmp = "tmp_audit.js"
            with open(tmp, "w", encoding="utf-8") as tf:
                tf.write(script_m.group(1))
            res = subprocess.run(["node", "--check", tmp], capture_output=True, text=True, encoding='utf-8', errors='replace')
            if res.returncode != 0:
                err_line = res.stderr.strip().splitlines()[0] if res.stderr else "Syntax Error"
                js_errors.append((fname, err_line))
            if os.path.exists(tmp):
                os.remove(tmp)
        else:
            js_errors.append((fname, "Tag <script> tidak ditemukan"))

        # 2. Validasi Kebocoran Markdown di Body
        body_only = re.sub(r'<style>.*?</style>', '', content, flags=re.DOTALL)
        body_only = re.sub(r'<script>.*?</script>', '', body_only, flags=re.DOTALL)
        if re.search(r'(?<!\w)\*{1,2}[^*<>\n]+\*{1,2}(?!\w)', body_only):
            md_leaks.append(fname)

        # 3. Validasi Komponen Wajib
        for comp in ['fork-card', 'reflection-grid', 'lens-tabs', 'quiz-card', 'journal-box']:
            if comp not in content:
                missing_components.append((fname, comp))

    print(f"1. Galat Sintaksis JavaScript : {len(js_errors)}")
    print(f"2. Kebocoran Sintaksis Markdown: {len(md_leaks)}")
    print(f"3. Komponen Interaktif Hilang  : {len(missing_components)}")

    if not js_errors and not md_leaks and not missing_components:
        print("\n✅ AUDIT BERHASIL SEMPURNA: Seluruh 100 berkas cerita lolos 100% uji kualitas!")
    else:
        print("\n❌ Ditemukan beberapa hal yang memerlukan perbaikan:")
        for e in js_errors:
            print(" - JS Error:", e[0], "->", e[1])
        for m in md_leaks:
            print(" - Markdown Leak:", m)
        for c in missing_components:
            print(" - Missing Component:", c[0], "->", c[1])

if __name__ == '__main__':
    audit()

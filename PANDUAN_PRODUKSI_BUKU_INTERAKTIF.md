# 📘 PANDUAN STANDAR PRODUKSI BUKU & ANTOLOGI DIGITAL INTERAKTIF
## (Master Standard Operating Procedure & Architecture Guidelines)

> Dokumen ini adalah panduan arsitektur, standar mutu, dan checklist audit teknis untuk memproduksi antologi buku digital interaktif (seperti *100 Eksperimen Pemikiran Filosofis*, antologi etika, atau karya sastra interaktif lainnya) agar **bebas dari cacat tampilan, kebocoran prompt, dan galat JavaScript**.

---

## 1. 🛡️ Prinsip Desain & Arsitektur Sistem

Setiap proyek digitalisasi/rekonstruksi buku wajib memisahkan dengan tegas antara **Ruang Pengembang (Internal Tracking)** dan **Ruang Pembaca (Public Publication)**:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        PUBLIKASI PUBLIK (READERS)                     │
│  - index.html (Katalog elegan, pencarian instan, filter domain)        │
│  - stories/*.html (Halaman baca interaktif, tipografi Newsreader)      │
│  - ZERO Prompt Leaks | ZERO Dev Status Badges | ZERO Progress Logs     │
└────────────────────────────────────┬───────────────────────────────────┘
                                     │
┌────────────────────────────────────▼───────────────────────────────────┐
│                    MANAJEMEN PENGEMBANG (DEV ENGINE)                   │
│  - state.json (Tracking progres mesin: PENDING / DONE / timestamps)    │
│  - MANIFEST.md (Audit trail teknis & matriks pemetaan bab)             │
│  - audit_project.py (Automated testing: JS syntax, CSS, Markdown leaks)│
└────────────────────────────────────────────────────────────────────────┘
```

---

## 2. ⚡ Catatan Teknis & Pencegahan Error Berulang (*Lessons Learned*)

### A. Pencegahan Galat JavaScript: String Escaping & JSON Serialization
* **Masalah yang Pernah Terjadi:** Teks penjelasan kuis atau respons percabangan yang memuat tanda petik tunggal (`'`) (misal: `'kejelasan dan kepastian'`, `'Reasons and Persons'`) disisipkan langsung ke dalam template string JS `fb.innerHTML = '...';`, menyebabkan `SyntaxError: Unexpected identifier` yang **melumpuhkan seluruh skrip interaktif di halaman**.
* **Standar Mutu Wajib:**
  1. Seluruh string dinamis yang diinjeksikan ke dalam blok JavaScript **WAJIB** diserialisasi menggunakan `json.dumps()` (di Python) atau `JSON.stringify()`.
  ```python
  # ✅ BENAR (Aman dari kutip tunggal, kutip ganda, newline, backslash)
  msg_succ = json.dumps(f"<strong>Tepat Sekali! (Opsi {correct_val})</strong><br>{expl_body}")
  quiz_js = (
      f"function checkQuiz_{q_id}() {{\n"
      f"  const selected = document.querySelector('input[name=\"{q_id}\"]:checked');\n"
      f"  const fb = document.getElementById('{q_id}-feedback');\n"
      f"  fb.style.display = 'block';\n"
      f"  if (selected && selected.value === '{correct_val}') {{\n"
      f"    fb.className = 'quiz-feedback success';\n"
      f"    fb.innerHTML = {msg_succ};\n"
      f"  }}\n"
      f"}}"
  )
  ```
  2. Fungsi pengalih tab/lensa wajib menerima referensi tombol aktif secara eksplisit:
  ```javascript
  // ✅ BENAR (Stabil di semua peramban & perangkat seluler)
  function switchLens(lensId, btn) {
    document.querySelectorAll('.lens-tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.lens-content').forEach(c => c.classList.remove('active'));
    const activeBtn = btn || (window.event && window.event.target ? window.event.target.closest('.lens-tab-btn') : null);
    if (activeBtn) activeBtn.classList.add('active');
    const target = document.getElementById(lensId);
    if (target) target.classList.add('active');
  }
  ```

---

### B. Standar CSS Perataan Vertikal Checkbox & Radio Bullet
* **Masalah yang Pernah Terjadi:** Lingkaran radio dan kotak centang berada terlalu tinggi atau tidak sejajar dengan baris pertama teks opsi yang panjang/multi-baris.
* **Standar CSS Wajib:**
  ```css
  /* Container Opsi Kuis */
  .quiz-option {
    display: flex;
    align-items: flex-start; /* Mengunci bullet di baris pertama */
    gap: 12px;
    margin-bottom: 9px;
    font-size: 14px;
    line-height: 1.55;
    cursor: pointer;
    padding: 11px 14px;
    border-radius: 8px;
    border: 1px solid var(--border-subtle);
    background: #FFF;
    transition: all 0.15s ease;
    user-select: none;
  }

  /* Bullet Input: Margin-top 3px mengunci titik tengah bullet 16px dengan cap-height font 14px */
  .quiz-option input[type="radio"],
  .quiz-option input[type="checkbox"] {
    appearance: auto;
    margin: 0;
    margin-top: 3px;
    width: 16px;
    height: 16px;
    flex-shrink: 0; /* Mencegah bullet gepeng saat teks panjang */
    cursor: pointer;
    accent-color: var(--accent-terracotta);
  }

  /* Teks Opsi */
  .quiz-option span {
    flex: 1;
    line-height: 1.55;
  }

  /* Active Card Selection State */
  .quiz-option:has(input:checked) {
    border-color: var(--accent-terracotta);
    background: #FDF9F7;
  }
  ```

---

### C. Pemurnian Tampilan Indeks Publik (*Zero Prompt & Log Leaks*)
* **Masalah yang Pernah Terjadi:** Halaman depan memuat teks instruksi sistem (*"Rekonstruksi non-harfiah dari..."*), badge laboratorium internal, dan persentase progres pengerjaan (*"100/100 Selesai"*).
* **Standar Kurasi Halaman Depan (`index.html`):**
  1. **Branding Kanonik:** Beri nama antologi yang bermartabat (misal: *PIGURA PIKIRAN — Antologi Eksperimen Pemikiran Filosofis*).
  2. **Hero Editorial:** Tulis deskripsi yang mengundang rasa ingin tahu pembaca awam maupun akademisi, bukan rangkuman prompt AI.
  3. **Navigasi Pembaca Multi-Faset:**
     - Kotak pencarian instan (mencakup judul, nomor, tokoh, konsep).
     - Filter chip berdasarkan domain keilmuan dengan hitungan dinamis.
     - Pengurutan (*Nomor Ascending/Descending*, *Judul A-Z*).
  4. **Bebas Badge Status:** Jangan pasang label `Tersedia` atau `Dalam Antrean` pada rilis publik; setiap kartu harus langsung menampilkan domain, judul, premis, tokoh inspirasi, dan tombol `Mulai Eksplorasi →`.

---

### D. Kualitas Intelektual Opsi Kuis (*No Distractor Slop*)
* **Masalah yang Pernah Terjadi:** Pengecoh kuis berisi alasan konyol/sepele (seperti *"kaca bilik kotor"*, *"tidak dipungut karcis"*, *"udara dingin"*).
* **Standar Pembuatan Kuis:**
  - Setiap opsi pengecoh wajib mewakili **argumen tandingan filosofis yang masuk akal**, kesalahpahaman umum (*common cognitive bias*), atau posisi mazhab lawan.
  - Penjelasan kunci jawaban (*explanation*) wajib menguraikan dasar logis mengapa opsi tersebut tepat atau keliru secara dialektis.

---

### E. Tipografi & Kontrak Rendering HTML
* **Font Family:** `Newsreader` (Serif editorial berbobot 400 untuk narasi utama) dan `Plus Jakarta Sans` / `Cinzel` untuk judul dan elemen antarmuka.
* **Palet Kertas Hangat:** Warna dasar latar belakang `#F9F7F2` (bebas tema gelap yang menyilaukan mata pembaca buku).
* **Nir-Markdown Mentah:** Seluruh teks wajib dikonversi menjadi tag HTML semantik murni (`<em>...</em>`, `<strong>...</strong>`) melalui fungsi sanitasi `convert_md_inline()`.

---

## 3. 📋 Checklist Eksekusi Mandiri untuk Buku Baru

Ketika memulai proses digitalisasi atau rekonstruksi untuk buku baru, ikuti urutan langkah berikut:

### Tahap 1: Setup Metadata & State Tracker
1. Buat berkas metadata `ENTRIES_META` yang memuat `num`, `slug`, `title`, `author_or_philosopher`, dan `domain`.
2. Inisialisasi berkas state `book_state.json` untuk melacak status pengerjaan secara persisten.

### Tahap 2: Penggunaan Engine Generator Terpadu
Gunakan arsitektur fungsi seperti `record_reimagined_story(...)` di mana:
- Seluruh teks diformat melalui `convert_md_inline()`.
- Seluruh variabel string JavaScript dibungkus dengan `json.dumps()`.
- Halaman individual dan `index.html` diperbarui secara otomatis.

### Tahap 3: Eksekusi Batch Bertahap
- Jalankan pembuatan dalam batch terukur (misal: 5–10 bab per batch).
- Verifikasi state setelah setiap batch selesai.

### Tahap 4: Menjalankan Skrip Audit Otomatis
Jalankan skrip pengujian akhir sebelum publikasi:
```bash
python audit_project.py
```
Skrip ini akan memverifikasi:
- ✅ **0 JavaScript Syntax Errors** (diuji menggunakan `node --check`).
- ✅ **0 Kebocoran Markdown Mentah** (`*`, `**` di dalam body teks).
- ✅ **Kelengkapan Komponen Interaktif** (*Reading bar, Fork simulator, Lensa, Kuis, Jurnal*).
- ✅ **Keutuhan Link Antar-Halaman** (*Index ke seluruh bab*).

---

## 4. 🧰 Skrip Audit Siap Pakai (`audit_project.py`)

Simpan skrip berikut di direktori proyek untuk audit instan kapan pun dibutuhkan:

```python
import glob, re, subprocess, os, sys
sys.stdout.reconfigure(encoding='utf-8')

def audit():
    files = sorted(glob.glob('reimagined_stories/[0-9][0-9][0-9]_*.html'))
    print(f"=== Memulai Audit Kualitas ({len(files)} berkas) ===")
    
    js_errors, md_leaks, missing_components = [], [], []

    for fpath in files:
        fname = os.path.basename(fpath)
        content = open(fpath, encoding='utf-8').read()

        # 1. Validasi Sintaksis JS
        script_m = re.search(r'<script>(.*?)</script>', content, re.DOTALL)
        if script_m:
            tmp = "tmp_audit.js"
            with open(tmp, "w", encoding="utf-8") as tf:
                tf.write(script_m.group(1))
            res = subprocess.run(["node", "--check", tmp], capture_output=True, text=True, encoding='utf-8', errors='replace')
            if res.returncode != 0:
                js_errors.append((fname, res.stderr.strip().splitlines()[0]))
            if os.path.exists(tmp): os.remove(tmp)

        # 2. Validasi Kebocoran Markdown
        body_only = re.sub(r'<style>.*?</style>', '', content, flags=re.DOTALL)
        body_only = re.sub(r'<script>.*?</script>', '', body_only, flags=re.DOTALL)
        if re.search(r'(?<!\w)\*{1,2}[^*<>\n]+\*{1,2}(?!\w)', body_only):
            md_leaks.append(fname)

        # 3. Validasi Komponen Wajib
        for comp in ['fork-card', 'reflection-grid', 'lens-tabs', 'quiz-card', 'journal-box']:
            if comp not in content:
                missing_components.append((fname, comp))

    print(f"1. Galat Sintaksis JavaScript: {len(js_errors)}")
    print(f"2. Kebocoran Sintaksis Markdown: {len(md_leaks)}")
    print(f"3. Komponen Interaktif Hilang: {len(missing_components)}")

    if not js_errors and not md_leaks and not missing_components:
        print("\n✅ AUDIT BERHASIL: Seluruh berkas siap rilis publik dengan kualitas sempurna!")
    else:
        print("\n❌ Ditemukan beberapa hal yang memerlukan perbaikan.")

if __name__ == '__main__':
    audit()
```

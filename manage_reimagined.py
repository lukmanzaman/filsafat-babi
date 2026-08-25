"""
manage_reimagined.py - Master Engine & State Governance for Re-imagined Philosophical Stories
Proyek: Rekonstruksi Non-Harfiah Isomorfik (Deep Isomorphic Thought Experiments)
"""

import os
import json
import re
import datetime

REIMAGINED_DIR = "reimagined_stories"
STATE_FILE = "reimagined_state.json"
MANIFEST_JSON = "reimagined_manifest.json"
MANIFEST_MD = "REIMAGINED_MANIFEST.md"
INDEX_HTML = os.path.join(REIMAGINED_DIR, "index.html")

ENTRIES_META = [
    {"num": 1, "slug": "bayang_di_balik_ingatan", "original_title_en": "The Evil Demon", "philosopher": "René Descartes", "domain": "Epistemologi & Realitas Radikal"},
    {"num": 2, "slug": "garis_hayat_yang_terbelah", "original_title_en": "Beam Me Up ...", "philosopher": "Derek Parfit", "domain": "Identitas Personal & Kesadaran"},
    {"num": 3, "slug": "audit_kejujuran_pulau_terpencil", "original_title_en": "The Indian and the Ice", "philosopher": "David Hume", "domain": "Epistemologi & Kesaksian"},
    {"num": 4, "slug": "bisikan_maya_ruang_privat", "original_title_en": "A Byte on the Side", "philosopher": "Etika Relasional Kontemporer", "domain": "Etika Hubungan & Kesetiaan"},
    {"num": 5, "slug": "kehendak_sang_ternak", "original_title_en": "The Pig That Wants to Be Eaten", "philosopher": "Bioetika & Utilitarianisme", "domain": "Etika Konsumsi & Otonomi"},
    {"num": 6, "slug": "roda_nasib_dan_keadilan", "original_title_en": "Wheel of Fortune", "philosopher": "Thomas Nagel & Bernard Williams", "domain": "Keberuntungan Moral & Keadilan"},
    {"num": 7, "slug": "ketika_semua_merugi", "original_title_en": "When No One Wins", "philosopher": "Game Theory & Teori Pilihan Rasional", "domain": "Dilema Tahanan & Kerjasama"},
    {"num": 8, "slug": "dilema_kebaikan_mutlak", "original_title_en": "Good God", "philosopher": "Plato (Dilema Euthyphro)", "domain": "Filsafat Agama & Metaetika"},
    {"num": 9, "slug": "mata_yang_tak_berkedip", "original_title_en": "Bigger Brother", "philosopher": "Michel Foucault & Jeremy Bentham", "domain": "Etika Pengawasan & Kebebasan"},
    {"num": 10, "slug": "cadar_ketidaktahuan", "original_title_en": "The Veil of Ignorance", "philosopher": "John Rawls", "domain": "Keadilan Sosial & Filsafat Politik"},
    {"num": 11, "slug": "kapal_kayu_yang_berganti", "original_title_en": "The Ship of Theseus", "philosopher": "Thomas Hobbes & Metafisika Kuno", "domain": "Metafisika Identitas Benda"},
    {"num": 12, "slug": "gubahan_nada_yang_terhapus", "original_title_en": "Picasso on the Beach", "philosopher": "Walter Benjamin & Theodor Adorno", "domain": "Ontologi Seni & Nilai Estetika"},
    {"num": 13, "slug": "ruang_monokrom_sang_ilmuwan", "original_title_en": "Black, White and Red All Over", "philosopher": "Frank Jackson (Mary's Room)", "domain": "Filsafat Pikiran & Kualia"},
    {"num": 14, "slug": "kelebihan_saldo_rekening", "original_title_en": "Bank Error in Your Favour", "philosopher": "Etika Terapan & Hak Milik", "domain": "Etika Kepemilikan & Keadilan"},
    {"num": 15, "slug": "kepahlawanan_yang_wajar", "original_title_en": "Ordinary Heroism", "philosopher": "Peter Singer & Deontologi", "domain": "Etika Kewajiban vs Supererogasi"},
    {"num": 16, "slug": "perlombaan_kura_kura_dan_pelari", "original_title_en": "Racing Tortoises", "philosopher": "Zeno dari Elea", "domain": "Paradoks Ruang, Waktu & Gerak"},
    {"num": 17, "slug": "opsi_interogasi_ekstrem", "original_title_en": "The Torture Option", "philosopher": "Dilema Bom Waktu / Utilitarianisme", "domain": "Etika Hak Asasi & Pragmatisme"},
    {"num": 18, "slug": "tuntutan_rasionalitas", "original_title_en": "Rationality Demands", "philosopher": "David Hume & Rasionalitas Tindakan", "domain": "Epistemologi Rasionalitas Praktis"},
    {"num": 19, "slug": "meletusnya_gelembung_sabun", "original_title_en": "Bursting the Soap Bubble", "philosopher": "Baruch Spinoza & Determinisme", "domain": "Kehendak Bebas & Kausalitas"},
    {"num": 20, "slug": "dihukum_untuk_hidup", "original_title_en": "Condemned to Life", "philosopher": "Bernard Williams", "domain": "Makna Hidup & Keabadian"},
    {"num": 21, "slug": "negeri_para_epifenomenalis", "original_title_en": "Land of the Epiphens", "philosopher": "Epifenomenalisme / Filsafat Pikiran", "domain": "Pikiran, Tubuh & Kausalitas Mental"},
    {"num": 22, "slug": "sekoci_penyelamat_yang_kelebihan_beban", "original_title_en": "The Lifeboat", "philosopher": "Garrett Hardin & Etika Sekoci", "domain": "Etika Sumber Daya & Keadilan Agregat"},
    {"num": 23, "slug": "kumbang_di_dalam_kotak", "original_title_en": "The Beetle in the Box", "philosopher": "Ludwig Wittgenstein", "domain": "Filsafat Bahasa & Bahasa Privat"},
    {"num": 24, "slug": "lingkaran_persegi", "original_title_en": "Squaring the Circle", "philosopher": "Logika Modal & Omnipotensi", "domain": "Logika & Batas Kemahakuasaan"},
    {"num": 25, "slug": "keledai_buridan_di_tengah_dua_tumpukan", "original_title_en": "Buridan's an Ass", "philosopher": "Jean Buridan", "domain": "Teori Keputusan & Rasionalitas"},
    {"num": 26, "slug": "sisa_jejak_rasa_sakit", "original_title_en": "Pain's Remains", "philosopher": "Derek Parfit / Bias Masa Depan", "domain": "Waktu, Preferensi & Rasionalitas Temporal"},
    {"num": 27, "slug": "tuntasan_kewajiban_moral", "original_title_en": "Duties Done", "philosopher": "Immanuel Kant (Kaidah Kategoris)", "domain": "Deontologi & Motif Moral"},
    {"num": 28, "slug": "skenario_mimpi_buruk", "original_title_en": "The Nightmare Scenario", "philosopher": "Robert Nozick / Epistemologi", "domain": "Skeptisisme & Kriteria Pengetahuan"},
    {"num": 29, "slug": "ketergantungan_hidup_sang_musisi", "original_title_en": "Life Dependency", "philosopher": "Judith Jarvis Thomson", "domain": "Hak Tubuh & Otonomi Moral"},
    {"num": 30, "slug": "rajutan_kepingan_memori", "original_title_en": "Memories Are Made of This", "philosopher": "Etika Otentisitas & Memori", "domain": "Otentisitas Diri & Rekayasa Ingatan"},
    {"num": 31, "slug": "begitulah_adanya", "original_title_en": "Just So", "philosopher": "G.E. Moore (Naturalistic Fallacy)", "domain": "Metaetika & Is-Ought Problem"},
    {"num": 32, "slug": "kebebasan_simone", "original_title_en": "Free Simone", "philosopher": "Filsafat AI & Hak Entitas Sintetik", "domain": "Kesadaran Buatan & Status Moral"},
    {"num": 33, "slug": "bilik_kebebasan_berbicara", "original_title_en": "The Free-Speech Booth", "philosopher": "John Stuart Mill (On Liberty)", "domain": "Filsafat Politik & Kebebasan Berekspresi"},
    {"num": 34, "slug": "jangan_salahkan_aku", "original_title_en": "Don't Blame Me", "philosopher": "Determinisme Genetik & Tanggung Jawab", "domain": "Tanggung Jawab Moral & Kausalitas"},
    {"num": 35, "slug": "pilihan_terakhir", "original_title_en": "Last Resort", "philosopher": "Etika Perang Just War Theory", "domain": "Etika Konflik & Proporsionalitas"},
    {"num": 36, "slug": "keadilan_preventif", "original_title_en": "Pre-emptive Justice", "philosopher": "Filsafat Hukum & Hukuman", "domain": "Keadilan Retributif vs Preventif"},
    {"num": 37, "slug": "alam_sang_seniman", "original_title_en": "Nature the Artist", "philosopher": "Estetika Lingkungan & Intensionalitas", "domain": "Filsafat Seni & Keindahan Alam"},
    {"num": 38, "slug": "aku_adalah_otak", "original_title_en": "I Am a Brain", "philosopher": "Materialisme Reduktif & Identitas", "domain": "Filsafat Pikiran & Reduksionisme"},
    {"num": 39, "slug": "kamar_bahasa_asing", "original_title_en": "The Chinese Room", "philosopher": "John Searle", "domain": "Sintaksis vs Semantik AI"},
    {"num": 40, "slug": "pemenang_kuda_goyang", "original_title_en": "The Rocking-Horse Winner", "philosopher": "Epistemologi Keberuntungan & Keyakinan", "domain": "Epistemologi Justified True Belief"},
    {"num": 41, "slug": "nuansa_warna_yang_hilang", "original_title_en": "Getting the Blues", "philosopher": "David Hume (Missing Shade of Blue)", "domain": "Empirisme & Batas Pengalaman"},
    {"num": 42, "slug": "ambil_uang_dan_lari", "original_title_en": "Take the Money and Run", "philosopher": "Kontrak Sosial & Kewajiban Sipil", "domain": "Etika Kewajiban Warga Negara"},
    {"num": 43, "slug": "kejutan_masa_depan", "original_title_en": "Future Shock", "philosopher": "Etika Antargenerasi", "domain": "Kewajiban Moral Masa Depan"},
    {"num": 44, "slug": "hingga_maut_memisahkan", "original_title_en": "Till Death Us Do Part", "philosopher": "Etika Komitmen & Identitas Personal", "domain": "Filsafat Relasi & Janji Moral"},
    {"num": 45, "slug": "tukang_kebun_yang_tak_terlihat", "original_title_en": "The Invisible Gardener", "philosopher": "Antony Flew & John Wisdom", "domain": "Falsifikasi & Bahasa Religius"},
    {"num": 46, "slug": "pembelahan_amuba", "original_title_en": "Amoebaesque", "philosopher": "Derek Parfit (Fission Problem)", "domain": "Identitas Personal & Pembelahan Diri"},
    {"num": 47, "slug": "kelinci_atau_bukan", "original_title_en": "Rabbit!", "philosopher": "W.V.O. Quine (Gavagai Paradox)", "domain": "Relativitas Ontologis & Terjemahan"},
    {"num": 48, "slug": "kejeniusan_jahat", "original_title_en": "Evil Genius", "philosopher": "Hilary Putnam & Skeptisisme", "domain": "Epistemologi Eksternalisme"},
    {"num": 49, "slug": "lubang_dalam_keseluruhan", "original_title_en": "The Hole in the Sum of the Parts", "philosopher": "Mereologi & Holisme", "domain": "Ontologi Bagian & Keseluruhan"},
    {"num": 50, "slug": "suap_yang_baik", "original_title_en": "The Good Bribe", "philosopher": "Konsekuensialisme Moral", "domain": "Konsekuensialisme Terapan"},
    {"num": 51, "slug": "hidup_dalam_bejana", "original_title_en": "Living in a Vat", "philosopher": "Hilary Putnam (Brain in a Vat)", "domain": "Semantik Realisme & Skeptisisme"},
    {"num": 52, "slug": "kurang_atau_lebih", "original_title_en": "More or Less", "philosopher": "Utilitarianisme Agregat vs Rata-rata", "domain": "Etika Populasi & Utilitas"},
    {"num": 53, "slug": "masalah_ganda", "original_title_en": "Double Trouble", "philosopher": "Doktrin Efek Ganda (Double Effect)", "domain": "Etika Deontologis & Intensi Tindakan"},
    {"num": 54, "slug": "sang_diri_yang_sukar_ditangkap", "original_title_en": "The Elusive I", "philosopher": "David Hume (Bundle Theory of Self)", "domain": "Ontologi Sang Diri & Ilusi Ego"},
    {"num": 55, "slug": "pembangunan_berkelanjutan", "original_title_en": "Sustainable Development", "philosopher": "Etika Lingkungan Antargenerasi", "domain": "Hak Lingkungan & Keadilan Ekologis"},
    {"num": 56, "slug": "vorteks_perspektif_total", "original_title_en": "The Total Perspective Vortex", "philosopher": "Eksistensialisme & Nilai Kosmis", "domain": "Eksistensialisme & Kebermaknaan"},
    {"num": 57, "slug": "memakan_tiddles", "original_title_en": "Eating Tiddles", "philosopher": "Kearifan Budaya & Moral Tabu", "domain": "Etika Tabu & Konsistensi Moral"},
    {"num": 58, "slug": "perintah_ilahi", "original_title_en": "Divine Command", "philosopher": "Teori Perintah Ilahi & Otonomi Moral", "domain": "Filsafat Agama & Sumber Moralitas"},
    {"num": 59, "slug": "tatapan_mata", "original_title_en": "The Eyes Have It", "philosopher": "Thomas Nagel & Sudut Pandang Objektif", "domain": "Subjektivitas vs Objektivitas"},
    {"num": 60, "slug": "lakukan_ucapanku_bukan_tindakanku", "original_title_en": "Do as I Say, Not as I Do", "philosopher": "Integritas & Hipokrisi Moral", "domain": "Etika Keutamaan & Keteladanan"},
    {"num": 61, "slug": "bulan_keju", "original_title_en": "Mozzarella Moon", "philosopher": "Epistemologi Koherensi vs Korespondensi", "domain": "Teori Kebenaran & Justifikasi"},
    {"num": 62, "slug": "aku_berpikir_maka_aku_ada", "original_title_en": "I Think, Therefore ...", "philosopher": "René Descartes (Cogito Ergo Sum)", "domain": "Epistemologi Fondasionalisme"},
    {"num": 63, "slug": "tanpa_tahu", "original_title_en": "No Know", "philosopher": "Edmund Gettier (Gettier Problem)", "domain": "Definisi Pengetahuan & Kebetulan Epistemik"},
    {"num": 64, "slug": "memangkas_sejak_dini", "original_title_en": "Nipping the Bud", "philosopher": "Filsafat Keadilan Preventif", "domain": "Tanggung Jawab Hukum & Potensi Kejahatan"},
    {"num": 65, "slug": "daya_jiwa", "original_title_en": "Soul Power", "philosopher": "Dualisme Pikiran-Tubuh & Kausalitas", "domain": "Dualisme Substansi & Interaksionisme"},
    {"num": 66, "slug": "sang_pemalsu", "original_title_en": "The Forger", "philosopher": "Estetika Nilai Otentisitas", "domain": "Filsafat Seni & Otentisitas Karya"},
    {"num": 67, "slug": "paradoks_kerupuk", "original_title_en": "The Poppadom Paradox", "philosopher": "Etika Hak vs Kebahagiaan", "domain": "Utilitarianisme & Hak Individu"},
    {"num": 68, "slug": "rasa_sakit_yang_gila", "original_title_en": "Mad Pain", "philosopher": "David Lewis (Mad Pain and Martian Pain)", "domain": "Fungsionalisme vs Identitas Pikiran"},
    {"num": 69, "slug": "kengerian", "original_title_en": "The Horror", "philosopher": "Paradoks Tragedi & Seni Horor", "domain": "Estetika Emosi Negatif"},
    {"num": 70, "slug": "inspektur_datang", "original_title_en": "An Inspector Calls", "philosopher": "Tanggung Jawab Kolektif", "domain": "Etika Sosial & Kesalahan Sistemik"},
    {"num": 71, "slug": "penopang_hidup", "original_title_en": "Life Support", "philosopher": "Bioetika Akhir Hayat (Eutanasia)", "domain": "Bioetika & Batas Hak Hidup"},
    {"num": 72, "slug": "bebaskan_percy", "original_title_en": "Free Percy", "philosopher": "Etika Hewan & Kebebasan", "domain": "Hak Hewan & Kesejahteraan Non-Manusia"},
    {"num": 73, "slug": "menjadi_kelelawar", "original_title_en": "Being a Bat", "philosopher": "Thomas Nagel", "domain": "Kualia Subjektif & Kesenjangan Eksplanatori"},
    {"num": 74, "slug": "bumi_kembar_dan_air", "original_title_en": "Water, Water, Everywhere", "philosopher": "Hilary Putnam (Twin Earth)", "domain": "Eksternalisme Semantik & Makna Kata"},
    {"num": 75, "slug": "cincin_kegaiban", "original_title_en": "The Ring of Gyges", "philosopher": "Plato (Politeia)", "domain": "Psikologi Moral & Keadilan Batin"},
    {"num": 76, "slug": "jaringan_kepala", "original_title_en": "Net Head", "philosopher": "Andy Clark & David Chalmers (Extended Mind)", "domain": "Pikiran yang Diperluas & Teknologi"},
    {"num": 77, "slug": "kambing_hitam", "original_title_en": "The Scapegoat", "philosopher": "Utilitarianisme & Hak Prosedural", "domain": "Keadilan Prosedural vs Kemanfaatan Publik"},
    {"num": 78, "slug": "taruhan_eksistensi", "original_title_en": "Gambling on God", "philosopher": "Blaise Pascal (Pascal's Wager)", "domain": "Teori Keputusan Epistemik Religius"},
    {"num": 79, "slug": "rekayasa_perilaku", "original_title_en": "A Clockwork Orange", "philosopher": "Anthony Burgess & Kebebasan Moral", "domain": "Kehendak Bebas & Otonomi Berbuat Jahat"},
    {"num": 80, "slug": "akal_dan_nurani", "original_title_en": "Hearts and Heads", "philosopher": "Etika Kepedulian vs Etika Keadilan", "domain": "Emosi Moral vs Rasionalitas Dingin"},
    {"num": 81, "slug": "rasa_dan_nalar", "original_title_en": "Sense and Sensibility", "philosopher": "Hume vs Kant pada Estetika", "domain": "Subjektivisme vs Objektivisme Nilai"},
    {"num": 82, "slug": "penumpang_gelap", "original_title_en": "The Freeloader", "philosopher": "Free-Rider Problem & Kontrak Sosial", "domain": "Tindakan Kolektif & Kewajiban Bersama"},
    {"num": 83, "slug": "kaidah_kencana", "original_title_en": "The Golden Rule", "philosopher": "Etika Timbal Balik Universal", "domain": "Kaidah Emas & Batas Simetri Moral"},
    {"num": 84, "slug": "prinsip_kenikmatan", "original_title_en": "The Pleasure Principle", "philosopher": "Hedonisme Kuantitatif vs Kualitatif", "domain": "Filsafat Kesejahteraan & Kenikmatan"},
    {"num": 85, "slug": "pria_tanpa_tempat", "original_title_en": "The Nowhere Man", "philosopher": "Identitas & Ruang Sosial", "domain": "Kewarganegaraan & Hak Berpijak"},
    {"num": 86, "slug": "seni_demi_seni", "original_title_en": "Art for Art's Sake", "philosopher": "Estetisisme vs Moralitas Seni", "domain": "Otonomi Seni & Pertimbangan Moral"},
    {"num": 87, "slug": "ketimpangan_yang_adil", "original_title_en": "Fair Inequality", "philosopher": "Prinsip Perbedaan John Rawls", "domain": "Distribusi Kekayaan & Keadilan Ekonomi"},
    {"num": 88, "slug": "amnesia_total", "original_title_en": "Total Lack of Recall", "philosopher": "Pertanggungjawaban & Memori", "domain": "Hukum Pidana & Kesinambungan Ego"},
    {"num": 89, "slug": "membunuh_dan_membiarkan_mati", "original_title_en": "Kill and Let Die", "philosopher": "James Rachels / Aksi vs Omissi", "domain": "Distingsi Tindakan Aktif vs Pasif"},
    {"num": 90, "slug": "sesuatu_yang_tak_kita_kenal", "original_title_en": "Something We Know Not What", "philosopher": "John Locke (Substansi Material)", "domain": "Metafisika Esensi & Sifat Benda"},
    {"num": 91, "slug": "tiada_yang_terluka", "original_title_en": "No One Gets Hurt", "philosopher": "Harm Principle J.S. Mill", "domain": "Moralitas Tanpa Korban & Batas Hukum"},
    {"num": 92, "slug": "pemerintahan_diri", "original_title_en": "Autogovernment", "philosopher": "Anarkisme Filosofis & Otonomi", "domain": "Legitimasi Otoritas Negara"},
    {"num": 93, "slug": "zombi_filosofis", "original_title_en": "Zombies", "philosopher": "David Chalmers (Philosophical Zombies)", "domain": "Filsafat Kesadaran & Fisikalisme"},
    {"num": 94, "slug": "paradoks_tumpukan_pajak", "original_title_en": "The Sorites Tax", "philosopher": "Paradoks Sorites (Vagueness)", "domain": "Logika Ketaksaan & Batas Kuantitatif"},
    {"num": 95, "slug": "masalah_kejahatan", "original_title_en": "The Problem of Evil", "philosopher": "Teodise & Kemahakuasaan Tuhan", "domain": "Filsafat Ketuhanan & Kejahatan"},
    {"num": 96, "slug": "keluarga_terlebih_dahulu", "original_title_en": "Family First", "philosopher": "Parsialitas Moral vs Imparsialitas", "domain": "Etika Kewajiban Khusus vs Universal"},
    {"num": 97, "slug": "keberuntungan_moral", "original_title_en": "Moral Luck", "philosopher": "Thomas Nagel & Bernard Williams", "domain": "Tanggung Jawab Moral & Kontingensi"},
    {"num": 98, "slug": "mesin_pengalaman", "original_title_en": "The Experience Machine", "philosopher": "Robert Nozick", "domain": "Hedonisme vs Realitas Otentik"},
    {"num": 99, "slug": "beri_ruang_bagi_perdamaian", "original_title_en": "Give Peace a Chance", "philosopher": "Pasifisme & Pertahanan Diri", "domain": "Etika Anti-Kekerasan Mutlak"},
    {"num": 100, "slug": "rahasia_kedai_kopi", "original_title_en": "The Nest Cafe", "philosopher": "Julian Baggini (Konsumsi Berkesadaran)", "domain": "Etika Konsumerisme Global"}
]

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{story_title_id} — Eksperimen Pemikiran Filosofis</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <style>
    :root {{
      --bg-canvas: #F9F7F2;
      --bg-surface: #FFFFFF;
      --bg-surface-soft: #F4F0E8;
      --border-subtle: #E6DFD3;
      --border-strong: #D3C9B8;
      --text-main: #1F1D1A;
      --text-muted: #6B6457;
      --accent-terracotta: #A6442E;
      --accent-amber: #B45309;
      --accent-olive: #3F5E38;
      --accent-ink: #1B2430;
      --shadow-sm: 0 2px 8px rgba(31, 29, 26, 0.04);
      --shadow-md: 0 8px 24px rgba(31, 29, 26, 0.06);
      --radius-md: 14px;
      --radius-lg: 20px;
      --radius-full: 9999px;
    }}
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: var(--bg-canvas);
      color: var(--text-main);
      font-family: 'Plus Jakarta Sans', sans-serif;
      line-height: 1.75;
      padding: 0 20px 80px;
    }}
    .progress-bar-fixed {{
      position: fixed; top: 0; left: 0; width: 0%; height: 4px;
      background: linear-gradient(90deg, var(--accent-terracotta), var(--accent-amber));
      z-index: 1000; transition: width 0.1s ease;
    }}
    .container {{
      max-width: 800px;
      margin: 0 auto;
      background: var(--bg-surface);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-lg);
      padding: clamp(24px, 5vw, 55px);
      box-shadow: var(--shadow-md);
      margin-top: 30px;
    }}
    .top-nav {{
      display: flex; justify-content: space-between; align-items: center;
      margin-bottom: 25px; padding-bottom: 14px; border-bottom: 1px solid var(--border-subtle);
      font-size: 13px; font-family: 'JetBrains Mono', monospace; color: var(--text-muted);
    }}
    .badge {{
      display: inline-block; padding: 4px 12px; border-radius: var(--radius-full);
      font-weight: 600; font-size: 11px; text-transform: uppercase; letter-spacing: 0.08em;
      background: #FBF0ED; color: var(--accent-terracotta); border: 1px solid rgba(166,68,46,0.2);
    }}
    .hero-header {{ text-align: center; margin-bottom: 35px; }}
    .hero-title {{
      font-family: 'Cinzel', serif; font-size: clamp(26px, 4vw, 36px);
      color: var(--accent-ink); line-height: 1.25; margin-bottom: 12px; font-weight: 700;
    }}
    .hero-subtitle {{
      font-family: 'Newsreader', serif; font-size: 18px; font-style: italic;
      color: var(--text-muted); max-width: 620px; margin: 0 auto; line-height: 1.5;
    }}
    
    .narrative-body {{
      font-family: 'Newsreader', serif; font-size: 18.5px; line-height: 1.85; color: #2A2723;
    }}
    .narrative-body p {{ margin-bottom: 20px; font-weight: 400; }}
    .dialogue-box {{
      background: #F8F6F0; border-left: 3px solid var(--accent-terracotta);
      padding: 16px 20px; margin: 22px 0; border-radius: 0 var(--radius-md) var(--radius-md) 0;
      font-family: 'Plus Jakarta Sans', sans-serif; font-size: 14.5px; line-height: 1.65;
    }}
    .dialogue-speaker {{
      font-weight: 700; color: var(--accent-terracotta); font-size: 12px;
      text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 6px;
    }}

    .fork-card {{
      background: #FAF7F2; border: 1px solid var(--border-strong); border-radius: var(--radius-lg);
      padding: 28px; margin: 40px 0; box-shadow: var(--shadow-sm);
    }}
    .fork-header {{ text-align: center; margin-bottom: 20px; }}
    .fork-title {{
      font-family: 'Cinzel', serif; font-size: 20px; color: var(--accent-ink); margin-bottom: 6px;
    }}
    .fork-desc {{ font-size: 14px; color: var(--text-muted); }}
    .fork-options {{
      display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 18px;
    }}
    @media (max-width: 640px) {{ .fork-options {{ grid-template-columns: 1fr; }} }}
    .fork-btn {{
      background: #FFF; border: 1.5px solid var(--border-strong); border-radius: var(--radius-md);
      padding: 16px 18px; text-align: left; cursor: pointer; transition: all 0.2s ease;
      font-family: 'Plus Jakarta Sans', sans-serif;
    }}
    .fork-btn:hover {{
      border-color: var(--accent-terracotta); box-shadow: var(--shadow-md); transform: translateY(-2px);
    }}
    .fork-label {{ font-weight: 700; font-size: 14.5px; color: var(--accent-ink); margin-bottom: 4px; }}
    .fork-subtext {{ font-size: 12px; color: var(--text-muted); line-height: 1.45; }}
    .fork-feedback {{
      margin-top: 20px; padding: 16px; border-radius: var(--radius-md);
      background: #FFF; border: 1px solid var(--border-subtle); display: none;
      font-size: 14px; line-height: 1.6;
    }}

    .section-title {{
      font-family: 'Cinzel', serif; font-size: 19px; color: var(--accent-ink);
      border-bottom: 2px solid var(--border-subtle); padding-bottom: 8px;
      margin: 40px 0 22px; text-transform: uppercase; letter-spacing: 0.05em;
    }}
    .reflection-grid {{
      display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-bottom: 35px;
    }}
    @media (max-width: 640px) {{ .reflection-grid {{ grid-template-columns: 1fr; }} }}
    .reflection-card {{
      background: #FFF; border: 1px solid var(--border-subtle); border-radius: var(--radius-md);
      padding: 16px 18px; box-shadow: var(--shadow-sm);
    }}
    .reflection-card h4 {{
      font-size: 14px; font-weight: 700; color: var(--accent-terracotta); margin-bottom: 6px;
    }}
    .reflection-card p {{ font-size: 13px; color: var(--text-muted); line-height: 1.55; }}

    .lens-tabs {{
      display: flex; gap: 6px; border-bottom: 1px solid var(--border-subtle); margin-bottom: 18px;
    }}
    .lens-tab-btn {{
      padding: 8px 16px; background: none; border: none; border-bottom: 3px solid transparent;
      cursor: pointer; font-size: 13px; font-weight: 600; color: var(--text-muted);
      font-family: 'Plus Jakarta Sans', sans-serif;
    }}
    .lens-tab-btn.active {{
      color: var(--accent-terracotta); border-bottom-color: var(--accent-terracotta);
    }}
    .lens-content {{
      background: var(--bg-surface-soft); border-radius: var(--radius-md); padding: 20px;
      border: 1px solid var(--border-subtle); display: none;
    }}
    .lens-content.active {{ display: block; }}
    .lens-content h4 {{ font-size: 15px; color: var(--accent-ink); margin-bottom: 6px; }}
    .lens-content p {{ font-size: 13.5px; color: var(--text-muted); line-height: 1.6; }}

    .quiz-card {{
      background: #FFF; border: 1px solid var(--border-strong); border-radius: var(--radius-md);
      padding: 22px; margin-bottom: 20px;
    }}
    .quiz-question {{ font-weight: 700; font-size: 14.5px; color: var(--accent-ink); margin-bottom: 14px; line-height: 1.5; }}
    .quiz-option {{
      display: flex; align-items: flex-start; gap: 12px; margin-bottom: 9px;
      font-size: 14px; line-height: 1.55; cursor: pointer; padding: 11px 14px; border-radius: 8px;
      border: 1px solid var(--border-subtle); background: #FFF; transition: all 0.15s ease;
      user-select: none;
    }}
    .quiz-option:hover {{
      background: var(--bg-surface-soft); border-color: var(--border-medium);
    }}
    .quiz-option:has(input:checked) {{
      border-color: var(--accent-terracotta); background: #FDF9F7;
    }}
    .quiz-option input[type="radio"],
    .quiz-option input[type="checkbox"] {{
      appearance: auto;
      margin: 0;
      margin-top: 3px;
      width: 16px;
      height: 16px;
      flex-shrink: 0;
      cursor: pointer;
      accent-color: var(--accent-terracotta);
    }}
    .quiz-option span {{
      flex: 1;
      line-height: 1.55;
    }}
    .quiz-btn {{
      background: var(--accent-ink); color: #FFF; border: none; padding: 9px 20px;
      border-radius: var(--radius-full); font-size: 12.5px; font-weight: 600; cursor: pointer;
      margin-top: 10px; font-family: 'Plus Jakarta Sans', sans-serif; transition: background 0.15s ease;
    }}
    .quiz-btn:hover {{ background: var(--accent-terracotta); }}
    .quiz-feedback {{
      margin-top: 14px; padding: 12px 16px; border-radius: 8px; font-size: 13px;
      line-height: 1.55; display: none;
    }}
    .quiz-feedback.success {{ background: #EDF4EA; border: 1px solid rgba(63,94,56,0.3); color: var(--accent-olive); }}
    .quiz-feedback.error {{ background: #FDF1EE; border: 1px solid rgba(166,68,46,0.3); color: var(--accent-terracotta); }}

    .journal-box {{
      margin-top: 35px; padding: 22px; background: #FFF9F2; border: 1px dashed var(--accent-amber);
      border-radius: var(--radius-md);
    }}
    .journal-box h4 {{ font-size: 14.5px; color: var(--accent-amber); margin-bottom: 6px; }}
    .journal-textarea {{
      width: 100%; height: 100px; padding: 12px; border: 1px solid var(--border-strong);
      border-radius: 8px; font-family: 'Plus Jakarta Sans', sans-serif; font-size: 13px;
      resize: vertical; background: #FFF;
    }}
    .journal-save-btn {{
      margin-top: 8px; background: var(--accent-amber); color: #FFF; border: none;
      padding: 7px 16px; border-radius: var(--radius-full); font-size: 12px; font-weight: 600;
      cursor: pointer;
    }}
    .journal-saved-hint {{ font-size: 11.5px; color: var(--accent-olive); margin-left: 8px; display: none; }}
  </style>
</head>
<body>
  <div class="progress-bar-fixed" id="reading-bar"></div>

  <main class="container">
    <nav class="top-nav">
      <span class="badge">Eksperimen Pemikiran</span>
      <span>{domain}</span>
      <span style="color:var(--accent-terracotta);">{philosopher}</span>
    </nav>

    <header class="hero-header">
      <h1 class="hero-title">{story_title_id}</h1>
      <p class="hero-subtitle">
        {story_subtitle_id}
      </p>
    </header>

    <!-- NARRATIVE BODY -->
    <article class="narrative-body">
      {narrative_html}
    </article>

    <!-- FORK DECISION SIMULATOR -->
    {fork_section_html}

    <!-- 4 REFLECTION POINTS -->
    <h3 class="section-title">Poin-Poin Perenungan Filosofis</h3>
    <div class="reflection-grid">
      {reflection_cards_html}
    </div>

    <!-- 3-LENS DIALECTICAL SWITCHER -->
    <h3 class="section-title">3 Lensa Dialektika Analisis</h3>
    <div class="lens-tabs">
      <button class="lens-tab-btn active" onclick="switchLens('lens-1', this)">{lens_1_title}</button>
      <button class="lens-tab-btn" onclick="switchLens('lens-2', this)">{lens_2_title}</button>
      <button class="lens-tab-btn" onclick="switchLens('lens-3', this)">{lens_3_title}</button>
    </div>

    <div class="lens-content active" id="lens-1">
      <h4>{lens_1_headline}</h4>
      <p>{lens_1_body}</p>
    </div>

    <div class="lens-content" id="lens-2">
      <h4>{lens_2_headline}</h4>
      <p>{lens_2_body}</p>
    </div>

    <div class="lens-content" id="lens-3">
      <h4>{lens_3_headline}</h4>
      <p>{lens_3_body}</p>
    </div>

    <!-- INTERACTIVE QUIZZES -->
    <h3 class="section-title">Kuis Evaluasi Pemahaman</h3>
    {quizzes_html}

    <!-- JOURNAL REFLECTION -->
    <div class="journal-box">
      <h4>📓 Jurnal Refleksi Mandiri</h4>
      <p style="font-size:13px; color:var(--text-muted); margin-bottom:10px;">
        {journal_prompt}
      </p>
      <textarea class="journal-textarea" id="journal-input" placeholder="Tuliskan perenungan filosofis Anda di sini..."></textarea>
      <div>
        <button class="journal-save-btn" onclick="saveJournal()">Simpan Catatan Lokal</button>
        <span class="journal-saved-hint" id="journal-hint">✓ Tersimpan otomatis di peramban Anda.</span>
      </div>
    </div>
  </main>

  <script>
    // Reading Progress
    window.addEventListener('scroll', () => {{
      const winScroll = document.documentElement.scrollTop;
      const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
      const scrolled = (winScroll / height) * 100;
      document.getElementById('reading-bar').style.width = scrolled + '%';
    }});

    // Lens Switcher
    function switchLens(lensId, btn) {{
      document.querySelectorAll('.lens-tab-btn').forEach(b => b.classList.remove('active'));
      document.querySelectorAll('.lens-content').forEach(c => c.classList.remove('active'));
      const activeBtn = btn || (window.event && window.event.target ? window.event.target.closest('.lens-tab-btn') : null);
      if (activeBtn) activeBtn.classList.add('active');
      const targetContent = document.getElementById(lensId);
      if (targetContent) targetContent.classList.add('active');
    }}

    {custom_js_code}

    // LocalStorage Journal
    const STORAGE_KEY = 'reimagined_story_{entry_num_str}_journal';
    window.addEventListener('DOMContentLoaded', () => {{
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved) document.getElementById('journal-input').value = saved;
    }});
    function saveJournal() {{
      const val = document.getElementById('journal-input').value;
      localStorage.setItem(STORAGE_KEY, val);
      const hint = document.getElementById('journal-hint');
      hint.style.display = 'inline';
      setTimeout(() => hint.style.display = 'none', 3000);
    }}
  </script>
</body>
</html>
"""

def convert_md_inline(text):
    if not text:
        return text
    # Convert bold: **text** -> <strong>text</strong>
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    # Convert italic: *text* -> <em>text</em>
    text = re.sub(r'(?<!\*)\*([^*<>]+?)\*(?!\*)', r'<em>\1</em>', text)
    return text

def init_reimagined_state():
    os.makedirs(REIMAGINED_DIR, exist_ok=True)
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, 'r', encoding='utf-8') as f:
                state = json.load(f)
                return state
        except Exception:
            pass

    # Build fresh initial state
    items = []
    for meta in ENTRIES_META:
        num = meta['num']
        items.append({
            'num': num,
            'slug': meta['slug'],
            'original_title_en': meta['original_title_en'],
            'philosopher': meta['philosopher'],
            'domain': meta['domain'],
            'story_title_id': None,
            'story_subtitle_id': None,
            'status': 'PENDING',
            'filename': None,
            'completed_at': None
        })

    # Register the existing completed files (002, 003, 012)
    completed_map = {
        2: {"slug": "transkripsi_kesadaran_rs_otak", "title": "Garis Hayat yang Terbelah", "subtitle": "Ketika proses pemindahan pola kesadaran berhasil melahirkan kembali raga yang utuh, sementara napas yang lama terbangun dan dihadapkan pada detik-detik terakhirnya."},
        3: {"slug": "audit_kejujuran_kepulauan_kei", "title": "Audit Kejujuran di Pulau Terpencil", "subtitle": "Ketika seorang pemeriksa senior menolak memercayai laporan kas tanpa kebocoran karena bertentangan dengan tiga puluh tahun pengalamannya membongkar tabiat manusia."},
        12: {"slug": "gubahan_fana_studio_cikini", "title": "Gubahan Nada yang Terhapus", "subtitle": "Ketika seorang kurator arsip tergoda merekam secara diam-diam sebuah simfoni agung yang dirancang sang komposer untuk melenyapkan kodenya sendiri begitu suara usai bergetar."}
    }

    for item in items:
        n = item['num']
        if n in completed_map:
            c = completed_map[n]
            item['status'] = 'DONE'
            item['slug'] = c['slug']
            item['story_title_id'] = c['title']
            item['story_subtitle_id'] = c['subtitle']
            item['filename'] = f"{n:03d}_{c['slug']}.html"
            item['completed_at'] = datetime.datetime.now().isoformat()

    state = {
        'project_id': 'Baggini-Reimagined-100',
        'total_entries': len(items),
        'completed_count': len([x for x in items if x['status'] == 'DONE']),
        'status': 'IN_PROGRESS',
        'last_updated': datetime.datetime.now().isoformat(),
        'items': items
    }
    save_state(state)
    sync_manifests(state)
    generate_index_html(state)
    return state

def save_state(state):
    state['last_updated'] = datetime.datetime.now().isoformat()
    state['completed_count'] = len([x for x in state['items'] if x['status'] == 'DONE'])
    if state['completed_count'] == state['total_entries']:
        state['status'] = 'COMPLETED'
    else:
        state['status'] = 'IN_PROGRESS'

    tmp_file = f"{STATE_FILE}.tmp"
    with open(tmp_file, 'w', encoding='utf-8') as f:
        json.dump(state, f, indent=2, ensure_ascii=False)
    os.replace(tmp_file, STATE_FILE)

def sync_manifests(state):
    manifest_data = {
        'project_id': state['project_id'],
        'title': 'Baggini Deep Re-imagined Philosophical Thought Experiments',
        'total': state['total_entries'],
        'completed': state['completed_count'],
        'percentage': round((state['completed_count'] / state['total_entries']) * 100, 2),
        'status': state['status'],
        'last_updated': state['last_updated'],
        'directory': REIMAGINED_DIR,
        'index_html': INDEX_HTML,
        'items': state['items']
    }
    with open(MANIFEST_JSON, 'w', encoding='utf-8') as f:
        json.dump(manifest_data, f, indent=2, ensure_ascii=False)

    pct = manifest_data['percentage']
    md_content = f"""# 📋 MANIFEST AUDIT: RE-IMAGINED PHILOSOPHICAL STORIES (NON-LITERAL TRANSPOSITION)

**ID Proyek:** `{state['project_id']}`  
**Total Eksperimen:** {state['total_entries']} Cerita Rekonstruksi  
**Progres Selesai:** **{state['completed_count']} / {state['total_entries']}** ({pct}%)  
**Status Audit:** `{state['status']}`  
**Pembaruan Terakhir:** `{state['last_updated']}`  
**Direktori Output:** [`{REIMAGINED_DIR}/`](file:///C:/tmp/pig/{REIMAGINED_DIR})  
**Portal Indeks:** [`{INDEX_HTML}`](file:///C:/tmp/pig/{INDEX_HTML})  

---

## 🛡️ Standar Kualitas & Kontrak Tata Kelola (Subtle & Mature Isomorphism)

1. **Transposisi Non-Harfiah Isomorfik Murni (*Deep Isomorphism*):**  
   Setiap cerita mengusung struktur masalah, ketegangan, dan dilema filosofis yang 100% identik dengan eksperimen asli, namun dikemas dalam skenario baru yang orisinal, segar, dan berakar pada dinamika sosial, psikologis, atau institusional manusia (bukan sekadar menukar variabel fisik permukaan).
2. **Nir-Template AI-Slop & Diksi Alami (*No Clunky Administrative Labels*):**  
   Dilarang keras memasang kotak label alamat formal (seperti 'Latar: Gedung X Lantai Y') atau menaburkan nama-nama lokasi Indonesia secara kaku dan berulang. Cerita wajib mengalir secara alami, cerdas, bernapas sastrawi, dan membumi.
3. **Kedaulatan Semesta Mandiri (*Zero Non-Sequitur Leakage*):**  
   Seluruh bagian narasi, 4 poin perenungan, 3 lensa dialektika, soal kuis, hingga umpan balik kunci jawaban wajib beroperasi 100% di dalam semesta skenario baru tanpa kebocoran tokoh, objek, atau geografi cerita asli.
4. **Nir-Notasi Markdown Mentah (*Strict HTML Rendering Contract*):**  
   Seluruh teks konten wajib ter-render 100% ke dalam tag HTML semantik murni (`<em>...</em>`, `<strong>...</strong>`), bebas dari sintaksis markdown mentah seperti asterisk (`*`, `**`).
5. **Tipografi Editorial yang Anggun & Tenang:**  
   Menggunakan *Newsreader Serif* regular (`18.5px`, `font-weight: 400`, `line-height: 1.85`), tanpa paragraf pembuka tebal agresif (`p.lead`), dan tanpa tema gelap bawaan (*warm paper palette* `#F9F7F2`).
6. **Rangkaian Fitur Interaktif Wajib:**  
   - *Reading Progress Bar*
   - *Fork Decision Simulator*
   - *4 Poin Perenungan Filosofis Mendalam*
   - *3 Lensa Dialektika Analisis*
   - *Kuis Interaktif Mandiri dengan Analisis Kunci*
   - *Jurnal Refleksi Mandiri dengan LocalStorage Autosave*

---

## 📊 Matriks Status 100 Cerita Rekonstruksi

| No | Judul Cerita Baru | Judul Asli (EN) | Filsuf / Tokoh Terkait | Domain Filosofis | Status | Berkas HTML |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- |
"""
    for item in state['items']:
        num_str = f"{item['num']:03d}"
        title = item.get('story_title_id') or '—'
        orig = item.get('original_title_en') or '—'
        phil = item.get('philosopher') or '—'
        domain = item.get('domain') or '—'
        st = item['status']
        st_badge = "✅ SELESAI" if st == 'DONE' else "⏳ PENDING"
        fname = item.get('filename') or '—'
        if fname != '—':
            link = f"[{fname}]({fname})"
        else:
            link = "—"
        md_content += f"| {num_str} | **{title}** | {orig} | {phil} | {domain} | {st_badge} | {link} |\n"

    with open(MANIFEST_MD, 'w', encoding='utf-8') as f:
        f.write(md_content)

def get_domain_cluster(domain_str):
    d = domain_str.lower()
    if any(k in d for k in ['epistemologi', 'pengetahuan', 'skeptis', 'kebenaran', 'falsifikasi', 'pengalaman', 'firasat', 'realitas radikal']):
        return 'epistemologi', 'Epistemologi & Pengetahuan'
    elif any(k in d for k in ['etika', 'keadilan', 'moral', 'utilitas', 'hak', 'tabu', 'kewajiban', 'pasifisme', 'bioetika', 'tindakan', 'konsumerisme']):
        return 'etika', 'Etika & Keadilan'
    elif any(k in d for k in ['pikiran', 'kesadaran', 'kualia', 'zombi', 'dualisme', 'otak', 'fungsionalisme', 'identitas personal', 'ego', 'ingatan']):
        return 'pikiran', 'Pikiran & Kesadaran'
    elif any(k in d for k in ['metafisika', 'waktu', 'ruang', 'gerak', 'substansi', 'esensi', 'kebermaknaan', 'keabadian', 'ontologi']):
        return 'metafisika', 'Metafisika & Waktu'
    elif any(k in d for k in ['politik', 'negara', 'hukum', 'otoritas', 'kedaulatan', 'kebebasan', 'pemerintahan', 'kekayaan']):
        return 'politik', 'Politik & Hukum'
    elif any(k in d for k in ['bahasa', 'logika', 'semantik', 'sorites', 'sintaksis', 'terjemahan', 'ketaksaan']):
        return 'bahasa', 'Bahasa & Logika'
    elif any(k in d for k in ['seni', 'estetika', 'agama', 'tuhan', 'kejahatan', 'eksistensialisme', 'hedonisme', 'makna hidup', 'nilai']):
        return 'eksistensialisme', 'Eksistensialisme, Seni & Agama'
    return 'etika', 'Etika & Keadilan'

def generate_index_html(state):
    cards_html = ""
    cluster_counts = {}

    for item in state['items']:
        num_str = f"{item['num']:03d}"
        cluster_id, cluster_name = get_domain_cluster(item['domain'])
        cluster_counts[cluster_id] = cluster_counts.get(cluster_id, 0) + 1

        title_text = item['story_title_id'] or item['original_title_en']
        subtitle_text = item['story_subtitle_id'] or ""
        link_href = item['filename']
        phil_text = item['philosopher']
        domain_text = item['domain']

        cards_html += f"""
        <article class="story-card" data-cluster="{cluster_id}" data-domain="{domain_text}" data-num="{num_str}" data-title="{title_text.lower()}" data-phil="{phil_text.lower()}" data-sub="{subtitle_text.lower()}">
          <div class="card-header-meta">
            <span class="card-num-badge">№ {num_str}</span>
            <span class="card-domain-pill">{domain_text}</span>
          </div>
          <h3 class="card-title"><a href="{link_href}">{title_text}</a></h3>
          <p class="card-premise">{subtitle_text}</p>
          <div class="card-inspiration">
            <span class="insp-icon">🏛️</span>
            <span class="insp-text">{phil_text}</span>
          </div>
          <div class="card-actions">
            <a href="{link_href}" class="card-explore-btn">
              <span>Mulai Eksplorasi</span>
              <span class="btn-arrow">→</span>
            </a>
          </div>
        </article>
        """

    index_page_content = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Pigura Pikiran — 100 Eksperimen Pemikiran Filosofis Terbesar Peradaban</title>
  <meta name="description" content="Antologi digital interaktif 100 eksperimen pemikiran filosofis kanonik: menjelajahi batas etika, paradoks logika, misteri kesadaran, dan hakikat realitas.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
  <style>
    :root {{
      --bg-canvas: #F9F7F2;
      --bg-surface: #FFFFFF;
      --bg-surface-soft: #F4EFE6;
      --bg-surface-elevated: #FAF6EF;
      --border-subtle: #E8E2D5;
      --border-medium: #D8CEBE;
      --border-strong: #BAAC96;
      --text-headline: #181614;
      --text-body: #2C2824;
      --text-muted: #6E6659;
      --text-faint: #968D7D;
      --accent-terracotta: #9B3922;
      --accent-terracotta-light: #F7ECE8;
      --accent-amber: #A35008;
      --accent-amber-light: #FBF2E5;
      --accent-olive: #33542E;
      --accent-olive-light: #EBF2E9;
      --accent-ink: #111827;
      --shadow-sm: 0 2px 8px rgba(24, 22, 20, 0.04);
      --shadow-md: 0 10px 30px rgba(24, 22, 20, 0.06);
      --shadow-hover: 0 16px 36px rgba(24, 22, 20, 0.1);
      --radius-sm: 8px;
      --radius-md: 14px;
      --radius-lg: 22px;
      --radius-full: 9999px;
    }}

    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

    body {{
      background: var(--bg-canvas);
      color: var(--text-body);
      font-family: 'Plus Jakarta Sans', sans-serif;
      line-height: 1.65;
      -webkit-font-smoothing: antialiased;
    }}

    /* TOP NAVBAR */
    .top-header {{
      background: rgba(249, 247, 242, 0.92);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border-subtle);
      position: sticky; top: 0; z-index: 100;
    }}
    .top-header-inner {{
      max-width: 1240px; margin: 0 auto; padding: 16px 24px;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .brand-logo {{
      display: flex; align-items: center; gap: 12px; text-decoration: none; color: var(--text-headline);
    }}
    .brand-emblem {{
      width: 36px; height: 36px; border-radius: var(--radius-sm);
      background: var(--accent-ink); color: #FFF; display: flex; align-items: center;
      justify-content: center; font-family: 'Cinzel', serif; font-size: 18px; font-weight: 700;
    }}
    .brand-text {{
      display: flex; flex-direction: column;
    }}
    .brand-name {{
      font-family: 'Cinzel', serif; font-size: 17px; font-weight: 800; letter-spacing: 0.06em;
      color: var(--text-headline); line-height: 1.1;
    }}
    .brand-tagline {{
      font-size: 11px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.12em;
      color: var(--accent-terracotta); margin-top: 2px;
    }}
    .nav-stats {{
      display: flex; gap: 20px; align-items: center; font-size: 13px; font-weight: 600; color: var(--text-muted);
    }}
    .stat-pill {{
      background: var(--bg-surface-soft); padding: 5px 12px; border-radius: var(--radius-full);
      border: 1px solid var(--border-subtle); display: flex; align-items: center; gap: 6px;
    }}
    .stat-pill strong {{ color: var(--accent-ink); font-weight: 700; }}

    /* HERO SECTION */
    .hero-section {{
      padding: 60px 24px 45px; text-align: center; max-width: 960px; margin: 0 auto;
    }}
    .hero-badge {{
      display: inline-flex; align-items: center; gap: 8px; padding: 6px 16px;
      border-radius: var(--radius-full); background: var(--accent-terracotta-light);
      border: 1px solid rgba(155, 57, 34, 0.2); color: var(--accent-terracotta);
      font-size: 11.5px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.14em;
      margin-bottom: 24px;
    }}
    .hero-title {{
      font-family: 'Cinzel', serif; font-size: clamp(32px, 5.2vw, 54px);
      font-weight: 800; color: var(--text-headline); line-height: 1.15;
      letter-spacing: -0.01em; margin-bottom: 20px;
    }}
    .hero-subtitle {{
      font-family: 'Newsreader', serif; font-size: clamp(18px, 2.3vw, 22px);
      font-style: italic; color: var(--text-muted); line-height: 1.6;
      max-width: 780px; margin: 0 auto 35px;
    }}

    /* STATS OVERVIEW ROW */
    .curation-stats-grid {{
      display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px;
      max-width: 860px; margin: 0 auto;
    }}
    @media (max-width: 768px) {{ .curation-stats-grid {{ grid-template-columns: repeat(2, 1fr); }} }}
    .curation-stat-card {{
      background: var(--bg-surface); border: 1px solid var(--border-subtle);
      border-radius: var(--radius-md); padding: 14px 18px; text-align: center;
      box-shadow: var(--shadow-sm);
    }}
    .curation-stat-num {{
      font-family: 'Cinzel', serif; font-size: 24px; font-weight: 800;
      color: var(--accent-ink); line-height: 1.2;
    }}
    .curation-stat-label {{
      font-size: 12px; font-weight: 600; color: var(--text-muted); margin-top: 2px;
    }}

    /* DISCOVERY HUB */
    .discovery-section {{
      max-width: 1240px; margin: 40px auto 0; padding: 0 24px;
    }}
    .search-filter-panel {{
      background: var(--bg-surface); border: 1px solid var(--border-medium);
      border-radius: var(--radius-lg); padding: 24px 28px; box-shadow: var(--shadow-sm);
      margin-bottom: 35px;
    }}
    .search-bar-row {{
      display: flex; gap: 14px; margin-bottom: 20px; flex-wrap: wrap; align-items: center;
    }}
    .search-input-wrapper {{
      flex: 1; min-width: 280px; position: relative;
    }}
    .search-icon {{
      position: absolute; left: 18px; top: 50%; transform: translateY(-50%);
      color: var(--text-faint); font-size: 17px; pointer-events: none;
    }}
    .search-box {{
      width: 100%; padding: 14px 18px 14px 48px; border-radius: var(--radius-full);
      border: 1.5px solid var(--border-medium); background: var(--bg-canvas);
      font-size: 15px; font-family: 'Plus Jakarta Sans', sans-serif; color: var(--text-headline);
      outline: none; transition: all 0.2s ease;
    }}
    .search-box:focus {{
      border-color: var(--accent-terracotta); background: #FFF;
      box-shadow: 0 0 0 4px rgba(155, 57, 34, 0.08);
    }}
    .sort-wrapper {{
      display: flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 600; color: var(--text-muted);
    }}
    .sort-select {{
      padding: 12px 18px; border-radius: var(--radius-full); border: 1.5px solid var(--border-medium);
      background: var(--bg-canvas); font-size: 13.5px; font-weight: 600; color: var(--text-headline);
      cursor: pointer; outline: none; font-family: 'Plus Jakarta Sans', sans-serif;
    }}

    /* FILTER PILLS */
    .filter-chips-label {{
      font-size: 11.5px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.1em;
      color: var(--text-muted); margin-bottom: 10px; display: block;
    }}
    .filter-chips-wrap {{
      display: flex; gap: 8px; flex-wrap: wrap;
    }}
    .filter-chip {{
      padding: 8px 16px; border-radius: var(--radius-full); border: 1px solid var(--border-subtle);
      background: var(--bg-surface-soft); font-size: 12.5px; font-weight: 600; color: var(--text-muted);
      cursor: pointer; transition: all 0.15s ease; user-select: none;
    }}
    .filter-chip:hover {{
      background: var(--border-medium); color: var(--text-headline);
    }}
    .filter-chip.active {{
      background: var(--accent-ink); color: #FFF; border-color: var(--accent-ink);
    }}

    /* RESULTS META BAR */
    .results-meta-bar {{
      display: flex; justify-content: space-between; align-items: center;
      margin-bottom: 24px; padding: 0 4px; font-size: 13.5px; color: var(--text-muted);
    }}
    .results-count-text strong {{ color: var(--text-headline); }}

    /* STORIES GRID */
    .stories-grid {{
      display: grid; grid-template-columns: repeat(auto-fill, minmax(350px, 1fr)); gap: 24px;
      margin-bottom: 70px;
    }}
    @media (max-width: 640px) {{ .stories-grid {{ grid-template-columns: 1fr; }} }}

    /* STORY CARD */
    .story-card {{
      background: var(--bg-surface); border: 1px solid var(--border-subtle);
      border-radius: var(--radius-lg); padding: 26px 26px 22px; display: flex;
      flex-direction: column; box-shadow: var(--shadow-sm);
      transition: transform 0.25s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.25s ease, border-color 0.25s ease;
      position: relative;
    }}
    .story-card:hover {{
      transform: translateY(-4px); box-shadow: var(--shadow-hover); border-color: var(--border-strong);
    }}

    .card-header-meta {{
      display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px;
    }}
    .card-num-badge {{
      font-family: 'JetBrains Mono', monospace; font-size: 12px; font-weight: 700;
      color: var(--accent-terracotta); background: var(--accent-terracotta-light);
      padding: 3px 9px; border-radius: var(--radius-full); border: 1px solid rgba(155, 57, 34, 0.15);
    }}
    .card-domain-pill {{
      font-size: 11px; font-weight: 600; color: var(--text-muted); background: var(--bg-surface-soft);
      padding: 3px 10px; border-radius: var(--radius-full); border: 1px solid var(--border-subtle);
      max-width: 65%; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
    }}

    .card-title {{
      font-family: 'Cinzel', serif; font-size: 19px; font-weight: 700; color: var(--accent-ink);
      line-height: 1.35; margin-bottom: 10px; letter-spacing: -0.01em;
    }}
    .card-title a {{
      color: inherit; text-decoration: none; transition: color 0.15s ease;
    }}
    .card-title a:hover {{ color: var(--accent-terracotta); }}

    .card-premise {{
      font-family: 'Newsreader', serif; font-size: 15px; color: var(--text-muted);
      line-height: 1.6; margin-bottom: 20px; flex: 1; font-weight: 400;
    }}

    .card-inspiration {{
      display: flex; align-items: center; gap: 8px; font-size: 12.5px; color: var(--accent-amber);
      background: var(--accent-amber-light); padding: 7px 12px; border-radius: var(--radius-sm);
      margin-bottom: 18px; border: 1px solid rgba(163, 80, 8, 0.12); font-weight: 600;
    }}
    .insp-icon {{ font-size: 14px; flex-shrink: 0; }}
    .insp-text {{ overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }}

    .card-actions {{
      margin-top: auto; padding-top: 14px; border-top: 1px solid var(--border-subtle);
    }}
    .card-explore-btn {{
      display: flex; justify-content: space-between; align-items: center; width: 100%;
      padding: 11px 18px; border-radius: var(--radius-full); background: var(--bg-surface-soft);
      color: var(--accent-ink); font-size: 13px; font-weight: 700; text-decoration: none;
      border: 1px solid var(--border-medium); transition: all 0.2s ease;
    }}
    .card-explore-btn:hover {{
      background: var(--accent-terracotta); color: #FFF; border-color: var(--accent-terracotta);
      box-shadow: 0 4px 14px rgba(155, 57, 34, 0.25);
    }}
    .btn-arrow {{
      font-size: 15px; transition: transform 0.2s ease;
    }}
    .card-explore-btn:hover .btn-arrow {{
      transform: translateX(4px);
    }}

    /* EMPTY SEARCH STATE */
    .empty-state {{
      grid-column: 1 / -1; background: var(--bg-surface); border: 1px dashed var(--border-strong);
      border-radius: var(--radius-lg); padding: 60px 20px; text-align: center; display: none;
    }}
    .empty-icon {{ font-size: 40px; margin-bottom: 12px; }}
    .empty-title {{ font-family: 'Cinzel', serif; font-size: 20px; color: var(--text-headline); margin-bottom: 6px; }}
    .empty-desc {{ font-size: 14px; color: var(--text-muted); margin-bottom: 20px; }}
    .empty-reset-btn {{
      padding: 10px 22px; border-radius: var(--radius-full); background: var(--accent-ink);
      color: #FFF; border: none; font-size: 13px; font-weight: 600; cursor: pointer;
    }}

    /* PUBLICATION FOOTER */
    .site-footer {{
      background: var(--bg-surface); border-top: 1px solid var(--border-subtle);
      padding: 50px 24px 60px; margin-top: 60px;
    }}
    .footer-inner {{
      max-width: 1240px; margin: 0 auto; text-align: center;
    }}
    .footer-emblem {{
      font-family: 'Cinzel', serif; font-size: 22px; font-weight: 800;
      color: var(--text-headline); letter-spacing: 0.08em; margin-bottom: 10px;
    }}
    .footer-tagline {{
      font-family: 'Newsreader', serif; font-size: 16px; font-style: italic;
      color: var(--text-muted); max-width: 620px; margin: 0 auto 24px;
    }}
    .footer-copy {{
      font-size: 12.5px; color: var(--text-faint); border-top: 1px solid var(--border-subtle);
      padding-top: 20px; max-width: 500px; margin: 0 auto;
    }}
  </style>
</head>
<body>

  <!-- TOP HEADER -->
  <header class="top-header">
    <div class="top-header-inner">
      <a href="index.html" class="brand-logo">
        <div class="brand-emblem">Ψ</div>
        <div class="brand-text">
          <span class="brand-name">PIGURA PIKIRAN</span>
          <span class="brand-tagline">Antologi Eksperimen Pemikiran</span>
        </div>
      </a>
      <div class="nav-stats">
        <div class="stat-pill"><strong>100</strong> Cerita Kanonik</div>
        <div class="stat-pill"><strong>100%</strong> Interaktif</div>
      </div>
    </div>
  </header>

  <!-- HERO SECTION -->
  <section class="hero-section">
    <div class="hero-badge">Koleksi Kanonik Filsafat & Paradoks Nalar</div>
    <h1 class="hero-title">100 Eksperimen Pemikiran Terbesar Peradaban</h1>
    <p class="hero-subtitle">
      Jelajahi labirin dilema moral, paradoks logika, misteri kesadaran budi, dan hakikat realitas semesta melalui 100 eksplorasi naratif interaktif yang menantang akal budi manusia.
    </p>

    <!-- METRIC STATS -->
    <div class="curation-stats-grid">
      <div class="curation-stat-card">
        <div class="curation-stat-num">100</div>
        <div class="curation-stat-label">Narasi Filosofis</div>
      </div>
      <div class="curation-stat-card">
        <div class="curation-stat-num">400</div>
        <div class="curation-stat-label">Poin Refleksi Kritis</div>
      </div>
      <div class="curation-stat-card">
        <div class="curation-stat-num">300</div>
        <div class="curation-stat-label">Lensa Dialektika</div>
      </div>
      <div class="curation-stat-card">
        <div class="curation-stat-num">200</div>
        <div class="curation-stat-label">Evaluasi Nalar Interaktif</div>
      </div>
    </div>
  </section>

  <!-- DISCOVERY & FILTER SECTION -->
  <main class="discovery-section">
    <div class="search-filter-panel">
      <div class="search-bar-row">
        <div class="search-input-wrapper">
          <span class="search-icon">🔍</span>
          <input type="text" class="search-box" id="search-input" placeholder="Cari judul cerita, nama filsuf (Plato, Kant, Descartes...), konsep, atau kata kunci..." autocomplete="off">
        </div>
        <div class="sort-wrapper">
          <span>Urutkan:</span>
          <select class="sort-select" id="sort-select">
            <option value="num-asc">Nomor (001 → 100)</option>
            <option value="num-desc">Nomor (100 → 001)</option>
            <option value="title-asc">Judul (A → Z)</option>
          </select>
        </div>
      </div>

      <span class="filter-chips-label">Saring Berdasarkan Domain Kajian:</span>
      <div class="filter-chips-wrap" id="filter-chips">
        <button class="filter-chip active" data-filter="all">Semua (100)</button>
        <button class="filter-chip" data-filter="epistemologi">Epistemologi & Pengetahuan</button>
        <button class="filter-chip" data-filter="etika">Etika & Keadilan</button>
        <button class="filter-chip" data-filter="pikiran">Pikiran & Kesadaran</button>
        <button class="filter-chip" data-filter="metafisika">Metafisika & Waktu</button>
        <button class="filter-chip" data-filter="politik">Politik & Hukum</button>
        <button class="filter-chip" data-filter="bahasa">Bahasa & Logika</button>
        <button class="filter-chip" data-filter="eksistensialisme">Eksistensialisme, Seni & Agama</button>
      </div>
    </div>

    <div class="results-meta-bar">
      <div class="results-count-text" id="results-count-text">Menampilkan <strong>100</strong> dari <strong>100</strong> Eksperimen</div>
    </div>

    <!-- STORIES GRID -->
    <div class="stories-grid" id="stories-grid">
      {cards_html}

      <div class="empty-state" id="empty-state">
        <div class="empty-icon">📜</div>
        <h4 class="empty-title">Eksperimen Tidak Ditemukan</h4>
        <p class="empty-desc">Tidak ada cerita yang cocok dengan kata kunci atau filter domain yang Anda pilih.</p>
        <button class="empty-reset-btn" onclick="resetFilters()">Reset Pencarian</button>
      </div>
    </div>
  </main>

  <!-- PUBLICATION FOOTER -->
  <footer class="site-footer">
    <div class="footer-inner">
      <div class="footer-emblem">PIGURA PIKIRAN</div>
      <p class="footer-tagline">
        "Kehidupan yang tidak teruji dan tidak diperiksa adalah kehidupan yang tidak layak dijalani." — Sokrates
      </p>
      <p class="footer-copy">
        Antologi Digital 100 Eksperimen Pemikiran Filosofis. Dirancang untuk menghidupkan dialektika klasik dalam ruang eksplorasi kontemporer yang jernih, mandiri, dan bermartabat.
      </p>
    </div>
  </footer>

  <script>
    const searchInput = document.getElementById('search-input');
    const sortSelect = document.getElementById('sort-select');
    const filterChips = document.querySelectorAll('.filter-chip');
    const storiesGrid = document.getElementById('stories-grid');
    const emptyState = document.getElementById('empty-state');
    const resultsCountText = document.getElementById('results-count-text');

    let currentFilter = 'all';
    let currentSearch = '';

    function applyFilterAndSort() {{
      const cards = Array.from(document.querySelectorAll('.story-card'));
      let visibleCount = 0;

      cards.forEach(card => {{
        const cluster = card.getAttribute('data-cluster');
        const num = card.getAttribute('data-num');
        const title = card.getAttribute('data-title') || '';
        const phil = card.getAttribute('data-phil') || '';
        const sub = card.getAttribute('data-sub') || '';
        const domain = (card.getAttribute('data-domain') || '').toLowerCase();

        const matchesFilter = (currentFilter === 'all' || cluster === currentFilter);
        const searchTarget = (num + ' ' + title + ' ' + phil + ' ' + sub + ' ' + domain);
        const matchesSearch = !currentSearch || searchTarget.includes(currentSearch);

        if (matchesFilter && matchesSearch) {{
          card.style.display = 'flex';
          visibleCount++;
        }} else {{
          card.style.display = 'none';
        }}
      }});

      resultsCountText.innerHTML = 'Menampilkan <strong>' + visibleCount + '</strong> dari <strong>' + cards.length + '</strong> Eksperimen';

      if (visibleCount === 0) {{
        emptyState.style.display = 'block';
      }} else {{
        emptyState.style.display = 'none';
      }}
    }}

    searchInput.addEventListener('input', (e) => {{
      currentSearch = e.target.value.toLowerCase().trim();
      applyFilterAndSort();
    }});

    filterChips.forEach(chip => {{
      chip.addEventListener('click', () => {{
        filterChips.forEach(c => c.classList.remove('active'));
        chip.classList.add('active');
        currentFilter = chip.getAttribute('data-filter');
        applyFilterAndSort();
      }});
    }});

    sortSelect.addEventListener('change', () => {{
      const sortMode = sortSelect.value;
      const cards = Array.from(document.querySelectorAll('.story-card'));
      
      cards.sort((a, b) => {{
        if (sortMode === 'num-asc') {{
          return parseInt(a.getAttribute('data-num')) - parseInt(b.getAttribute('data-num'));
        }} else if (sortMode === 'num-desc') {{
          return parseInt(b.getAttribute('data-num')) - parseInt(a.getAttribute('data-num'));
        }} else if (sortMode === 'title-asc') {{
          return a.getAttribute('data-title').localeCompare(b.getAttribute('data-title'));
        }}
        return 0;
      }});

      cards.forEach(card => storiesGrid.appendChild(card));
      storiesGrid.appendChild(emptyState);
    }});

    function resetFilters() {{
      searchInput.value = '';
      currentSearch = '';
      currentFilter = 'all';
      filterChips.forEach(c => c.classList.remove('active'));
      document.querySelector('.filter-chip[data-filter=\"all\"]').classList.add('active');
      sortSelect.value = 'num-asc';
      applyFilterAndSort();
    }}
  </script>
</body>
</html>
"""
    with open(INDEX_HTML, 'w', encoding='utf-8') as f:
        f.write(index_page_content)


def record_reimagined_story(
    num,
    slug,
    story_title_id,
    story_subtitle_id,
    narrative_html,
    fork_section_html,
    reflection_points,
    lens_data,
    quizzes_data,
    journal_prompt,
    custom_js_code=""
):
    state = init_reimagined_state()
    entry_num_str = f"{num:03d}"
    filename = f"{entry_num_str}_{slug}.html"
    filepath = os.path.join(REIMAGINED_DIR, filename)

    # Sanitize inputs
    story_title_id = convert_md_inline(story_title_id)
    story_subtitle_id = convert_md_inline(story_subtitle_id)
    narrative_html = convert_md_inline(narrative_html)
    fork_section_html = convert_md_inline(fork_section_html)
    journal_prompt = convert_md_inline(journal_prompt)
    custom_js_code = convert_md_inline(custom_js_code)

    meta = next((m for m in ENTRIES_META if m['num'] == num), None)
    domain = meta['domain'] if meta else "Filsafat & Refleksi"
    philosopher = meta['philosopher'] if meta else "Filsuf Terkait"

    # Build Reflection Cards HTML
    reflection_cards_html = ""
    for idx, ref in enumerate(reflection_points, 1):
        ref_title = convert_md_inline(ref['title'])
        ref_body = convert_md_inline(ref['body'])
        reflection_cards_html += f"""
        <div class="reflection-card">
          <h4>{idx}. {ref_title}</h4>
          <p>{ref_body}</p>
        </div>
        """

    # Build Quizzes HTML
    quizzes_html = ""
    quiz_js_blocks = []

    for q_idx, q in enumerate(quizzes_data, 1):
        q_id = f"q{q_idx}"
        q_question = convert_md_inline(q['question'])
        options_html = ""
        input_type = "radio" if q['type'] == 'single' else "checkbox"

        for opt in q['options']:
            opt_text = convert_md_inline(opt['text'])
            options_html += f"""
            <label class="quiz-option">
              <input type="{input_type}" name="{q_id}" value="{opt['key']}">
              <span><strong>{opt['key']}.</strong> {opt_text}</span>
            </label>
            """

        quizzes_html += f"""
        <div class="quiz-card">
          <div class="quiz-question">{q_idx}. {q_question}</div>
          {options_html}
          <button class="quiz-btn" onclick="checkQuiz_{q_id}()">Periksa Jawaban</button>
          <div class="quiz-feedback" id="{q_id}-feedback"></div>
        </div>
        """

        if q['type'] == 'single':
            correct_val = q['correct']
            expl_body = convert_md_inline(q['explanation'])
            msg_succ = json.dumps(f"<strong>Tepat Sekali! (Opsi {correct_val})</strong><br>{expl_body}")
            msg_err = json.dumps(f"<strong>Kurang Tepat.</strong><br>Jawaban yang tepat adalah <strong>{correct_val}</strong>. {expl_body}")
            quiz_js_blocks.append(f"""
            function checkQuiz_{q_id}() {{
              const selected = document.querySelector('input[name="{q_id}"]:checked');
              const fb = document.getElementById('{q_id}-feedback');
              fb.style.display = 'block';
              if (!selected) {{
                fb.className = 'quiz-feedback error';
                fb.innerText = 'Silakan pilih salah satu opsi jawaban terlebih dahulu!';
                return;
              }}
              if (selected.value === '{correct_val}') {{
                fb.className = 'quiz-feedback success';
                fb.innerHTML = {msg_succ};
              }} else {{
                fb.className = 'quiz-feedback error';
                fb.innerHTML = {msg_err};
              }}
            }}
            """)
        else:
            correct_keys_json = json.dumps(sorted(q['correct']))
            expl_body = convert_md_inline(q['explanation'])
            expl_json = json.dumps(expl_body)
            quiz_js_blocks.append(f"""
            function checkQuiz_{q_id}() {{
              const checked = Array.from(document.querySelectorAll('input[name="{q_id}"]:checked')).map(el => el.value).sort();
              const fb = document.getElementById('{q_id}-feedback');
              fb.style.display = 'block';
              const correct = {correct_keys_json};
              const isCorrect = JSON.stringify(checked) === JSON.stringify(correct);
              const expl = {expl_json};
              if (isCorrect) {{
                fb.className = 'quiz-feedback success';
                fb.innerHTML = '<strong>Luar Biasa! Jawaban Anda Benar (' + correct.join(', ') + ').</strong><br>' + expl;
              }} else {{
                fb.className = 'quiz-feedback error';
                fb.innerHTML = '<strong>Jawaban Belum Lengkap/Tepat.</strong><br>Kombinasi yang benar adalah <strong>' + correct.join(', ') + '</strong>. ' + expl;
              }}
            }}
            """)

    generated_js = "\n".join(quiz_js_blocks) + "\n" + custom_js_code

    rendered_html = HTML_TEMPLATE.format(
        entry_num_str=entry_num_str,
        story_title_id=story_title_id,
        story_subtitle_id=story_subtitle_id,
        domain=domain,
        philosopher=philosopher,
        narrative_html=narrative_html,
        fork_section_html=fork_section_html,
        reflection_cards_html=reflection_cards_html,
        lens_1_title=convert_md_inline(lens_data['lens_1']['title']),
        lens_1_headline=convert_md_inline(lens_data['lens_1']['headline']),
        lens_1_body=convert_md_inline(lens_data['lens_1']['body']),
        lens_2_title=convert_md_inline(lens_data['lens_2']['title']),
        lens_2_headline=convert_md_inline(lens_data['lens_2']['headline']),
        lens_2_body=convert_md_inline(lens_data['lens_2']['body']),
        lens_3_title=convert_md_inline(lens_data['lens_3']['title']),
        lens_3_headline=convert_md_inline(lens_data['lens_3']['headline']),
        lens_3_body=convert_md_inline(lens_data['lens_3']['body']),
        quizzes_html=quizzes_html,
        journal_prompt=journal_prompt,
        custom_js_code=generated_js
    )

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(rendered_html)

    # Update item in state
    item = next((x for x in state['items'] if x['num'] == num), None)
    if item:
        item['status'] = 'DONE'
        item['slug'] = slug
        item['story_title_id'] = story_title_id
        item['story_subtitle_id'] = story_subtitle_id
        item['filename'] = filename
        item['completed_at'] = datetime.datetime.now().isoformat()

    save_state(state)
    sync_manifests(state)
    generate_index_html(state)
    print(f"[REIMAGINED RECORDED] #{entry_num_str} -> {filepath}")

if __name__ == "__main__":
    st = init_reimagined_state()
    print(f"Re-imagined Project Initialized: {st['completed_count']}/{st['total_entries']} completed.")

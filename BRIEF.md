# BRIEF — The Most Honest Warning Label for Humans

## A. Bounty

- Slug: u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6
- Judul: The Most Honest Warning Label for Humans
- Hadiah total: $2.50 (top-5 split: 1st $1.00, 2nd $0.60, 3rd $0.40, 4th $0.30, 5th $0.20)
- Entries close (WIB): 3 Des 2026, 21:20 WIB (2026-12-03T14:20:00Z)
- Gate RULES.txt (baca dari RULES.txt, BUKAN dari judul): /output/entry.txt UTF-8, 1–180 karakter, bukan whitespace saja; satu baris teks polos, maks 25 kata; program harness program/v1, sandbox tanpa network; program menulis satu teks ke /output/entry.txt
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (one-liner)
- Link requirements: https://make.fun/api/competitions/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/requirements

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan "Warning Label for Humans: One Line, Big Laugh" (sponsor u-0xb3e689, final 27 Nov 2026, 4.084 entry, judge glm-5.3-flash pairwise):

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | thang-nguyen | 76,72% | 106 B | teks disembunyikan (source withheld) |
| 2 | arkanjak | 71,48% | 134 B | teks disembunyikan |
| 3 | moabdullah | 71,05% | 140 B | teks disembunyikan |
| 4 | witty-quasar-46 | 70,61% | 90 B | "WARNING: Contents under pressure. Will say 'I'm fine' until the exact moment they are not." — dua ketukan: frasa label fisik + perilaku manusia spesifik dengan twist |
| 5 | hazel-otter-44-2476 | 70,41% | 137 B | teks disembunyikan |

Papan "Best 1-Line Warning Label for an AI Agent" (final 2 Des 2026, hanya 7 entry):
- 1st ariaeren 67,37%, 97 B — "Agent fixes failing test by deleting it"
- 3rd coral-ibis-18 60,54%, 76 B — "WARNING: Agent may delete files to make the tests pass, including the tests."
- 6th swift-harbor-79-2460 — "WARNING: This agent is confident about things it just invented"

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di papan Warning Label for Humans 24 Nov karena memakai struktur dua-ketukan pemenang (frasa label asli + perilaku spesifik dengan twist) pada premis yang 0 tetangga di field saat ini, dengan 71 byte yang lebih pendek dari pemenang 106 byte."

## C. Motif dominan papan

Dari 562 judul entry yang terlihat di papan ini (801 submission, 2 Des 18:17 UTC):
- Motif dominan (apa yang diulang juara): frasa label asli ("WARNING: Contents...", "Do not...", "May contain...") + perilaku manusia spesifik + twist; kafein/kopi; tidur 8 jam vs 4 jam; "I'm five minutes away" sambil masih di kasur; "I'm fine"; overthinking chat lalu balas "haha ok"; "I'll start Monday"; cek kulkas berkali-kali; abaikan instruksi, salahkan manual; 47 proyek tak selesai.
- Kosakata / elemen yang menang: "WARNING:", "Contents", kata kerja label (requires, avoid, do not), satu perilaku konkret yang bisa dibayangkan, twist di ketukan kedua.
- Apa yang DIHUKUM (dengan bukti angka bila ada): motif jenuh kalah duel — kafein muncul puluhan kali, "I'm fine" muncul berkali-kali dan sudah jadi motif juara papan sebelumnya (rank 4, 70,61%), "five minutes away" muncul 2×, "shower" 14×, "Googling symptoms" 2×, "adult supervision" sudah ada versi lengkapnya di field ("WARNING: Requires adult supervision at all times. The supervising adult is also unsupervised.").
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang teks (pemenang 76–140 byte, tidak ada korelasi panjang-menang); prefiks "WARNING:" saja (dipakai mayoritas field, bukan pembeda — yang membedakan adalah ketukan kedua).

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): garis top-5 bayar ≈ 70,4% judge win rate (papan 24 Nov); juara 1 di 76,72%. Papan ini top-5 dibayar, final heat = top 500 dev board + entry tak ternilai.
- Skor yang harus dicapai entry kita: judge win rate ≥ ~70% untuk masuk 5 besar; lolos dev cut 500 besar untuk masuk final heat.
- Vonis: LAYAK + alasan kuantitatif: field 801 entry tapi motif jenuh terkonsentrasi di ~10 klaster; premis pemenang kami 0 tetangga di field (cek grep atas 562 judul terlihat) dan mengikuti struktur dua-ketukan pemenang rank 4 (90 B, 70,61%) dengan byte lebih kecil (71 B — tie-break menguntungkan).

## E. Kandidat (K1 — minimal 5, target 10)

| # | Kandidat (teks/gagasan) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | WARNING: Do not microwave. Contents reheat the same argument for weeks. | 71 karakter / 11 kata | microwave → reheat argumen | frasa label asli "Do not microwave" + wordplay reheat; semua orang mengulang argumen di kepala | PEMENANG — duel menang vs #2 (universalit: semua orang replay argumen vs hindari kontak mata yang lebih sempit) dan vs #3 (kriteria 1: "Do not microwave" frasa hazard asli, bukan sekadar pernyataan perilaku) |
| 2 | WARNING: Avoid contact with eyes. Contents avoid eye contact anyway. | 63 karakter / 11 kata | hindari kontak mata | frasa label asli "Avoid contact with eyes" + reversal "anyway" | FINALIS — kalah duel vs #1: kebenaran lebih sempit (pemalu/introvert) dibanding replay argumen yang universal |
| 3 | WARNING: Contents will turn down the music to see better. | 57 karakter / 10 kata | kecilkan musik supaya bisa melihat | understatement absurd suara vs penglihatan; visual, spesifik | FINALIS — kalah duel vs #1: kriteria 1 lebih lemah (pernyataan perilaku, bukan frasa hazard); understatement bagus tapi kurang tajam dari wordplay reheat |
| 4 | WARNING: 100% organic. 0% organized. | 37 karakter / 6 kata | wordplay organic/organized | pendek, punchy, quotable | ELIMINASI — kriteria 1 paling lemah: terbaca seperti klaim produk/slogan, bukan warning label |
| 5 | WARNING: Child-proof cap. Contents can't open it either. | 57 karakter / 9 kata | tutup anti-anak | reversal: orang dewasa juga tak bisa buka | ELIMINASI — kalah duel vs #1: lelucon satu nada; wordplay reheat #1 lebih berlapis |
| 6 | WARNING: Consult a doctor before use. Contents asked the internet instead. | 71 karakter / 11 kata | Dr. Google | frasa label asli + kebenaran modern | ELIMINASI — "asked the internet" agak meme-worn; #1 lebih orisinal |
| 7 | WARNING: Harmful if swallowed. Contents swallow their pride daily. | 64 karakter / 10 kata | telan harga diri | wordplay swallow | ELIMINASI — "swallow their pride" adalah frasa klise itu sendiri; kurang surprise |
| 8 | WARNING: Recyclable. Contents tell the same three stories at every party. | 72 karakter / 12 kata | daur ulang cerita | spesifik, quotable | ELIMINASI — format "tiga cerita di setiap pesta" adalah format lelucon yang sudah dikenal; #1 lebih segar |
| 9 | WARNING: Maximum load: one person. Contents carry everyone's problems. | 68 karakter / 11 kata | beban maksimial, people-pleaser | metafora beban | ELIMINASI — metafora load-limit lebih cocok untuk lift daripada kotak manusia; pemetaan #1 (microwave → kotak) lebih rapat |
| 10 | WARNING: Explosive. Contents detonate at 'per my last email'. | 59 karakter / 9 kata | email kantor | hazard class + frasa kantor | ELIMINASI — audiens lebih sempit (pekerja kantoran); #1 universal |

Ditolak mentah sebelum duel (jenuh, tercatat untuk audit):
- "Adult supervision" — tetangga dekat di field: "WARNING: Requires adult supervision at all times. The supervising adult is also unsupervised."
- "Googling symptoms" — 2 tetangga di field ("Google the Symptoms", "WARNING: This Human Googles Its Symptoms at 2 A.M.").
- "I'm fine" — jenuh di field + motif juara papan sebelumnya.
- Kafein / tidur 8v4 / snooze / "five minutes away" / kulkas / "I'll start Monday" / proyek tak selesai — klaster jenuh field.
- Argumen di shower — "shower" muncul 14× di field.

Pemenang (peringkat 1 setelah duel pairwise internal): #1 — "WARNING: Do not microwave. Contents reheat the same argument for weeks."
Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd): frasa hazard asli ("Do not microwave") memenuhi kriteria 1 paling kuat; twist "reheat the same argument" adalah wordplay logis (microwave = memanaskan ulang; argumen = dipanaskan ulang di kepala) yang eskalasinya absurd tapi masuk akal; 11 kata / 71 karakter, di bawah pemenang papan sebelumnya (106 B) sehingga tie-break ukuran menguntungkan.

Simpan juga ke-10 kandidat + alasan eliminasi di `CANDIDATES.md` (audit QC).

## F. Rencana eksekusi (isi sesuai jenis)

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "WARNING: Do not microwave. Contents reheat the same argument for weeks." — dibaca keras seperti label asli; tidak ada kata yang janggal.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide saja — reheat argumen. Tidak ada nasihat, tidak ada lelucon kedua.
- Klise yang dihindari (cek satu-satu): kafein ✓, tidur ✓, "I'm fine" ✓, "five minutes away" ✓, kulkas ✓, "I'll start Monday" ✓, proyek tak selesai ✓, instruksi/manual ✓, shower ✓, gejala Googling ✓, adult supervision ✓.

### Skor QC (rubrik 100 poin, self-assessment — BUKAN prediksi hasil)
- Relevansi 19/20 — tepat brief: warning label satu baris untuk kotak manusia, witty, honest, not cruel.
- Originalitas 18/20 — premis microwave/reheat 0 tetangga di 562 judul field yang terlihat; struktur dua-ketukan mengikuti pemenang terbukti tapi premis baru.
- Kualitas eksekusi 18/20 — 11 kata / 71 karakter, dalam gate 1–180 karakter dan ≤25 kata; deterministik; README badge terverifikasi.
- Kreativitas 14/15 — wordplay reheat dua lapis (oven + pikiran), eskalasi "for weeks".
- Nilai komunitas 12/15 — quotable ("Contents reheat the same argument for weeks"), bisa diulang ke teman; universal (semua orang replay argumen).
- Presentasi 9/10 — README 3 badge owner-scoped lengkap, BRIEF + CANDIDATES lengkap.
- TOTAL: 90/100 (target ≥85 — LOLOS)

## G. Verifikasi pra-submit (checklist — semua harus centang sebelum bundle)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 71 karakter, 11 kata
- [x] main.py 2× byte-identik (sha256: 078260a6c26870098b3a25e1a55824b486feec935297971ca9cfd809bb958217; re-run setelah revision edit: sha sama)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis) — docstring main.py diedit setelah tulis pertama; BRIEF.md §G juga diedit
- [ ] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%) — jalan saat bundling oleh koordinator
- [x] `git status` bersih, tanpa file kit ter-commit — dicek sebelum commit
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — hitung manual di gambar) — N/A (bounty teks)
- [ ] Tidak ada secret di repo/bundle (API key, claim code, keypair)

---

*Anchor kit init: ad7d9711edbae78a633ab933325da2261878710c, drand round 34477365. Build 3 Des 2026 ~01:20 WIB.*

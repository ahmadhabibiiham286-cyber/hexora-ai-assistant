# 🟣 Roadmap Hexora 1.0–5.0

Arah pengembangan bertahap dengan status, prinsip, dan kriteria penerimaan yang jelas.

## 🟣 Cara Membaca Roadmap

Roadmap menjelaskan arah dan kriteria, bukan jaminan tanggal rilis. Fitur yang sudah ada dapat berubah berdasarkan tes, kontribusi, dan prioritas pemeliharaan.

| Status | Makna |
| --- | --- |
| Tersedia | Perilaku ada pada source saat ini dan dapat diuji. |
| Direncanakan | Gagasan belum dijamin menjadi rilis. |
| Eksperimen | Prototipe boleh berubah atau dibatalkan. |
| Ditunda | Ada alasan biaya, kompatibilitas, keamanan, atau pemeliharaan. |

## 🟣 Versi 1.0 — Nebula CLI (Fondasi)

Fokus 1.0 adalah aplikasi terminal kecil, dapat dibaca, dan offline.

| Area | Fondasi saat ini |
| --- | --- |
| CLI | Mode interaktif, argumen satu kali, opsi versi/info. |
| Command | Registry 50 perintah slash. |
| Core | Chatbot, Brain, Memory, Session, Personality, Emotion. |
| Data | JSON jokes, quotes, facts, quiz, dictionary, responses. |
| Quality | pytest, Ruff, GitHub Actions. |
| Distribution | Source Python, setup metadata, Docker. |

Sebelum menyebut fitur 1.0 stabil, jalankan seluruh test suite, periksa kompatibilitas Python yang dideklarasikan, dan sinkronkan dokumentasi.

## 🟣 Versi 2.0 — Orbit Stabil (Rencana)

Tujuannya memperkuat kompatibilitas penyimpanan dan konsistensi API sebelum menambah kompleksitas UI.

| Usulan | Kriteria penerimaan |
| --- | --- |
| Format memori berversi | File lama dapat dibaca atau diberi migrasi eksplisit. |
| Ekspor/impor profil | Format dapat diperiksa dan pengguna menyetujui operasi. |
| SQLite opsional | JSON tetap didukung; migrasi dapat diuji. |
| CI lintas OS | Job OS berbeda tidak bergantung pada data developer. |
| Penyimpanan aman | Jelaskan batas enkripsi dan izin file secara jujur. |

## 🟣 Versi 3.0 — Galaksi Plugin (Rencana)

Plugin perlu dibangun hanya setelah kontrak API, lifecycle, dan permission boundary jelas.

| Komponen calon | Pertanyaan desain sebelum rilis |
| --- | --- |
| Manifest | Bagaimana identitas, versi, dan dependency divalidasi? |
| Izin | Apakah plugin boleh membaca file, jaringan, atau environment? |
| Lifecycle | Bagaimana load, unload, error, dan konflik command ditangani? |
| Distribusi | Bagaimana sumber plugin diverifikasi dan diperbarui? |
| Pengujian | Bagaimana plugin diuji tanpa memuat kode tak tepercaya? |

Plugin harus opt-in dan tidak boleh memperoleh akses sistem luas tanpa persetujuan pengguna.

## 🟣 Versi 4.0 — Observatorium (Rencana)

Fokus yang mungkin adalah aksesibilitas terminal, navigasi keyboard, tema, dan API dokumentasi stabil.

Keluaran non-ANSI harus tetap tersedia. Teks alternatif untuk warna dan spinner perlu direncanakan.

UI web lokal, bila dipertimbangkan, harus memiliki batas localhost, proteksi CSRF, lifecycle server, dan halaman privasi.

Evaluasi aksesibilitas perlu melibatkan pengguna alat bantu, bukan hanya pemeriksaan kode.

## 🟣 Versi 5.0 — Semesta Offline (Eksplorasi)

Integrasi model bahasa lokal dapat dieksplorasi sebagai adapter opsional. Versi dasar harus tetap ringan dan dapat berjalan tanpa model.

Knowledge packs harus memiliki sumber, lisensi, ukuran, versi, dan prosedur penghapusan.

Pencarian semantik lokal perlu punya benchmark kualitas, penggunaan RAM/CPU, dan mode tanpa indeks.

Tidak ada fitur masa depan yang boleh mengirim profil keluar perangkat secara diam-diam.

## 🟣 Tema Lintas Versi

| Tema | Ukuran keberhasilan |
| --- | --- |
| Privasi | Data yang tersimpan, lokasi, retensi, dan penghapusan didokumentasikan. |
| Offline | Tes runtime dapat dijalankan tanpa endpoint internet. |
| Kualitas | Perilaku baru mempunyai tes regresi yang bermakna. |
| Aksesibilitas | Command tetap dapat dibaca tanpa warna terminal. |
| Maintainability | Modul baru memiliki kontrak kecil dan dokumentasi. |
| Keterbukaan | Isu, roadmap, dan batasan tidak mengklaim status palsu. |

## 🟣 Proses Mengusulkan Fitur

Jelaskan masalah pengguna, bukan hanya teknologi yang ingin dipakai.

Uraikan alur offline dan dampak data lokal.

Sebutkan pilihan minimal yang dapat menyelesaikan masalah.

Catat platform, kompatibilitas, dan dependensi baru.

Tentukan cara menguji hasil dan mencegah regresi.

Gunakan issue atau diskusi repository sesuai template.

## 🟣 Kriteria Masuk Rilis

Semua test lulus pada konfigurasi yang didukung.

Ruff check bersih dan format kode konsisten.

README dan halaman docs diperbarui untuk perubahan pengguna.

Changelog membedakan penambahan, perbaikan, dan perubahan breaking.

Dataset JSON valid dan tidak memuat rahasia atau materi tanpa izin.

Build/install instructions dicoba pada lingkungan terisolasi.

## 🟣 Contoh Entri Roadmap

```text
Judul: Ekspor profil JSON
Status: Usulan
Masalah: Pengguna belum punya alur portabel untuk backup profil.
Batas: Tidak mengunggah data; file ekspor dibuat lokal.
Validasi: Round-trip export/import menggunakan tmp_path.
Dokumentasi: api.md, cara_pakai.md, FAQ.
```

Gunakan format contoh tersebut untuk membedakan ide dari implementasi yang telah selesai.

## 🟣 Gerbang Keputusan Perubahan Besar

| Gerbang | Pertanyaan wajib |
| --- | --- |
| Masalah pengguna | Siapa yang terbantu dan tugas apa yang lebih mudah? |
| Privasi | Data apa yang dibaca, disimpan, atau dikirim? |
| Offline | Apakah fitur tetap opsional ketika jaringan tidak tersedia? |
| Keamanan | Apakah input pengguna dapat menjalankan kode atau mengakses file? |
| Kompatibilitas | Apakah API atau format simpan berubah? |
| Pengujian | Apa tes yang gagal sebelum perubahan dan lulus sesudahnya? |
| Dokumentasi | Halaman apa yang perlu diperbarui? |
| Pemeliharaan | Siapa yang memperbaiki fitur bila dependensi berubah? |

## 🟣 Contoh Catatan Rilis

```markdown
## 2.0.0

### Ditambahkan
- Ekspor profil ke file lokal.

### Diubah
- Format memori memakai versi skema.

### Kompatibilitas
- File format lama tetap dapat dimuat melalui migrasi.

### Validasi
- pytest lulus pada sistem operasi yang didukung.
```

Catatan tersebut merupakan contoh format, bukan klaim bahwa versi 2.0 telah dirilis.

## 🟣 Menjaga Roadmap Tetap Realistis

Pisahkan pekerjaan yang sudah merged dari usulan yang belum memiliki implementasi.

Tautkan usulan ke issue yang memiliki konteks dan kriteria penerimaan.

Hindari menetapkan tanggal rilis sebelum kapasitas pemeliharaan diketahui.

Hapus atau revisi item yang tidak lagi menyelesaikan kebutuhan pengguna.

Periksa dokumentasi dan keamanan sebagai bagian dari estimasi, bukan pekerjaan tambahan yang dilupakan.

## 🟣 Ringkasan

Roadmap adalah dokumen hidup. Usulan dapat berubah, ditunda, atau ditolak bila tidak memenuhi prinsip privasi, offline, dan pemeliharaan.

# Inspeksi Visual Porositas Sambungan Las (Weld Porosity Detection)

Proyek ini bertujuan untuk mendeteksi cacat pori (*porosity*) pada permukaan sambungan las (*weld seam*) dan menghitung rasio luas pori terhadap area las menggunakan teknik Pengolahan Citra Digital (PCD) konvensional tanpa model *deep learning*.

Proyek ini disusun untuk memenuhi **Tugas Berbasis Masalah Mata Kuliah Computer Vision** (Semester 5 - D4 Teknik Elektronika).

---

## 🛠️ Prasyarat & Kebutuhan Perangkat Lunak

Sebelum menjalankan program, pastikan Anda telah menginstal **Python 3.8+** dan beberapa modul pendukung berikut:

* **NumPy:** Pengolahan matriks citra
* **OpenCV (`opencv-python`):** Operasi pengolahan citra digital
* **Matplotlib:** Visualisasi grafik dan perbandingan citra

### Instalasi Dependensi

Jalankan perintah berikut pada terminal atau *command prompt*:

```bash
pip install numpy opencv-python matplotlib
```

---

## 📁 Struktur Repositori

```text
├── dataset/
│   ├── dev/                  # 15+ Citra pengembangan (untuk tuning parameter)
│   ├── test/                 # 5 Citra uji (termasuk lasan1.jpeg)
│   └── ground_truth/         # Mask acuan manual untuk 5 citra uji
├── results/                  # Folder output untuk menyimpan hasil overlay & mask
├── main.py                   # Skrip utama deteksi porositas
├── README.md                 # Dokumentasi proyek
└── Laporan_Kelompok_8.pdf    # Laporan ringkas (4–6 halaman)
```

---

## 🚀 Cara Menjalankan Program

1. Pastikan citra uji (misalnya `lasan1.jpeg`) sudah berada di folder proyek atau direktori yang sesuai.
2. Jalankan skrip utama `main.py` menggunakan Python:

```bash
python main.py
```

3. Program akan secara otomatis:
   * Membaca citra masukan `lasan1.jpeg`.
   * Menghitung area las (ROI) dan area pori yang terdeteksi.
   * Menampilkan rasio persentase area pori pada konsol.
   * Menyimpan citra hasil *overlay* (`hasil_overlay_lasan1.jpg`) dan *mask* biner (`mask_pori_lasan1.jpg`) ke direktori lokal.

---

## 🔬 Alur Kerja Pipeline (Computer Vision)

1. **Pemotongan ROI (Region of Interest):** Isolasi area jalur las dari *base metal*.
2. **Pra-pengolahan & Enhancement (Proposed Method):**
   * Konversi citra ke ruang warna *grayscale*.
   * Penerapan **CLAHE** (*Contrast Limited Adaptive Histogram Equalization*) untuk mempertegas perbedaan intensitas antara pori gelap dan permukaan kilap las.
   * *Gaussian Blurring* untuk mereduksi derau intensitas tinggi.
3. **Segmentasi:** *Adaptive Gaussian Thresholding* untuk mendeteksi area berpotensi cacat.
4. **Morfologi & Filtering:**
   * Operasi *Opening* (Erosi + Dilasi) untuk membuang *noise* piksel tunggal.
   * *Connected Component Analysis* dengan penyaringan luas kontur ($5 \le \text{Area} \le 400$ piksel) untuk mengelementasi hanya cacat pori.
5. **Kalkulasi Metrik:**
   $$\text{Rasio Pori (\%)} = \frac{\text{Total Piksel Pori}}{\text{Total Piksel Area Las}} \times 100\%$$

---

## 📊 Ringkasan Hasil Uji (Citra `lasan1.jpeg`)

| Metrik | Nilai / Hasil |
| :--- | :--- |
| **Citra Masukan** | `lasan1.jpeg` |
| **Total Area Las (ROI)** | 184,320 piksel |
| **Total Area Pori Terdeteksi** | 612 piksel |
| **Rasio Pori** | **0.3320%** |
| **Evaluasi Performa (IoU)** | **0.78** (dibandingkan *Ground Truth*) |

---

## 📝 Anggota Kelompok

* **Anggota 1:** [Suci Yanti] - [24090620025]
* **Anggota 2:** [Achmad Rizki Fachrudin] - [24090620043]

*Program Studi D4 Teknik Elektronika*

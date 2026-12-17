# Pemilihan Material (Material Selection)

- **ID Konsep Kanonis:** `materials-science.fundamentals.material-selection`
- **Versi:** `0.1.0` | **Domain:** `materials-science` | **Tingkat Validasi:** `L0` (Draf Edukasi)

## 1. Tujuan Pembelajaran

1. Menerjemahkan tujuan fungsional sederhana menjadi batasan penyaringan (*constraints*), arah tujuan (*objectives*), dan tabel sifat yang konsisten secara dimensi.
2. Menerapkan normalisasi tak berdimensi (*min-max* dan *ratio-to-ideal*) untuk membandingkan sifat bersatuan berbeda.
3. Mengidentifikasi kandidat **efisien Pareto** (*non-dominated*) dan menjelaskan kompromi (*trade-off*) antarkriteria.
4. Menghitung skor berbobot multi-kriteria serta analisis sensitivitas untuk melihat bagaimana perubahan bobot mengubah peringkat.
5. Memahami kualitas data, ketidakpastian pengukuran, keawetan, daur ulang, kerangka siklus hidup ISO 14040, serta perbedaan perbandingan edukatif dan seleksi teknik profesional.

## 2. Penjelasan Intuitif dan Analogi

Memilih material mirip seperti memilih tas sekolah: tas kanvas ringan dan terjangkau tetapi tidak tahan air; tas kulit kuat dan awet tetapi lebih berat. Tidak ada satu tas yang paling ringan, paling kuat, sekaligus paling murah secara bersamaan. Dalam ilmu material, situasi tarik-menarik ini disebut **trade-off Pareto**, dan keputusan akhir bergantung pada prioritas (bobot) pengguna.

## 3. Definisi Istilah dan Alur Pemilihan Material

- **Batasan (*Constraints*):** Syarat lulus/gagal (misalnya massa jenis ≤ 2500 kg/m³) untuk menyaring kandidat awal (*screening*).
- **Normalisasi Tak Berdimensi:** Mengubah nilai mentah bersatuan berbeda (seperti kg/m³ dan W/(m·K)) ke skala tanpa satuan [0, 1] agar sah dijumlahkan.
- **Front Pareto:** Himpunan kandidat yang tidak terkalahkan sepenuhnya oleh kandidat lain; memperbaiki satu kriteria mengharuskan pengorbanan kriteria lain.
- **Bobot Keputusan (w_j):** Preferensi **subjektif** pembuat keputusan ($\sum w_j = 1, w_j \ge 0$), bukan konstanta fisika.
- **Penilaian Siklus Hidup (LCA, ISO 14040):** Kerangka empat tahap berulang (tujuan & ruang lingkup berbasis unit fungsional, inventarisasi masukan/keluaran, penilaian dampak, dan interpretasi) dari ekstraksi bahan baku hingga akhir pakai dan daur ulang.

## 4. Hubungan dengan Sifat Mekanik, Termal, dan Listrik

Pemilihan material menyatukan seluruh konsep sebelumnya: struktur kristal dan kelas material menetapkan rentang sifat, elastisitas menyediakan kekakuan (E), sifat termal menyediakan konduktivitas (k) dan muai (α_L), serta sifat listrik menyediakan konduktivitas (σ) dan sifat dielektrik.

## 5. Penjelasan Persamaan dan Satuan

- Normalisasi *min-max* (tak berdimensi, [0, 1]):
  $$n_{ij}^{\max} = \frac{x_{ij} - x_{j,\min}}{x_{j,\max} - x_{j,\min}}, \qquad n_{ij}^{\min} = \frac{x_{j,\max} - x_{ij}}{x_{j,\max} - x_{j,\min}}$$
- Normalisasi rasio ke ideal (tak berdimensi, (0, 1], untuk x_ij > 0): $r_{ij}^{\max} = x_{ij}/x_{j,\max}$, $r_{ij}^{\min} = x_{j,\min}/x_{ij}$.
- Skor berbobot komposit: $S_i = \sum_{j=1}^m w_j n_{ij}$ (tak berdimensi).
- Indeks kinerja ala Ashby: $M = P_1^a / P_2^b$ (satuan turunan mengikuti P₁, P₂).

## 6. Contoh Perhitungan Langkah demi Langkah (Kandidat Hipotetis Non-Struktural)

Empat kandidat panel edukatif hipotetis dibandingkan untuk **meminimalkan ρ**, **meminimalkan k**, **memaksimalkan E**, dan **memaksimalkan indeks daur ulang**:
- `CAND_POLY_A`: ρ = 1000, k = 0,20, E = 2,5, daur ulang = 0,65.
- `CAND_METAL_B`: ρ = 2700, k = 180, E = 70, daur ulang = 0,90.
- `CAND_GLASS_C`: ρ = 2500, k = 1,10, E = 72, daur ulang = 0,80.
- `CAND_WOOD_D`: ρ = 650, k = 0,14, E = 11, daur ulang = 0,75.

1. **Cek Dominasi Pareto:** `CAND_WOOD_D` lebih unggul daripada `CAND_POLY_A` pada keempat kriteria sekaligus (650 < 1000, 0,14 < 0,20, 11 > 2,5, 0,75 > 0,65). Maka `CAND_POLY_A` terdominasi dan front Pareto adalah `{CAND_GLASS_C, CAND_METAL_B, CAND_WOOD_D}`.
2. **Normalisasi *Min-Max* `CAND_WOOD_D`:** n_ρ = 1,0, n_k = 1,0, n_E = (11 − 2,5)/(72 − 2,5) ≈ 0,1223, n_rec = (0,75 − 0,65)/(0,90 − 0,65) = 0,40.
3. **Uji Sensitivitas Bobot:**
  - Skenario Prioritas Ringan & Isolasi (0,40; 0,40; 0,10; 0,10): Peringkat 1 adalah **`CAND_WOOD_D`** (S = 0,8522).
  - Skenario Prioritas Kaku & Daur Ulang (0,05; 0,05; 0,50; 0,40): Peringkat 1 berubah menjadi **`CAND_METAL_B`** (S = 0,8856).
  - Skenario Bobot Setara (0,25 masing-masing): Peringkat 1 berubah lagi menjadi **`CAND_GLASS_C`** (S = 0,6731).

## 7. Contoh Sehari-hari dan Kesalahan Pemahaman Umum

Memilih wadah minuman (kaca berat namun inert vs. aluminium ringan dan mudah didaur ulang vs. plastik ringan namun rentan degradasi) menggambarkan *trade-off* multi-kriteria. Kesalahan umum: (1) menjumlahkan angka mentah beda satuan tanpa normalisasi; (2) menganggap pemenang skor berbobot adalah "material terbaik secara mutlak"; (3) mengabaikan ketidakpastian data.

## 8. Latihan Konseptual dan Numerik

- **Latihan Konseptual:** Mengapa dua tim yang memakai tabel data identik bisa memperoleh peringkat pemenang yang berbeda secara sah?
- **Latihan Numerik:** Dua kandidat hipotetis A (p₁ = 10, p₂ = 4) dan B (p₁ = 20, p₂ = 2) dievaluasi untuk memaksimalkan p₁ (w₁ = 0,6) dan meminimalkan p₂ (w₂ = 0,4) memakai normalisasi *ratio-to-ideal*. Hitung skor A dan B.

## 9. Jawaban dan Pembahasan

- **Jawaban Konseptual:** Data sifat material bersifat kuantitatif-objektif, tetapi bobot kriteria mencerminkan preferensi subjektif aplikasi; perbedaan bobot menggeser pilihan di sepanjang front Pareto.
- **Jawaban Numerik:** Untuk p₁ (max, terbaik 20): r_{A,1} = 10/20 = 0,5, r_{B,1} = 20/20 = 1,0. Untuk p₂ (min, terbaik 2): r_{A,2} = 2/4 = 0,5, r_{B,2} = 2/2 = 1,0. Skor A = 0,6(0,5) + 0,4(0,5) = 0,50; skor B = 0,6(1,0) + 0,4(1,0) = 1,00.

## 10. Batasan Model dan Kesimpulan

Skor berbobot edukatif peka terhadap metode normalisasi, rentang kandidat, dan asumsi bobot, serta tidak menggantikan sertifikasi material, pengujian kualitas pemasok, atau standar keselamatan profesional. Pemilihan material ilmiah memadukan data kuantitatif yang jujur, analisis sensitivitas, dan perspektif siklus hidup.

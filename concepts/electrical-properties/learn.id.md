# Sifat Listrik (Electrical Properties)

- **ID Konsep Kanonis:** `materials-science.fundamentals.electrical-properties`
- **Versi:** `0.1.0` | **Domain:** `materials-science` | **Tingkat Validasi:** `L0` (Draf Edukasi)

## 1. Tujuan Pembelajaran

1. Membedakan konduktivitas listrik (σ), resistivitas listrik (ρ = 1/σ), dan hambatan listrik (R = ρ L/A) yang bergantung geometri.
2. Menjelaskan pembawa muatan listrik (elektron, lubang/*hole*, ion) dan perilaku Ohmik ideal (J = σ E).
3. Menggunakan konsep dasar **teori pita elektronik** (pita valensi, pita konduksi, celah pita E_g) untuk membedakan konduktor, semikonduktor, dan isolator.
4. Membandingkan pengaruh suhu pada logam dan semikonduktor intrinsik, serta memahami anisotropi, polarisasi dielektrik, dan konsep dasar superkonduktivitas.

## 2. Penjelasan Intuitif dan Analogi

Bayangkan pita energi elektron seperti gedung parkir bertingkat: **pita valensi** adalah lantai dasar tempat elektron valensi biasa berada, **pita konduksi** adalah lantai atas yang kosong tempat elektron bebas melaju, dan **celah pita (E_g)** adalah tinggi tangga di antaranya. Pada **logam**, lantai dasar hanya terisi sebagian atau menyatu langsung dengan lantai atas (E_g = 0) sehingga elektron segera bergerak saat diberi medan listrik. Pada **semikonduktor**, tangganya sedang (E_g = 1,12 eV pada silikon murni), sehingga energi panas mengangkat sebagian elektron ke atas sambil meninggalkan kekosongan bermuatan positif (**lubang/*hole***). Pada **isolator**, tangganya sangat tinggi (E_g > 4 eV) sehingga hampir tidak ada elektron yang melompat pada suhu kamar.

## 3. Definisi Istilah Ilmu Material

- **Konduktivitas (σ, S/m) & Resistivitas (ρ, Ω·m):** Sifat intrinsik material yang saling berkebalikan (σ = 1/ρ). Standar tembaga internasional IEC 60028 menetapkan 100% IACS = 5,800 × 10⁷ S/m pada 20 °C.
- **Hambatan (R = ρ L/A, Ω):** Sifat benda yang bergantung pada panjang L dan luas penampang A.
- **Mobilitas (μ, m²/(V·s)):** Kemudahan pembawa muatan bergerak menembus kisi kristal di bawah medan listrik.
- **Polarisasi Dielektrik (P, C/m²):** Pergeseran muatan terikat pada isolator akibat medan listrik, menghasilkan dipol per satuan volume ($P = \varepsilon_0(\varepsilon_r - 1)E$).
- **Superkonduktivitas (Konseptual):** Keadaan kuantum di bawah suhu kritis T_c (misalnya aluminium T_c ≈ 1,14 K, timbal T_c ≈ 7,19 K) dengan hambatan DC tepat nol dan penolakan medan magnet (efek Meissner).

## 4. Struktur Atom, Suhu, dan Anisotropi

Pada **logam**, kenaikan suhu memperbesar getaran kisi (fonon) yang menghamburkan elektron sehingga resistivitas **meningkat** (tembaga murni: 1,678 × 10⁻⁸ Ω·m pada 293 K naik menjadi 1,725 × 10⁻⁸ Ω·m pada 300 K). Pengotor dan cacat kisi menambah suku sisa tetap ρ₀ (kaidah Matthiessen). Sebaliknya, pada **semikonduktor intrinsik**, kenaikan suhu memperbesar faktor eksitasi Boltzmann $\exp(-E_g/(2k_B T))$ secara eksponensial sehingga jumlah elektron-lubang melonjak dan resistivitas **menurun** tajam. Material berlapis seperti grafit juga menunjukkan **konduktivitas anisotropik** yang jauh lebih besar sejajar lapisan karbon dibanding tegak lurus lapisan.

## 5. Penjelasan Persamaan dan Satuan SI

- Hubungan kebalikan & geometri: $\sigma = 1/\rho$, $R = \rho L/A$, $J = \sigma E$ (J dalam A/m², E dalam V/m).
- Model pembawa muatan: $\sigma = n|q|\mu$; semikonduktor ambipolar $\sigma_{\mathrm{semi}} = e(n\mu_e + p\mu_h)$ dengan e = 1,602176634 × 10⁻¹⁹ C.
- Linearisasi suhu logam: $\rho(T) = \rho_{\mathrm{ref}}[1 + \alpha_T(T - T_{\mathrm{ref}})]$.
- Faktor Boltzmann intrinsik: $f_B = \exp(-E_g/(2k_B T))$ dengan k_B = 1,380649 × 10⁻²³ J/K.
- Polarisasi dielektrik linear: $P = \varepsilon_0(\varepsilon_r - 1)E$ dengan ε₀ = 8,8541878188 × 10⁻¹² F/m.

## 6. Contoh Perhitungan Langkah demi Langkah

**Contoh 1 — Hambatan Batang Homogen Abstrak:**
Batang hipotetis dengan ρ = 2,0 × 10⁻⁸ Ω·m, panjang L = 5,0 m, dan luas A = 1,0 × 10⁻⁶ m²:
1. R = (2,0 × 10⁻⁸)(5,0) / (1,0 × 10⁻⁶) = 0,10 Ω.
2. Konduktivitas intrinsiknya σ = 1 / (2,0 × 10⁻⁸) = 5,0 × 10⁷ S/m (tidak berubah walau panjang batang diubah).

**Contoh 2 — Konversi Celah Pita Silikon & Faktor Boltzmann pada 300 K:**
1. E_g = 1,12 eV × 1,602176634 × 10⁻¹⁹ J/eV ≈ 1,7944 × 10⁻¹⁹ J.
2. 2 k_B T = 2(1,380649 × 10⁻²³)(300) = 8,283894 × 10⁻²¹ J.
3. f_B = exp(−1,794438 × 10⁻¹⁹ / 8,283894 × 10⁻²¹) = exp(−21,6618) ≈ 3,912 × 10⁻¹⁰.

## 7. Contoh Material Sehari-hari dan Kesalahan Pemahaman Umum

Kawat tembaga dan aluminium (konduktor), keramik porselen, kaca, dan selubung plastik (isolator/dielektrik), serta silikon murni (semikonduktor konseptual). Kesalahan umum: (1) menyamakan hambatan R dengan resistivitas ρ; (2) mengira isolator tidak memiliki muatan listrik (isolator punya muatan terikat yang dapat terpolarisasi); (3) mengira semua material mematuhi hukum Ohm linear pada segala medan listrik.

## 8. Latihan Konseptual dan Numerik

- **Latihan Konseptual:** Mengapa resistivitas logam naik ketika dipanaskan, sedangkan resistivitas semikonduktor intrinsik turun tajam?
- **Latihan Numerik 1:** Hitung konduktivitas tembaga murni pada 293 K jika ρ = 1,678 × 10⁻⁸ Ω·m.
- **Latihan Numerik 2:** Hitung polarisasi dielektrik P untuk isolator linear sintetis (ε_r = 4,0) dalam medan abstrak E = 1000 V/m.

## 9. Jawaban dan Pembahasan

- **Jawaban Konseptual:** Pada logam, jumlah elektron bebas hampir tetap sehingga hamburan fonon menurunkan mobilitas dan menaikkan ρ; pada semikonduktor intrinsik, pertambahan eksponensial jumlah elektron-lubang melampaui penurunan mobilitas sehingga ρ turun.
- **Jawaban Numerik 1:** σ = 1 / (1,678 × 10⁻⁸) ≈ 5,959 × 10⁷ S/m (≈ 102,75% IACS).
- **Jawaban Numerik 2:** P = (8,8541878188 × 10⁻¹²)(4,0 − 1,0)(1000) ≈ 2,656 × 10⁻⁸ C/m².

## 10. Batasan Model dan Kesimpulan

Model Ohmik linear dan pita sederhana mengabaikan perilaku non-Ohmik, tembus dielektrik (*breakdown*), efek antarmuka kontak, dan fabrikasi piranti. Modul ini murni edukatif dan tidak mencakup prosedur kelistrikan aktif, pengkabelan, ukuran komponen rangkaian, atau proses doping semikonduktor. Memahami pita energi, mobilitas, dan polarisasi menjelaskan perilaku listrik material secara ilmiah dan terpadu.

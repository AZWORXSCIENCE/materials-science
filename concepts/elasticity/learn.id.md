# Elastisitas (Elasticity)

- **ID Konsep Kanonis:** `materials-science.fundamentals.elasticity`
- **Versi:** `0.1.0` | **Domain:** `materials-science` | **Tingkat Validasi:** `L0` (Draf Edukasi)

## 1. Tujuan Pembelajaran

1. Mendefinisikan deformasi elastis reversibel, tegangan normal/geser, dan regangan normal/geser beserta konvensi tanda.
2. Menerapkan hukum Hooke uniasial, rasio Poisson, hubungan modulus isotropik (E, G, K, ν), serta rapat energi regangan elastis.
3. Membedakan secara tegas **kekakuan material** (E) dari **kekakuan struktur** ($k_{\mathrm{struct}} = E A_0 / L_0$).
4. Membedakan elastisitas, kekakuan, kekuatan, kekerasan, ketangguhan, serta deformasi elastis vs. plastis.
5. Memahami perilaku nonlinear, anisotropi kristal dan kayu, pengaruh suhu, serta relaksasi viskoelastis Maxwell tingkat pengantar.

## 2. Penjelasan Intuitif dan Analogi

Bayangkan dua atom yang dihubungkan oleh sebuah pegas mikroskopis. Ketika batang logam ditarik sedikit, jutaan "pegas ikatan atom" memanjang sedikit; begitu tarikan dilepas, pegas menarik atom kembali persis ke posisi semula. Itulah **deformasi elastis**. Semakin kaku pegas ikatan antaratomnya, semakin besar **modulus Young (E)** material tersebut. Jika gaya terlalu besar sehingga atom-atom bergeser pindah tetangga (melalui gerak dislokasi), benda tidak kembali ke bentuk awal—itulah **deformasi plastis** (permanen).

## 3. Definisi Istilah Ilmu Material

- **Tegangan Normal Teknik ($\sigma = F/A_0$):** Gaya per luas penampang awal (satuan Pa = N/m²); positif untuk tarik, negatif untuk tekan.
- **Regangan Normal Teknik ($\varepsilon = \Delta L / L_0$):** Perubahan panjang relatif (tak berdimensi, satuan 1).
- **Tegangan & Regangan Geser ($\tau = F_s/A$, $\gamma = \Delta x / h$):** Respons terhadap gaya sejajar permukaan.
- **Modulus Young (E), Modulus Geser (G), dan Modulus Ruah/Bulk (K):** Ukuran ketahanan elastis terhadap tarik/tekan, geser, dan kompresi hidrostatik (semua dalam Pa atau GPa).
- **Rasio Poisson (ν):** Perbandingan negatif regangan melintang terhadap regangan aksial ($\nu = -\varepsilon_{\mathrm{trans}}/\varepsilon_{\mathrm{axial}}$, tak berdimensi). Saat batang ditarik memanjang, penampangnya umumnya menyusut.
- **Lima Istilah yang Sering Tertukar:** **Elastisitas** (kemampuan kembali ke bentuk awal), **Kekakuan** (besarnya modulus E), **Kekuatan** (tegangan batas sebelum luluh atau patah), **Kekerasan** (tahanan terhadap goresan/indentasi lokal), dan **Ketangguhan** (energi total yang diserap sebelum patah).

## 4. Struktur Atom, Ikatan Kimia, dan Hubungannya dengan Sifat Material

Ikatan ionik-kovalen kuat (seperti alumina sinter, E ≈ 416 GPa) memiliki sumur energi potensial sangat curam sehingga sangat kaku. Polimer sehari-hari terikat gaya van der Waals lemah antarrantai sehingga E jauh lebih kecil dan sering bersifat **viskoelastis** (bergantung waktu). Pada material **anisotropik** seperti kayu Douglas-fir, kekakuan sejajar serat (E_L) mencapai sekitar 20 kali lipat kekakuan melintang tangensial serat (E_T).

## 5. Penjelasan Persamaan dan Satuan SI

Untuk padatan linear elastis isotropik pada regangan kecil ($|\varepsilon| \ll 1$, batas stabilitas −1 < ν < 0,5):
$$\sigma = E\varepsilon, \quad \tau = G\gamma, \quad G = \frac{E}{2(1+\nu)}, \quad K = \frac{E}{3(1-2\nu)}$$
Kekakuan struktur batang seragam adalah $k_{\mathrm{struct}} = EA_0/L_0$ (satuan N/m), sedangkan rapat energi regangan elastis adalah $u_e = \frac{1}{2}E\varepsilon^2$ (satuan J/m³ = Pa). Untuk kristal kubus anisotropik, rasio Zener adalah $A_Z = 2C_{44}/(C_{11}-C_{12})$. Untuk model relaksasi viskoelastis Maxwell pada regangan tetap: $\sigma(t) = \sigma_0 \exp(-t/\tau_{\mathrm{rel}})$.

## 6. Contoh Perhitungan Langkah demi Langkah (Nilai Hipotetis)

Suatu batang abstrak hipotetis memiliki E = 100 GPa = 1,0 × 10¹¹ Pa, ν = 0,25, luas A₀ = 1,0 × 10⁻⁴ m², panjang L₀ = 0,50 m, dan ditarik gaya F = 10.000 N.
1. Tegangan: σ = 10.000 / 1,0 × 10⁻⁴ = 1,0 × 10⁸ Pa (100 MPa).
2. Regangan: ε = σ / E = 1,0 × 10⁸ / 1,0 × 10¹¹ = 0,0010 (kecil, dalam batas linear).
3. Pertambahan panjang: ΔL = ε L₀ = 0,0010 × 0,50 = 5,0 × 10⁻⁴ m (0,50 mm).
4. Regangan melintang: ε_trans = −ν ε = −0,25 × 0,0010 = −0,00025.
5. Kekakuan struktur: k_struct = (1,0 × 10¹¹)(1,0 × 10⁻⁴) / 0,50 = 2,0 × 10⁷ N/m.
6. Rapat energi elastis: u_e = 0,5 × 1,0 × 10¹¹ × (0,0010)² = 50.000 J/m³.

## 7. Contoh Material Sehari-hari

Penggaris plastik (modulus rendah, mudah melengkung), kaca jendela (modulus cukup tinggi namun getas), karet gelang (elastis nonlinear hingga regangan sangat besar), dan papan kayu (anisotropik: jauh lebih kaku mengikuti arah serat).

## 8. Kesalahan Pemahaman Umum

1. **Mengira E tinggi berarti material tidak mudah pecah:** Kaca lebih kaku dari banyak plastik, tetapi mudah pecah saat terkena benturan karena ketangguhannya rendah.
2. **Menyamakan kekakuan material (E) dengan kekakuan benda (k_struct):** Dua batang dari bahan yang sama tetapi panjangnya berbeda memiliki E sama namun k_struct berbeda.

## 9. Latihan Konseptual dan Numerik

- **Latihan Konseptual:** Mengapa seutas kawat logam tipis dapat lebih mudah melentur dibandingkan balok plastik tebal meskipun E_logam ≫ E_plastik?
- **Latihan Numerik 1:** Hitung G dan K untuk material isotropik hipotetis dengan E = 120 GPa dan ν = 0,25.
- **Latihan Numerik 2:** Batang hipotetis sepanjang 0,20 m memendek sebesar 2,0 × 10⁻⁴ m akibat tekanan. Tentukan regangan normal teknik beserta tandanya.

## 10. Jawaban dan Pembahasan

- **Jawaban Konseptual:** Kekakuan struktur bergantung pada kombinasi modulus material dan geometri penampang/panjang; penampang tebal meningkatkan kekakuan geometris secara signifikan.
- **Jawaban Numerik 1:** G = 120 / (2 × 1,25) = 48 GPa; K = 120 / (3 × (1 − 0,50)) = 80 GPa.
- **Jawaban Numerik 2:** Karena memendek, ΔL = −2,0 × 10⁻⁴ m, sehingga ε = −2,0 × 10⁻⁴ / 0,20 = −0,0010.

## 11. Batasan Model dan Kesimpulan

Hukum Hooke linear tidak berlaku melampaui batas luluh, pada regangan besar, atau pada kondisi rangkak suhu tinggi, dan modul ini tidak boleh dipakai untuk perhitungan dimensi atau beban konstruksi nyata. Memisahkan tegangan, regangan, modulus intrinsik, dan geometri struktur merupakan dasar analisis mekanik yang benar.

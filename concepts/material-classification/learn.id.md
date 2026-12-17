# Klasifikasi Material (Material Classification)

- **ID Konsep Kanonis:** `materials-science.fundamentals.material-classification`
- **Versi:** `0.1.0` | **Domain:** `materials-science` | **Tingkat Validasi:** `L0` (Draf Edukasi)

## 1. Tujuan Pembelajaran

1. Mengelompokkan material sehari-hari ke dalam logam dan paduan, keramik, kaca, polimer, komposit, semikonduktor, dan material alami.
2. Menghubungkan ikatan logam, ionik, kovalen, dan gaya antarmolekul sekunder dengan kecenderungan sifat mekanik, termal, dan listrik.
3. Membedakan komposisi kimia, ikatan atom, struktur mikro (*microstructure*), dan perilaku makroskopis material.
4. Menjelaskan mengapa kelas material saling tumpang tindih dan bukan penentu mutlak kinerja.
5. Menggunakan persamaan massa jenis ruah, porositas, kaidah campuran (*rule of mixtures*), dan kekakuan spesifik pada data sintetis edukatif.

## 2. Penjelasan Intuitif dan Analogi

Mengelompokkan material mirip seperti mengelompokkan alat transportasi menjadi sepeda, mobil, dan perahu: kategori memberi gambaran awal tentang karakteristik umumnya, tetapi tidak menjamin setiap mobil lebih gesit daripada sepeda balap di jalan sempit. Dalam ilmu material, label "keramik" atau "polimer" memberi petunjuk awal tentang ikatan atom, namun struktur mikro (seperti pori-pori atau arah serat) dapat mengubah sifat makroskopis secara drastis.

## 3. Definisi Istilah dan Kelas Material

- **Logam dan Paduan:** Didominasi ikatan logam (elektron valensi terdelokalisasi), umumnya polikristalin, konduktor listrik dan panas yang baik. Contoh: tembaga, aluminium, baja lunak.
- **Keramik:** Senyawa anorganik berikatan campuran ionik–kovalen dan umumnya kristalin; kaku, isolator listrik, tahan suhu tinggi, namun getas terhadap tarikan. Contoh: porselen, alumina (Al₂O₃).
- **Kaca (*Glass*):** Padatan anorganik amorf (tanpa keteraturan jarak jauh), transparan, isotropik, dan melunak bertahap saat dipanaskan. Contoh: kaca jendela silikat.
- **Polimer:** Rantai makromolekul berikatan kovalen kuat di dalam rantai, tetapi terikat gaya sekunder lemah (van der Waals/ikatan hidrogen) antarrantai; ringan, fleksibel, isolator. Contoh: botol HDPE, kantong LDPE.
- **Semikonduktor:** Umumnya kristal kovalen dengan konduktivitas listrik menengah yang sangat peka terhadap suhu dan pengotor. Contoh: silikon murni (konseptual).
- **Komposit:** Gabungan dua atau lebih fase berbeda dengan antarmuka jelas untuk memadukan keunggulan sifatnya. Contoh: panel serat kaca-polimer, kertas/karton.
- **Material Alami:** Berasal dari sistem biologis dengan struktur seluler hierarkis. Contoh: kayu (komposit alami serat selulosa dalam matriks lignin) dan kertas.

## 4. Struktur Atom, Ikatan Kimia, dan Hubungannya dengan Sifat Material

Ikatan kimia **tidak sendirian** menentukan semua sifat material. Pada **komposisi sama dengan struktur berbeda**, grafit (lunak, hitam, konduktor) dan intan (sangat keras, bening, isolator) keduanya 100% karbon, tetapi berbeda hibridisasi ikatan (sp² vs. sp³). Pada **komposisi dan ikatan lokal sama dengan struktur mikro berbeda**, alumina padat hampir tanpa pori bermassa jenis ≈ 3984 kg/m³, sedangkan alumina berpori tinggi terasa jauh lebih ringan dan menjadi isolator termal. Polietilena HDPE (rantai lurus, kristalinitas tinggi) lebih kaku dan rapat dibanding LDPE (rantai bercabang) walau rumus monomernya sama.

## 5. Penjelasan Persamaan dan Satuan SI

- Massa jenis ruah: $\rho = m / V$ (kg/m³).
- Kaidah campuran komposit tanpa rongga: $\rho_c = \sum_{i=1}^N f_i \rho_i$ dengan $\sum f_i = 1$ (fraksi volume f_i tak berdimensi).
- Massa jenis material berpori: $\rho_{\mathrm{bulk}} = \rho_{\mathrm{th}}(1 - \phi)$ dengan porositas φ ∈ [0, 1) tak berdimensi.
- Kekakuan spesifik: $E_{\mathrm{spec}} = E / \rho$ dalam satuan Pa·m³/kg = m²/s².

## 6. Contoh Perhitungan Langkah demi Langkah

**Contoh 1 — Komposit Sintetis Dua Fase:**
Suatu komposit edukatif tanpa rongga terdiri atas 60% volume matriks polimer (ρ₁ = 1200 kg/m³) dan 40% volume serat kaca (ρ₂ = 2500 kg/m³).
1. Verifikasi jumlah fraksi volume: f₁ + f₂ = 0,6 + 0,4 = 1,0.
2. Hitung ρ_c = (0,6)(1200) + (0,4)(2500) = 720 + 1000 = 1720 kg/m³.

**Contoh 2 — Kekakuan Spesifik:**
Suatu logam ringan sintetis memiliki E = 70 GPa = 7,0 × 10¹⁰ Pa dan ρ = 2700 kg/m³.
$$E_{\mathrm{spec}} = \frac{7{,}0 \times 10^{10}\text{ Pa}}{2700\text{ kg/m}^3} \approx 2{,}593 \times 10^{7}\text{ m}^2/\text{s}^2.$$

## 7. Contoh Material Sehari-hari

Kayu sekaligus merupakan **material alami**, **polimer biologis**, dan **komposit berserat** yang sifatnya bergantung pada arah serat dan kadar air. Kaca jendela sekaligus **amorf** dan termasuk keluarga **keramik anorganik**. Kertas adalah jaringan serat selulosa alami yang berpori tinggi.

## 8. Kesalahan Pemahaman Umum

1. **Menganggap semua logam pasti berat dan keras:** Aluminium dan magnesium berdensitas rendah, sedangkan timbal murni sangat lunak.
2. **Menganggap kelas material saling terpisah kaku:** Rentang massa jenis logam (1700–19.300 kg/m³) dan keramik (2200–6000 kg/m³) saling bertumpang tindih.

## 9. Latihan Konseptual dan Numerik

- **Latihan Konseptual:** Jelaskan perbedaan antara komposisi kimia, ikatan atom, dan struktur mikro menggunakan contoh nyata sederhana.
- **Latihan Numerik 1:** Jika keramik sintetis bermassa jenis teoretis 3984 kg/m³ memiliki porositas φ = 0,05, hitung massa jenis ruahnya.
- **Latihan Numerik 2:** Bandingkan kekakuan spesifik kayu sintetis sejajar serat (E = 12 GPa, ρ = 550 kg/m³) dengan logam sintetis (E = 70 GPa, ρ = 2700 kg/m³).

## 10. Jawaban dan Pembahasan

- **Jawaban Konseptual:** Komposisi menyatakan unsur penyusun (misalnya SiO₂); ikatan menyatakan cara elektron mengikat atom (kovalen-ionik polar); struktur mikro mencakup ukuran butir, fase, dan pori (misalnya kuarsa kristalin padat vs. kaca silika amorf vs. bata silika berpori).
- **Jawaban Numerik 1:** ρ_bulk = 3984 × (1 − 0,05) = 3784,8 kg/m³.
- **Jawaban Numerik 2:** Kayu: 1,2 × 10¹⁰ / 550 ≈ 2,182 × 10⁷ m²/s²; logam: 7,0 × 10¹⁰ / 2700 ≈ 2,593 × 10⁷ m²/s². Meski modulus absolut kayu jauh lebih kecil, rasio kekakuan per massa keduanya cukup dekat.

## 11. Batasan Model dan Kesimpulan

Aturan klasifikasi komputasional dalam modul ini bersifat heuristik untuk data sintetis edukatif dan tidak menyediakan resep paduan atau formulasi kimia industri. Klasifikasi material adalah kerangka ilmiah yang membantu memetakan kecenderungan sifat, namun evaluasi nyata selalu memerlukan data kondisi dan struktur mikro spesifik.

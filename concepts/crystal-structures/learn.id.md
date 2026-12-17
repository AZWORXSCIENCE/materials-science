# Struktur Kristal (Crystal Structures)

- **ID Konsep Kanonis:** `materials-science.fundamentals.crystal-structures`
- **Versi:** `0.1.0` | **Domain:** `materials-science` | **Tingkat Validasi:** `L0` (Draf Edukasi)

## 1. Tujuan Pembelajaran

1. Membedakan zat padat **kristalin** (keteraturan jarak jauh) dan **amorf** (hanya keteraturan jarak pendek).
2. Menjelaskan definisi **kisi kristal** (*lattice*), **titik kisi**, **basis/motif**, **sel satuan primitif**, dan **sel satuan konvensional**.
3. Menghitung jumlah atom per sel satuan, **bilangan koordinasi**, dan **faktor tumpukan atom** (*atomic packing factor*, APF) untuk struktur kubus sederhana (SC), kubus berpusat badan (BCC), kubus berpusat muka (FCC), dan heksagonal tumpukan rapat (HCP) ideal.
4. Membaca koordinat fraksional, arah kristalografi [uvw], **indeks Miller** (hkl), serta jarak antarbidang kubus d_hkl.
5. Menjelaskan kristal tunggal, polikristal, batas butir, cacat titik, konsep dasar dislokasi, dan prinsip konseptual difraksi Bragg.
6. Menjelaskan asumsi dan batasan model bola keras (*hard-sphere model*).

## 2. Penjelasan Intuitif dan Analogi

Bayangkan menumpuk jeruk di pasar secara rapi hingga membentuk pola berulang yang simetris ke segala arah—itulah analogi sederhana **zat padat kristalin**. Sebaliknya, jika kelereng dituangkan acak ke dalam wadah dan langsung membeku di tempatnya, setiap kelereng tetap bersentuhan dengan tetangga dekatnya (keteraturan jarak pendek), tetapi tidak ada pola berulang dari ujung ke ujung—itulah **zat padat amorf**, seperti kaca jendela.

Analogi untuk membedakan **kisi** (*lattice*) dan **basis** (*motif*) adalah kertas dinding (*wallpaper*): kisi adalah jejaring titik referensi berjarak teratur, sedangkan basis adalah pola bunga yang ditempelkan persis sama pada setiap titik jejaring tersebut. Dengan demikian berlaku hubungan fundamental: **Struktur Kristal = Kisi Bravais + Basis**.

## 3. Definisi Istilah Ilmu Material

- **Kisi Bravais:** Susunan titik geometris periodik tak terhingga di ruang 3D di mana lingkungan sekitar setiap titik identik. Ada **7 sistem kristal** dan **14 kisi Bravais**.
- **Sel Satuan (*Unit Cell*):** Balok jajar genjang berulang pembangun kristal melalui translasi, dicirikan oleh **parameter kisi** (panjang sisi a, b, c dan sudut antarsumbu α, β, γ).
- **Sel Primitif vs. Sel Konvensional:** Sel primitif memuat tepat **1 titik kisi** (volume minimum). Sel konvensional dapat memuat lebih dari 1 titik kisi (misalnya BCC memuat 2 titik kisi dan FCC memuat 4 titik kisi) agar simetri kubusnya tampak jelas. Struktur HCP bukan kisi Bravais tersendiri, melainkan kisi heksagonal primitif dengan **basis 2 atom** (sehingga prisma heksagonal konvensional yang setara 3 sel primitif memuat 6 atom).
- **Bilangan Koordinasi (CN):** Jumlah atom tetangga terdekat yang bersentuhan langsung dengan satu atom acuan.
- **Faktor Tumpukan Atom (APF):** Fraksi tak berdimensi dari volume sel satuan yang ditempati oleh bola-bola atom keras.
- **Indeks Miller (hkl):** Tiga bilangan bulat penanda keluarga bidang sejajar berdasarkan kebalikan perpotongan bidang pada sumbu x, y, z. Bidang yang sejajar suatu sumbu (perpotongan di ∞) memiliki indeks 0.
- **Polikristal, Batas Butir, Cacat Titik, dan Dislokasi:** Logam sehari-hari umumnya bersifat **polikristalin** (tersusun dari banyak butir kristal yang dipisahkan **batas butir**). Di dalam kisi nyata selalu terdapat **cacat titik** (vakansi, atom interstisi, pengotor substitusi) serta **dislokasi** (cacat garis berupa ujung setengah-bidang atom tambahan pada dislokasi tepi atau pergeseran heliks pada dislokasi ulir).

## 4. Struktur Atom, Ikatan Kimia, dan Hubungannya dengan Sifat Material

Ikatan logam yang tidak terarah memungkinkan atom-atom logam berkemas sangat rapat (FCC atau HCP ideal dengan CN = 12 dan APF ≈ 0,7405, atau BCC dengan CN = 8 dan APF ≈ 0,6802). Sebaliknya, ikatan kovalen terarah pada silikon membentuk struktur kubus intan berkoordinasi 4 yang jauh lebih longgar (APF ≈ 0,34). Susunan bidang padat pada logam FCC seperti tembaga dan aluminium menyediakan banyak sistem gelincir dislokasi sehingga umumnya lebih ulet (*ductile*) dibanding banyak keramik ionik-kovalen yang getas.

## 5. Penjelasan Persamaan dan Satuan SI

Semua persamaan memakai satuan SI konsisten: panjang dalam meter (m, dengan konversi 1 nm = 10⁻⁹ m), volume dalam m³, massa molar M dalam kg/mol, massa jenis ρ dalam kg/m³, dan tetapan Avogadro eksak N_A = 6,02214076 × 10²³ mol⁻¹. Adapun APF, bilangan koordinasi, koordinat fraksional, dan indeks Miller bersifat **tak berdimensi** (satuan 1).

- Volume sel umum: $V_c = abc\sqrt{1 - \cos^2\alpha - \cos^2\beta - \cos^2\gamma + 2\cos\alpha\cos\beta\cos\gamma}$ (untuk kubus: $V_c = a^3$).
- Faktor tumpukan atom: $\mathrm{APF} = \dfrac{n \cdot \frac{4}{3}\pi R^3}{V_c}$, dengan hasil eksak SC $= \pi/6 \approx 0{,}5236$, BCC $= \pi\sqrt{3}/8 \approx 0{,}6802$, serta FCC dan HCP ideal $= \pi/(3\sqrt{2}) \approx 0{,}7405$.
- Massa jenis teoretis bebas cacat: $\rho = \dfrac{nM}{V_c N_A}$.
- Jarak antarbidang kubus: $d_{hkl} = \dfrac{a}{\sqrt{h^2 + k^2 + l^2}}$.
- Hukum Bragg konseptual (difraksi): $n_{\mathrm{ord}}\lambda = 2 d_{hkl} \sin\theta$.

## 6. Contoh Perhitungan Langkah demi Langkah

**Contoh 1 — Silikon Standar NIST SRM 640f (Massa Jenis Teoretis & Difraksi (111)):**
Diketahui serbuk silikon bersertifikat (kubus intan, n = 8) memiliki a = 0,5431144 nm = 5,431144 × 10⁻¹⁰ m pada 22,5 °C dan massa molar IUPAC M = 28,085 g/mol = 0,028085 kg/mol.
1. Volume sel kubus: V_c = (5,431144 × 10⁻¹⁰ m)³ ≈ 1,60204 × 10⁻²⁸ m³.
2. Massa jenis teoretis:
   $$\rho = \frac{8 \times 0{,}028085\text{ kg/mol}}{(1{,}60204 \times 10^{-28}\text{ m}^3)(6{,}02214076 \times 10^{23}\text{ mol}^{-1})} \approx 2328{,}8\text{ kg/m}^3\; (2{,}329\text{ g/cm}^3).$$
3. Jarak antarbidang (111): d₁₁₁ = 0,5431144 / √(1² + 1² + 1²) = 0,5431144 / √3 ≈ 0,313567 nm.
4. Sudut Bragg orde 1 untuk λ = 0,15405929 nm: sin θ = 0,15405929 / (2 × 0,313567) ≈ 0,245656 → θ ≈ 14,221° (2θ ≈ 28,441°).

**Contoh 2 — Jari-Jari Bola Keras Tembaga FCC (Data Referensi Kittel):**
Dengan a = 0,361 nm (suhu ruang), diagonal muka kubus memenuhi √2·a = 4R sehingga R = 0,361 × √2 / 4 ≈ 0,1276 nm dan massa jenis teoretisnya ≈ 8972 kg/m³ (peka terhadap pembulatan a karena berbanding terbalik dengan a³).

## 7. Contoh Material Sehari-hari

Garam dapur (NaCl, kristal ionik berbasis kisi FCC bermotif 2 ion), kawat tembaga dan foil aluminium (logam polikristalin FCC), paku besi lunak (α-Fe berstruktur BCC pada suhu ruang), silikon murni (kubus intan kovalen), serta kaca jendela (silikat amorf).

## 8. Kesalahan Pemahaman Umum

1. **Mengira titik kisi selalu berarti satu atom:** Pada kristal ionik atau silikon, setiap titik kisi membawa dua atau lebih atom (motif).
2. **Menganggap logam sehari-hari berupa kristal tunggal:** Sebagian besar logam komersial adalah polikristal dengan banyak butir berorientasi acak.
3. **Salah menafsirkan indeks Miller 0:** Indeks 0 berarti bidang **sejajar** sumbu tersebut (perpotongan di ∞), bukan memotong di titik asal.

## 9. Latihan Konseptual dan Numerik

- **Latihan Konseptual 1:** Mengapa sel konvensional FCC lebih sering digunakan dibanding sel primitif rombohedralnya meskipun volumenya 4 kali lebih besar?
- **Latihan Konseptual 2:** Mengapa model bola keras gagal menjelaskan rendahnya APF silikon dan intan (~0,34)?
- **Latihan Numerik 1:** Suatu kristal kubus hipotetis BCC tersusun dari bola keras berjari-jari R = 0,125 nm. Tentukan parameter kisi a (m) dan volume sel konvensional V_c (m³).
- **Latihan Numerik 2:** Hitung jarak antarbidang d₂₀₀ untuk kristal kubus dengan a = 0,400 nm.

## 10. Jawaban dan Pembahasan

- **Jawaban Konseptual 1:** Sel konvensional FCC berbentuk kubus tegak lurus (90°) sehingga langsung mencerminkan simetri kubus penuh dan menyederhanakan penulisan arah serta bidang kristalografi.
- **Jawaban Konseptual 2:** Ikatan kovalen sp³ bersifat terarah dengan sudut tetrahedral ~109,5° dan bilangan koordinasi 4; geometri ditentukan oleh arah orbital, bukan sekadar pemadatan bola keras.
- **Jawaban Numerik 1:** Pada BCC, √3·a = 4R → a = 4(1,25 × 10⁻¹⁰ m) / √3 ≈ 2,8868 × 10⁻¹⁰ m (0,2887 nm), dan V_c = a³ ≈ 2,4056 × 10⁻²⁹ m³.
- **Jawaban Numerik 2:** d₂₀₀ = 0,400 nm / √(2² + 0² + 0²) = 0,200 nm = 2,00 × 10⁻¹⁰ m.

## 11. Batasan Model dan Kesimpulan

Model kristal ideal dan bola keras mengabaikan getaran termal, cacat kisi nyata, deformasi awan elektron, dan penyimpangan rasio c/a aktual pada logam HCP. Modul ini murni untuk pembelajaran dasar dan tidak mencakup pengoperasian alat difraktometer laboratorium maupun prosedur sintesis bahan. Memahami kisi, basis, sel satuan, dan cacat kristal merupakan pondasi utama untuk menjelaskan keragaman sifat mekanik, termal, dan listrik padatan.

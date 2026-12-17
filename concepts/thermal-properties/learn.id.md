# Sifat Termal (Thermal Properties)

- **ID Konsep Kanonis:** `materials-science.fundamentals.thermal-properties`
- **Versi:** `0.1.0` | **Domain:** `materials-science` | **Tingkat Validasi:** `L0` (Draf Edukasi)

## 1. Tujuan Pembelajaran

1. Membedakan suhu, energi termal, kapasitas kalor (C), kapasitas kalor jenis (c_p), dan kapasitas kalor volumetrik (ρ c_p).
2. Membedakan secara tegas konduktivitas termal (k), kalor jenis (c_p), dan difusivitas termal (α = k / (ρ c_p)).
3. Menerapkan persamaan kalor sensibel, pemuaian termal linear dan volumetrik, konduksi tunak 1D Fourier, kesetimbangan termal, serta kalor laten.
4. Memahami perbedaan konduksi, konveksi, dan radiasi serta peran elektron, fonon, anharmonisitas ikatan, dan struktur mikro.

## 2. Penjelasan Intuitif dan Analogi

Bayangkan panas seperti air: **kapasitas kalor jenis (c_p)** adalah **ukuran tangki penyimpanan** (energi yang disimpan tiap kilogram bahan per kenaikan 1 K), **konduktivitas termal (k)** adalah **lebar pipa** (seberapa cepat panas mengalir tunak melintasi gradien suhu), sedangkan **difusivitas termal (α)** adalah **kecepatan perubahan ketinggian air** saat gelombang suhu merambat sementara (*transient*) melewati benda. Itulah sebabnya sendok logam dan sendok kayu di ruangan bersuhu sama terasa berbeda saat disentuh: keduanya bersuhu sama, tetapi logam menyerap panas kulit jauh lebih cepat karena nilai k jauh lebih tinggi.

## 3. Definisi Istilah Ilmu Material

- **Suhu (T, satuan K):** Ukuran intensif eksitasi termal (T/K = t/°C + 273,15).
- **Kapasitas Kalor (C = m c_p, J/K) & Kalor Jenis (c_p, J/(kg·K)):** Energi untuk menaikkan suhu seluruh benda (ekstensif) atau 1 kg zat (intensif) sebesar 1 K.
- **Konduktivitas Termal (k, W/(m·K)):** Kemampuan intrinsik bahan menghantarkan panas secara konduksi.
- **Difusivitas Termal (α = k / (ρ c_p), m²/s):** Nisbah kemampuan hantaran panas terhadap kapasitas simpan panas per volume.
- **Koefisien Muai Termal Linear (α_L, K⁻¹):** Pertambahan panjang fraksional per kenaikan suhu 1 K.
- **Konduksi, Konveksi, Radiasi:** Konduksi berlangsung melalui elektron/fonon dalam zat diam; konveksi disertai aliran fluida; radiasi merambat sebagai gelombang elektromagnetik bahkan di ruang hampa.
- **Kalor Laten (Q_L = m L_f):** Energi yang diserap atau dilepas saat perubahan fase (seperti meleleh) pada suhu tetap.

## 4. Struktur Atom, Ikatan Kimia, dan Struktur Mikro

Pada logam murni (seperti tembaga, k = 401 W/(m·K) pada 300 K), elektron bebas mendominasi hantaran panas. Pada isolator seperti keramik, kaca, polimer, dan kayu, panas merambat melalui gelombang getaran kisi (**fonon**). Struktur amorf dan pori-pori berisi udara (seperti pada kayu, busa polimer, dan keramik berpori) menghamburkan fonon secara kuat sehingga menghasilkan sifat **isolasi termal**. Sementara itu, **pemuaian termal** muncul karena kurva energi potensial antaratom tidak simetris (**anharmonisitas**): ikatan kuat (keramik alumina, α_L ≈ 4,6 × 10⁻⁶ K⁻¹) memuai sedikit, sedangkan polimer berikatan sekunder lemah memuai jauh lebih besar.

## 5. Penjelasan Persamaan dan Satuan SI

Dengan asumsi sifat konstan, suhu seragam, dan batas ideal:
- Kalor sensibel & kalor laten: $Q = m c_p \Delta T$ (J), $Q_L = m L_f$ (J).
- Konduksi tunak 1D & hambatan termal: $\dot{Q} = k A \Delta T / L$ (W), $R_{\mathrm{th}} = L / (kA)$ (K/W).
- Difusivitas termal: $\alpha = k / (\rho c_p)$ (m²/s).
- Pemuaian linear & volumetrik isotropik: $\Delta L = \alpha_L L_0 \Delta T$ (m), $\Delta V / V_0 = (1+\alpha_L \Delta T)^3 - 1 \approx 3\alpha_L \Delta T$.
- Kesetimbangan termal adiabatik dua benda: $T_{\mathrm{eq}} = (m_1 c_1 T_1 + m_2 c_2 T_2)/(m_1 c_1 + m_2 c_2)$ (K).

## 6. Contoh Perhitungan Langkah demi Langkah

**Contoh 1 — Difusivitas Termal Alumina Sinter (20 °C, Referensi NIST):**
Diketahui k = 33 W/(m·K), ρ = 3984 kg/m³, dan c_p = 755 J/(kg·K).
1. Kapasitas kalor volumetrik: ρ c_p = 3984 × 755 = 3.007.920 J/(m³·K).
2. Difusivitas termal: α = 33 / 3.007.920 ≈ 1,097 × 10⁻⁵ m²/s (0,1097 cm²/s), cocok dengan nilai terukur 0,111(20) cm²/s.

**Contoh 2 — Konduksi 1D Pelat Polimer Hipotetis:**
Pelat polimer sintetis (k = 0,25 W/(m·K)), luas A = 0,10 m², tebal L = 0,01 m, dan ΔT = 20 K:
$$\dot{Q} = \frac{0{,}25 \times 0{,}10 \times 20}{0{,}01} = 50\text{ W}, \qquad R_{\mathrm{th}} = \frac{0{,}01}{0{,}25 \times 0{,}10} = 0{,}40\text{ K/W}.$$

## 7. Contoh Material Sehari-hari

Panci aluminium atau tembaga (konduktivitas tinggi), gagang kayu atau plastik (isolator termal), cangkir keramik (isolator sedang), serta celah muai di jembatan atau trotoar yang menampung pemuaian linear.

## 8. Kesalahan Pemahaman Umum

1. **Mengira bahan ber-c_p tinggi selalu menghantarkan panas cepat:** Banyak polimer dan air memiliki c_p tinggi, namun k sangat rendah.
2. **Menganggap benda dingin saat disentuh bersuhu lebih rendah:** Pada kesetimbangan ruangan, logam dan kayu bersuhu sama; sensasi dingin muncul karena aliran panas dari kulit ke logam berlangsung jauh lebih cepat.

## 9. Latihan Konseptual dan Numerik

- **Latihan Konseptual:** Mengapa dua material dengan k identik dapat mengalami kenaikan suhu pada laju berbeda ketika salah satu sisinya dipanaskan?
- **Latihan Numerik 1:** Hitung kalor sensibel untuk menaikkan suhu 2,0 kg bahan hipotetis (c_p = 450 J/(kg·K)) sebesar 20 K.
- **Latihan Numerik 2:** Batang hipotetis sepanjang 1,0 m dengan α_L = 1,65 × 10⁻⁵ K⁻¹ dipanaskan sebesar ΔT = 100 K. Hitung ΔL.

## 10. Jawaban dan Pembahasan

- **Jawaban Konseptual:** Kecepatan perambatan suhu dikendalikan difusivitas termal α = k / (ρ c_p); bahan berkapasitas kalor volumetrik ρ c_p lebih kecil akan berubah suhu lebih cepat.
- **Jawaban Numerik 1:** Q = 2,0 × 450 × 20 = 18.000 J (18 kJ).
- **Jawaban Numerik 2:** ΔL = 1,0 × 1,65 × 10⁻⁵ × 100 = 1,65 × 10⁻³ m (1,65 mm).

## 11. Batasan Model dan Kesimpulan

Asumsi c_p, k, dan α_L konstan gagal pada rentang suhu lebar, suhu kriogenik, transisi fase, atau rugi radiasi. Modul ini murni edukatif dan tidak menyediakan eksperimen suhu tinggi atau spesifikasi isolasi bangunan/industri. Membedakan kapasitas simpan, konduktivitas, difusivitas, dan muai termal menjadi fondasi utama analisis termal material.

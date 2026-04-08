import os

# ==========================================
# 1. BASIS PENGETAHUAN (KNOWLEDGE BASE)
# ==========================================
GEJALAS = {
    "U01": "Pori-pori tersumbat oleh sebum",
    "U02": "Benjolan kecil berwarna putih (Komedo tertutup / Whitehead)",
    "U03": "Benjolan berwarna hitam/kecoklatan (Komedo terbuka / Blackhead)",
    "U04": "Komedo berjumlah sedikit (1-10 buah) di sekitar wajah",
    "U05": "Komedo berjumlah sedang hingga banyak (>10 buah) di sekitar wajah",
    "U06": "Benjolan kecil (<5 mm), menonjol di permukaan kulit",
    "U07": "Benjolan berwarna merah muda atau merah (Papula)",
    "U08": "Benjolan bernanah (Pustula)",
    "U09": "Benjolan berukuran sedang hingga besar (5-10 mm) di bawah kulit (Nodul)",
    "U10": "Benjolan bengkak, besar, keras, dan bernanah (Kista)",
    "U11": "Benjolan memiliki tekstur lunak",
    "U12": "Benjolan muncul berkelompok, menyambung, atau mengelilingi folikel rambut",
    "U13": "Terdapat peradangan pada area benjolan / wajah / leher",
    "U14": "Terdapat benjolan yang tidak meradang",
    "U15": "Terasa nyeri atau sakit, baik disentuh maupun tidak",
    "U16": "Terasa gatal, panas, perih, atau sensasi terbakar",
    "U17": "Muncul di area sentral wajah (dahi, hidung, pipi, dagu, alis)",
    "U18": "Muncul di area sekitar mulut, lipatan dagu, atau bibir atas",
    "U19": "Muncul menjalar ke dada, bahu, leher, atau punggung",
    "U20": "Muncul di area tubuh lain (lengan, paha, bokong, kulit kepala)",
    "U21": "Kulit berminyak",
    "U22": "Kulit kemerahan secara menyebar atau permanen",
    "U23": "Permukaan kulit menjadi kasar, tidak rata, membengkak, atau bersisik",
    "U24": "Muncul masalah pada mata (bengkak, kelopak mata memerah)",
    "U25": "Menimbulkan jaringan parut (bopeng / scar acne)",
    "U26": "Benjolan mudah kempes (penyembuhan cepat)",
    "U27": "Benjolan sulit dihilangkan (penyembuhan lama)",
    "U28": "Muncul di saat tertentu saja (misal: menstruasi / wajah kotor)",
    "U29": "Muncul terus-menerus (setiap saat)",
    "U30": "Umumnya dialami usia <30 tahun",
    "U31": "Umumnya dialami usia >=30-40 tahun",
    "U32": "Dapat dialami oleh segala usia (13-45 tahun)",
    "U33": "Terdapat penumpukan sel kulit mati pada wajah",
    "U34": "Fluktuatif demam",
    "U35": "Nyeri sendi dengan pembengkakan",
    "U36": "Penurunan berat badan dan kurang nafsu makan",
    "U37": "Jerawat ulserasi dan inflamasi berat pada punggung dan dada"
}

PENYAKIT = {
    "P01": "Blackhead (Komedo Hitam)",
    "P02": "Whitehead (Komedo Putih)",
    "P03": "Acne Papules",
    "P04": "Acne Pustules",
    "P05": "Acne Nodules",
    "P06": "Cystic Acne",
    "P07": "Acne Vulgaris",
    "P08": "Rosacea",
    "P09": "Perioral dermatitis",
    "P10": "Pityrosporum folliculitis",
    "P11": "Keratosis pilaris",
    "P12": "Gram-negative bacterical folliculitis",
    "P13": "Pseudofolliculitis"
}

SOLUSI = {
    "P01": "Perawatan yang dapat dilakukan di rumah yaitu menggunakan face wash, pore strips, exfoliator, dan masker wajah untuk membersihkan kotoran berlebih pada pori-pori.",
    "P02": "Penanganan whitehead dapat menggunakan sabun wajah yang mengandung benzoyl peroxide untuk mengontrol minyak berlebih dan membunuh bakteri penyebab jerawat, serta menghindari memencet komedo agar tidak meradang.",
    "P03": "Penanganan dapat dilakukan dengan menggunakan pembersih wajah yang mengandung benzoyl peroxide untuk mengontrol minyak berlebih serta menghindari paparan sinar matahari berlebih yang dapat memperburuk kondisi papula.",
    "P04": "Jerawat pustules memerlukan perawatan kulit yang tepat seperti menggunakan pembersih wajah yang mengandung benzoyl peroxide atau asam salisilat (salicylic acid) untuk membersihkan sumbatan pori dan meredakan peradangan.",
    "P05": "Perawatan yang dapat dilakukan di rumah yaitu menggunakan pembersih wajah (face wash), strip pori (pore strips), eksfoliator, dan masker wajah untuk membersihkan kotoran berlebih pada pori-pori.",
    "P06": "Cystic acne merupakan jenis jerawat yang cukup parah sehingga memerlukan penanganan dokter. Pengobatan biasanya bertujuan untuk mengurangi rasa sakit dan peradangan.",
    "P07": "Jika kondisi tidak membaik, pasien disarankan berkonsultasi dengan dokter untuk mendapatkan obat yang sesuai seperti retinoid atau antibiotik untuk hasil yang lebih efektif.",
    "P08": "Langkah utamanya adalah menghentikan penggunaan obat kortikosteroid oles secara total, lalu memulihkan kondisi kulit di awal ('priming the skin') dengan cara menghentikan pemakaian produk pembersih, pelembap, atau eksfoliasi wajah yang tidak perlu. Dokter dapat meresepkan doxycycline-modified release.",
    "P09": "Perawatan perioral dermatitis yang dapat dilakukan di rumah yaitu menghentikan penggunaan krim kortikosteroid secara total dan mengistirahatkan kulit (priming the skin) dari pemakaian pembersih, pelembap, atau scrub wajah.",
    "P10": "Penanganan Pityrosporum folliculitis dapat menggunakan krim antijamur topikal seperti clotrimazole untuk mengatasi pertumbuhan jamur berlebih pada kulit. Jika tidak sembuh, disarankan konsultasi dokter untuk obat antijamur oral.",
    "P11": "Meredakan gejala dengan pelembap, eksfoliator (urea, lactic acid, atau salicylic acid). Jika perlu, terapi medis modern seperti laser atau terapi cahaya dapat dilakukan di klinik dokter.",
    "P12": "Solusi pengobatan paling efektif adalah mengonsumsi obat keras isotretinoin oral (dengan dosis 0,5-1 mg/kg per hari) selama 4 hingga 5 bulan.",
    "P13": "Solusi paling efektif adalah dengan berhenti mencukur atau dengan menghilangkan folikel rambut yang menjadi pemicunya."
}

# ==========================================
# 2. BOBOT PAKAR (GANTI DENGAN DATA DARI JURNAL ANDA)
# ==========================================
NILAI_PAKAR = {
    "P01": { "U01": 0.8, "U03": 0.8, "U21": 0.7, "U04": 0.6, "U14": 0.6, "U32": 0.5 },
    "P02": { "U01": 0.8, "U02": 0.8, "U21": 0.7, "U04": 0.6, "U14": 0.6, "U32": 0.5 },
    "P03": { "U06": 0.8, "U07": 0.8, "U13": 0.7, "U15": 0.7, "U05": 0.6, "U32": 0.6 },
    "P04": { "U07": 0.8, "U08": 0.8, "U13": 0.7, "U15": 0.7, "U05": 0.6, "U32": 0.6 },
    "P05": { "U09": 0.8, "U15": 0.8, "U13": 0.7, "U25": 0.7, "U19": 0.6, "U32": 0.6 },
    "P06": { "U10": 0.9, "U13": 0.8, "U15": 0.8, "U25": 0.8, "U19": 0.7, "U32": 0.6 },
    "P07": { "U07": 0.9, "U08": 0.9, "U09": 0.8, "U25": 0.8, "U19": 0.7, "U30": 0.7 },
    "P08": { "U07": 0.8, "U08": 0.8, "U22": 0.8, "U17": 0.7, "U24": 0.6, "U31": 0.6, "U16": 0.5, "U23": 0.5 },
    "P09": { "U07": 0.8, "U08": 0.8, "U18": 0.8, "U30": 0.6, "U23": 0.5 },
    "P10": { "U12": 0.9, "U07": 0.8, "U08": 0.8, "U19": 0.7, "U32": 0.6, "U16": 0.5, "U22": 0.5 },
    "P11": { "U07": 0.8, "U20": 0.7, "U30": 0.6, "U23": 0.5 },
    "P12": { "U10": 0.9, "U07": 0.8, "U08": 0.8, "U18": 0.7, "U31": 0.6 },
    "P13": { "U07": 0.8, "U08": 0.8, "U13": 0.8, "U32": 0.6 }
}

BOBOT_USER = {
    1: 1.0,  # Sangat Yakin
    2: 0.8,  # Yakin
    3: 0.6,  # Cukup Yakin
    4: 0.4,  # Sedikit Yakin
    5: 0.2,  # Ragu-ragu
    6: 0.0   # Tidak Mengalami
}

# ==========================================
# 3. ALGORITMA DYNAMIC QUESTIONING
# ==========================================
def penentuan_pertanyaan_selanjutnya(disease_cf, asked_symptoms):
    unasked = set()
    for rules in NILAI_PAKAR.values():
        for sym in rules:
            if sym not in asked_symptoms:
                unasked.add(sym)

    # Jika semua gejala sudah ditanyakan, hentikan
    if not unasked:
        return None

    # KONDISI 1: Belum ada penyakit yang terdeteksi (Semua CF = 0)
    # Sistem akan mencari gejala yang paling umum / berbobot besar untuk memancing diagnosa
    if max(disease_cf.values()) == 0:
        sym_weight = {}
        for d, rules in NILAI_PAKAR.items():
            for sym, weight in rules.items():
                if sym in unasked:
                    sym_weight[sym] = sym_weight.get(sym, 0) + weight
        # Kembalikan gejala dengan total bobot tertinggi
        return max(sym_weight, key=sym_weight.get)

    # KONDISI 2: Sudah ada kecurigaan penyakit (Ada CF > 0)
    # Sistem HANYA akan mengejar gejala dari penyakit dengan kemungkinan tertinggi
    sorted_diseases = sorted(disease_cf.items(), key=lambda x: x[1], reverse=True)
    
    for d, cf in sorted_diseases:
        if cf == 0:
            continue # Abaikan penyakit yang belum ada bukti gejalanya
        
        # Cari gejala dari penyakit ini yang belum ditanyakan
        unasked_for_d = {sym: weight for sym, weight in NILAI_PAKAR[d].items() if sym not in asked_symptoms}
        
        if unasked_for_d:
            # Tanyakan gejala dengan bobot pakar tertinggi untuk penyakit ini
            return max(unasked_for_d, key=unasked_for_d.get)
            
    # Jika program sampai ke sini, artinya semua penyakit yang CF-nya > 0 
    # sudah ditanyakan semua gejalanya. Diagnosa selesai.
    return None

def update_certainty_factor(disease_cf, symptom, user_cf):
    # Update CF untuk SEMUA penyakit yang memiliki gejala ini
    for d, rules in NILAI_PAKAR.items():
        if symptom in rules:
            cf_pakar = rules[symptom]
            cf_gejala = user_cf * cf_pakar
            
            # Rumus Kombinasi CF: CF_old + CF_new * (1 - CF_old)
            disease_cf[d] = disease_cf[d] + cf_gejala * (1 - disease_cf[d])
            
    return disease_cf

# ==========================================
# 4. ANTARMUKA PENGGUNA (MAIN LOOP)
# ==========================================
def bersihkan_layar():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    bersihkan_layar()
    print("="*65)
    print(" SISTEM PAKAR DIAGNOSA JERAWAT (DYNAMIC CF + HEURISTIC SEARCH) ")
    print("="*65)
    print("Jawab pertanyaan berikut dengan tingkat keyakinan Anda:")
    print("1: Sangat Yakin | 2: Yakin | 3: Cukup Yakin")
    print("4: Sedikit Yakin| 5: Ragu  | 6: Tidak Mengalami (Lewati)")
    print("-" * 65)
    
    # Inisialisasi CF semua penyakit = 0
    disease_cf = {p: 0.0 for p in PENYAKIT.keys()}
    asked_symptoms = set()
    nomor_pertanyaan = 1
    
    # DYNAMIC LOOP
    while True:
        # 1. Tentukan pertanyaan terbaik berikutnya
        next_symptom = penentuan_pertanyaan_selanjutnya(disease_cf, asked_symptoms)
        
        # Jika tidak ada lagi pertanyaan yang relevan, keluar dari loop
        if next_symptom is None:
            break
            
        deskripsi = GEJALAS[next_symptom]
        
        # 2. Tanyakan ke pengguna
        while True:
            try:
                jawaban = int(input(f"Q{nomor_pertanyaan}. Apakah {deskripsi}? (1-6): "))
                if 1 <= jawaban <= 6:
                    user_cf = BOBOT_USER[jawaban]
                    break
                else:
                    print("  [!] Pilih angka 1 sampai 6.")
            except ValueError:
                print("  [!] Masukkan angka yang valid.")
                
        # 3. Catat gejala dan Update CF
        asked_symptoms.add(next_symptom)
        
        # Jika user menjawab selain "Tidak Mengalami", update persentase penyakit
        if user_cf > 0:
            disease_cf = update_certainty_factor(disease_cf, next_symptom, user_cf)
            
        nomor_pertanyaan += 1

    # ==========================================
    # 5. HASIL DIAGNOSA
    # ==========================================
    print("\n" + "="*65)
    print(" KALKULASI SELESAI. MENAMPILKAN HASIL DIAGNOSA...")
    print("="*65)
    
    # Filter hanya penyakit yang CF-nya > 0 dan urutkan
    hasil_akhir = {p: cf for p, cf in disease_cf.items() if cf > 0}
    hasil_terurut = sorted(hasil_akhir.items(), key=lambda item: item[1], reverse=True)
    
    if len(hasil_terurut) > 0:
        penyakit_tertinggi = hasil_terurut[0][0]
        nilai_tertinggi = hasil_terurut[0][1] * 100
        
        print("\n[ KESIMPULAN DIAGNOSA UTAMA ]")
        print(f"=> Anda terdiagnosa: {PENYAKIT[penyakit_tertinggi]} ({penyakit_tertinggi})")
        print(f"=> Tingkat Keyakinan: {nilai_tertinggi:.2f}%\n")
        
        print("[ SOLUSI PENANGANAN ]")
        print(SOLUSI[penyakit_tertinggi])
        
        if len(hasil_terurut) > 1:
            print("\n--- Kemungkinan Penyakit Lainnya ---")
            for p, cf in hasil_terurut[1:]:
                print(f"- {PENYAKIT[p]}: {cf*100:.2f}%")
    else:
        print("\nAnda sehat atau sistem tidak mendeteksi penyakit berdasarkan input Anda.")
        
    print("\n" + "="*65)

if __name__ == "__main__":
    main()
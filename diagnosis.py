import os

# ==========================================
# 1. BASIS PENGETAHUAN (KNOWLEDGE BASE)
# ==========================================

GEJALAS = {
    "U01": "Pori-pori tersumbat oleh sebum",
    "U02": "Benjolan kecil berwarna putih (Komedo tertutup / Whitehead)",
    "U03": "Benjolan berwarna hitam/kecoklatan (Komedo terbuka / Blackhead)",
    "U04": "Komedo berjumlah sedikit (1-10 buah) di sekitar wajah",
    "U05": "Komedo berjumlah sedang hingga banyak (> 10 buah) di sekitar wajah",
    "U06": "Benjolan kecil (< 5 mm), menonjol di permukaan kulit",
    "U07": "Benjolan berwarna merah muda atau merah (Papula)",
    "U08": "Benjolan bernanah (Pustula)",
    "U09": "Benjolan berukuran sedang hingga besar (5–10 mm) di bawah kulit (Nodul)",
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
    "U25": "Menimbulkan jaringan parut (bopeng / scar acne) pada bekas benjolan",
    "U26": "Benjolan mudah kempes (penyembuhan cepat)",
    "U27": "Benjolan sulit dihilangkan (penyembuhan lama)",
    "U28": "Muncul di saat tertentu saja (misal: saat menstruasi atau wajah kotor)",
    "U29": "Muncul terus-menerus (setiap saat)",
    "U30": "Umumnya dialami oleh anak-anak, remaja, hingga dewasa muda (< 30 tahun)",
    "U31": "Umumnya dialami oleh orang dewasa (30-40 tahun ke atas)",
    "U32": "Dapat dialami oleh segala usia dan jenis kelamin (13-45 tahun)"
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
    "P12": "Gram-negative bacterial folliculitis",
    "P13": "Pseudofolliculitis"
}

SOLUSI = {
    "P01": "Perawatan di rumah: gunakan face wash, pore strips, exfoliator, dan masker wajah. Jika tidak membaik, konsultasi dengan dokter.",
    "P02": "Gunakan sabun wajah mengandung benzoyl peroxide. Jika tidak sembuh, konsultasi dengan dokter untuk retinoid/antibiotik.",
    "P03": "Gunakan pembersih wajah mengandung benzoyl peroxide. Jika kondisi tidak membaik, konsultasi dengan dokter.",
    "P04": "Memerlukan perawatan kulit yang tepat. Jika tidak membaik, konsultasikan dengan dokter untuk penanganan medis.",
    "P05": "Memerlukan perawatan kulit yang tepat. Jika tidak membaik, konsultasikan dengan dokter untuk penanganan medis.",
    "P06": "Jenis jerawat parah, memerlukan penanganan dokter. Pengobatan bertujuan mengurangi rasa sakit dan peradangan.",
    "P07": "Lakukan perawatan sesuai jenis jerawat spesifik yang dialami, jaga kebersihan area sentral wajah secara rutin.",
    "P08": "Hindari pemicu kemerahan (seperti suhu panas/makanan pedas), gunakan pelindung matahari, segera periksakan ke dokter kulit.",
    "P09": "Hentikan penggunaan krim steroid (jika ada) dan gunakan pembersih wajah yang sangat lembut tanpa pewangi.",
    "P10": "Gunakan sabun anti-jamur. Jaga agar kulit tetap kering dan tidak lembap, terutama setelah berkeringat.",
    "P11": "Gunakan pelembap yang mengandung urea atau asam laktat untuk melembutkan kulit kasar.",
    "P12": "Memerlukan antibiotik spesifik dari dokter, hentikan pengobatan jerawat biasa yang mungkin memicu bakteri ini.",
    "P13": "Ubah teknik mencukur, gunakan air hangat dan krim cukur sebelum mencukur, atau pertimbangkan laser hair removal."
}

# ==========================================
# 2. MESIN INFERENSI (INFERENCE ENGINE)
# ==========================================
def diagnosa_penyakit(gejala_user):
    hasil_diagnosa = []
    
    # Kelompok 1: Jerawat Spesifik
    if "U01" in gejala_user and "U03" in gejala_user and "U14" in gejala_user:
        hasil_diagnosa.append("P01")
    
    if "U01" in gejala_user and "U02" in gejala_user and "U14" in gejala_user:
        hasil_diagnosa.append("P02")
        
    if "U06" in gejala_user and "U07" in gejala_user and "U13" in gejala_user and "U15" in gejala_user:
        hasil_diagnosa.append("P03")
        
    if "U08" in gejala_user and "U13" in gejala_user and "U15" in gejala_user:
        hasil_diagnosa.append("P04")
        
    if "U09" in gejala_user and "U13" in gejala_user and "U15" in gejala_user and "U27" in gejala_user:
        hasil_diagnosa.append("P05")
        
    if "U10" in gejala_user and "U13" in gejala_user and "U25" in gejala_user:
        hasil_diagnosa.append("P06")

    # Kelompok 2: Penyakit Payung (Acne Vulgaris)
    jerawat_spesifik = ["P01", "P02", "P03", "P04", "P05", "P06"]
    punya_jerawat = any(p in hasil_diagnosa for p in jerawat_spesifik)
    
    if punya_jerawat and "U17" in gejala_user and "U30" in gejala_user:
        hasil_diagnosa.append("P07")

    # Kelompok 3: Penyakit Kulit Berbeda
    if "U22" in gejala_user and "U17" in gejala_user and "U24" in gejala_user and "U31" in gejala_user:
        hasil_diagnosa.append("P08")
        
    if "U18" in gejala_user and "U23" in gejala_user and "U07" in gejala_user:
        hasil_diagnosa.append("P09")
        
    if "U20" in gejala_user and "U23" in gejala_user and "U06" in gejala_user:
        hasil_diagnosa.append("P11")

    # Kelompok 4: Rumpun Folikulitis
    akar_folikulitis = "U12" in gejala_user and "U13" in gejala_user
    
    if akar_folikulitis and "U19" in gejala_user and "U16" in gejala_user:
        hasil_diagnosa.append("P10")
        
    if akar_folikulitis and "U08" in gejala_user and "U17" in gejala_user:
        hasil_diagnosa.append("P12")
        
    if akar_folikulitis and "U18" in gejala_user:
        hasil_diagnosa.append("P13")

    return hasil_diagnosa


# ==========================================
# 3. ANTARMUKA PENGGUNA (USER INTERFACE)
# ==========================================
def bersihkan_layar():
    os.system('cls' if os.name == 'nt' else 'clear')

def tampilkan_daftar_gejala():
    print("="*60)
    print("           SISTEM PAKAR DIAGNOSA JERAWAT KULIT           ")
    print("="*60)
    print("Berikut adalah daftar gejala yang mungkin Anda alami:\n")
    
    for kode, deskripsi in GEJALAS.items():
        print(f"[{kode}] {deskripsi}")
    
    print("-" * 60)

def main():
    bersihkan_layar()
    tampilkan_daftar_gejala()
    
    print("\nInstruksi:")
    print("Pilih gejala yang Anda alami berdasarkan kode di atas.")
    print("Pisahkan dengan tanda koma jika lebih dari satu (Contoh: U01, U03, U14, U30)")
    
    # Meminta input dari user
    input_mentah = input("\nMasukkan kode gejala Anda: ")
    
    # Membersihkan input user (menghilangkan spasi berlebih dan merubah ke huruf besar)
    gejala_user = [kode.strip().upper() for kode in input_mentah.split(',')]
    
    # Validasi kode yang dimasukkan
    gejala_valid = []
    for kode in gejala_user:
        if kode in GEJALAS:
            gejala_valid.append(kode)
        else:
            print(f"Peringatan: Kode gejala '{kode}' tidak ditemukan dan akan diabaikan.")
    
    print("\n" + "="*60)
    print("PROSES DIAGNOSA...")
    print("Gejala yang Anda pilih:")
    for kode in gejala_valid:
        print(f"- {GEJALAS[kode]}")
    print("="*60)
    
    # Menjalankan mesin inferensi
    hasil = diagnosa_penyakit(gejala_valid)
    
    # Menampilkan hasil
    print("\n[ HASIL DIAGNOSA ]\n")
    if len(hasil) > 0:
        print("Berdasarkan gejala yang Anda berikan, Anda kemungkinan mengalami:")
        for kode_penyakit in hasil:
            print(f"\n=> {PENYAKIT[kode_penyakit]} ({kode_penyakit})")
            print(f"   Solusi: {SOLUSI.get(kode_penyakit, 'Silakan konsultasi ke dokter.')}")
    else:
        print("Mohon maaf, sistem tidak dapat mengenali penyakit kulit Anda berdasarkan gejala tersebut.")
        print("Gejala mungkin tidak lengkap atau tidak mengarah pada penyakit di basis data kami.")
        print("Sangat disarankan untuk berkonsultasi langsung dengan Dokter Kulit (Dermatolog).")
        
    print("\n" + "="*60)

# Menjalankan program utama
if __name__ == "__main__":
    main()
import os

def cls():
    os.system('cls' if os.name == 'nt' else 'clear')

history = []

while True:
    print("================================")
    print("~ Kalkulator Indeks Masa Tubuh ~")
    print("================================")
    print("1. Hitung IMT")
    print("2. Lihat History Data")
    print("3. Keluar")
    print("================================")

    pilihan = input("Pilih menu (1/2/3): ").strip()

    if pilihan == '1':
        cls()
        print("=== HITUNG IMT ===")

        while True:
            nama = input("Masukkan Nama Anda: ").strip()
            if nama.replace(" ", "").isalpha():
               break
            else:
               print("\nInputan tidak valid! Harap masukkan huruf saja.\n")

        while True:
            bb = input("Masukkan Berat Badan Anda: ").replace(",", ".")
            if bb.replace(".","",1).isdigit():
               bb = float(bb)
               break  
            else:
                print("\nInputan tidak valid! Harap masukkan angka saja (boleh berkoma).\n")

        while True:
            tinggi = input("Masukkan Tinggi Badan Anda: ").replace(",", ".")
            if tinggi.replace(".", "", 1).isdigit():
               tinggi = float(tinggi)
               break  
            else:
               print("\nInputan tidak valid! Harap masukkan angka saja (boleh berkoma).\n")

        tinggi_meter = tinggi/100
        imt = bb / (tinggi_meter**2)

        print("\n=== HASIL PERHITUNGAN ===")
        print("Nama: ",nama)
        print("Berat Badan: ",bb,"kg")
        print("Tinggi Badan: ",tinggi,"cm")
        print(f"Nilai IMT Anda adalah: {imt:.2f}")

        if imt < 18.5:
          kategori="Kekurangan berat badan (Underweight)"
          saran="Semangat tingkatkan asupan kalori dengan makanan bergizi seimbang!!"
        elif 18.5 <= imt < 25:
          kategori="Berat badan normal (Normal)"
          saran="Ayo terus pertahankan pola makan sehat dan rutin olahraga agar berat badan tetap stabil!!"
        elif 25 <= imt < 30:
          kategori="Kelebihan berat badan (Overweight)"
          saran="Kurangi konsumsi gula serta lemak jenuh dan tingkatkan aktivitas fisik harian anda :D"
        else:
          kategori="Obesitas (Obese)"
          saran="Ayo terapkan defisit kalori secara bertahap, rutin olahraga, serta konsultasikan dengan dokter atau ahli gizi."
         
        print("Kategori: " ,kategori)
        print(saran)

        data_baru = {
            "nama": nama,
             "bb": bb,
             "tinggi": tinggi,
             "imt": imt,
             "kategori": kategori
        }
        history.append(data_baru)

        input("\nTekan Enter untuk kembali ke menu utama...")
        cls()

    elif pilihan == '2':
        cls()
        print("=== HISTORY PERHITUNGAN IMT ===")
        if len(history) == 0:
            print("Belum ada data yang dimasukkan.")
        else:
            for i, data in enumerate(history, start=1):
                print(f"{i}. Nama: {data['nama']} | BB: {data['bb']} kg | TB: {data['tinggi']} cm | IMT: {data['imt']:.2f} ({data['kategori']})")
        
        input("\nTekan Enter untuk kembali ke menu utama...")
        cls()

    elif pilihan == '3':
        print("\nTerima kasih telah menggunakan kalkulator ini. Sampai jumpa!")
        break

    else:
        print("\nPilihan tidak valid! Silakan masukkan angka 1, 2, atau 3.\n")
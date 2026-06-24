# Data awal mahasiswa
data_mahasiswa = [
    ["Ahmad", 85],
    ["Budi", 78],
    ["Citra", 90]
]

while True:
    print("\n====================================")
    print(" APLIKASI MANAJEMEN NILAI MAHASISWA")
    print("====================================")
    print("1. Tampilkan Data")
    print("2. Tambah Data")
    print("3. Ubah Data")
    print("4. Hapus Data")
    print("5. Cari Data")
    print("6. Urutkan Data Berdasarkan Nilai")
    print("7. Hitung Rata-rata Nilai")
    print("8. Keluar")

    pilihan = input("Pilih menu 1-8: ")

    # 1. Tampilkan Data
    if pilihan == "1":
        if len(data_mahasiswa) == 0:
            print("Data mahasiswa kosong.")
        else:
            print("\nDaftar Nilai Mahasiswa")
            for i, data in enumerate(data_mahasiswa, start=1):
                print(f"{i}. Nama: {data[0]} | Nilai: {data[1]}")

    # 2. Tambah Data
    elif pilihan == "2":
        nama = input("Masukkan nama mahasiswa: ")
        nilai = int(input("Masukkan nilai mahasiswa: "))
        data_mahasiswa.append([nama, nilai])
        print("Data berhasil ditambahkan.")

    # 3. Ubah Data
    elif pilihan == "3":
        nama = input("Masukkan nama mahasiswa yang ingin diubah: ")

        ditemukan = False
        for data in data_mahasiswa:
            if data[0].lower() == nama.lower():
                data[0] = input("Masukkan nama baru: ")
                data[1] = int(input("Masukkan nilai baru: "))
                ditemukan = True
                print("Data berhasil diubah.")
                break

        if not ditemukan:
            print("Data tidak ditemukan.")

    # 4. Hapus Data
    elif pilihan == "4":
        nama = input("Masukkan nama mahasiswa yang ingin dihapus: ")

        ditemukan = False
        for data in data_mahasiswa:
            if data[0].lower() == nama.lower():
                data_mahasiswa.remove(data)
                ditemukan = True
                print("Data berhasil dihapus.")
                break

        if not ditemukan:
            print("Data tidak ditemukan.")

    # 5. Cari Data
    elif pilihan == "5":
        cari = input("Masukkan nama mahasiswa: ")

        ditemukan = False
        for data in data_mahasiswa:
            if data[0].lower() == cari.lower():
                print(f"Nama: {data[0]} | Nilai: {data[1]}")
                ditemukan = True

        if not ditemukan:
            print("Data tidak ditemukan.")

    # 6. Urutkan Nilai
    elif pilihan == "6":
        data_mahasiswa.sort(key=lambda x: x[1], reverse=True)
        print("Data berhasil diurutkan berdasarkan nilai tertinggi.")

    # 7. Hitung Rata-rata
    elif pilihan == "7":
        if len(data_mahasiswa) > 0:
            total = 0
            for data in data_mahasiswa:
                total += data[1]

            rata = total / len(data_mahasiswa)
            print("Rata-rata nilai mahasiswa:", round(rata, 2))
        else:
            print("Data kosong.")

    # 8. Keluar
    elif pilihan == "8":
        print("Program selesai. Terima kasih.")
        break

    else:
        print("Pilihan tidak valid.")
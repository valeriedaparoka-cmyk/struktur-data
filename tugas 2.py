nama_benar = "valerie"
nama = input("masukan nama anda: ")

if nama.lower() == nama_benar:
    print("nama benar, lanjut ke program berikutnya\n")

    # input angka
    angka = int(input("masukan angka(1-10): "))

    # validasi angka
    if 1 <= angka <= 10:
        print(f"\ntabel perkalian {angka}:")
        for i in range(1, 11):
            print(f"{angka} x {i} = {angka * i}")
    else:
        print("angka harus 1 sampai 10")

else:
    print("silahkan coba lagi")
import os
import bangun_datar

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

while True:
    clear()

    print("1. Persegi")
    print("2. Persegi Panjang")
    print("3. Segitiga")
    print("4. Jajar Genjang")
    print("5. Layang-Layang")
    print("6. Belah Ketupat")
    print("7. Trapesium")
    print("8. Lingkaran")
    print("9. Heksagon")
    print("10. Pentagon")
    print("11. Keluar")

    pilih = int(input("\nPilih bangun datar: "))

    if pilih == 1:
        s = float(input("Sisi: "))
        luas, kel = bangun_datar.persegi(s)
        print("Luas:", luas)
        print("Keliling:", kel)

    elif pilih == 2:
        p = float(input("Panjang: "))
        l = float(input("Lebar: "))
        luas, kel = bangun_datar.persegi_panjang(p, l)
        print("Luas:", luas)
        print("Keliling:", kel)

    elif pilih == 3:
        a = float(input("Alas: "))
        t = float(input("Tinggi: "))
        s1 = float(input("Sisi 1: "))
        s2 = float(input("Sisi 2: "))
        s3 = float(input("Sisi 3: "))
        luas, kel = bangun_datar.segitiga(a, t, s1, s2, s3)
        print("Luas:", luas)
        print("Keliling:", kel)

    elif pilih == 11:
        clear()
        break

    input()       
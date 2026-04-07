# TUGAS PYTHON AI B10
# =========================================
# by Rommel - AI DEV
# =========================================

# 1. Deklarasi Variabel dan Tipe Data
nama = "Rommel"        # string
umur = 51              # integer
tinggi = 170.5         # float
is_student = True      # boolean
hobi = ["Travelling", "Teaching", "Business", "Social Work", "Musik"]  # list

print("=== Deklarasi Variabel ===")
print(nama, umur, tinggi, is_student, hobi)


# 2. Manipulasi String
print("\n=== Manipulasi String ===")
teks1 = "Infinite"
teks2 = "Learning"

gabungan = teks1 + " " + teks2
print("Gabungan:", gabungan)

print("Panjang string:", len(gabungan))
print("Huruf besar:", gabungan.upper())
print("Huruf kecil:", gabungan.lower())


# 3. Operasi Matematika
print("\n=== Operasi Matematika ===")
a = 12
b = 3

print("Penjumlahan:", a + b)
print("Pengurangan:", a - b)
print("Perkalian:", a * b)
print("Pembagian:", a / b)
print("Pembagian bulat:", a // b)
print("Modulus:", a % b)


# 4. List dan Akses Elemen
print("\n=== List ===")
print("List awal:", hobi)

print("Elemen pertama:", hobi[0])

hobi.append("Traveling")
print("Setelah tambah:", hobi)

hobi.pop()
print("Setelah hapus:", hobi)


# 5. Input dari User
print("\n=== Input User ===")
nama_user = input("Masukkan nama: ")
umur_user = input("Masukkan umur: ")

print(f"Halo, nama saya {nama_user} dan umur saya {umur_user} tahun.")

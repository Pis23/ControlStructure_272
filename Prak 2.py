
a = float(input("Masukkan angka pertama = "))
b = float(input("Masukkan angka kedua = "))
c = float(input("Masukkan angka ketiga = "))

if a>b and a>c:
    l = a
elif b>a and b>c:
    l = b
elif c>a and c>b:
    l = c
else:
    l = print("Tidak ada angka terbesar")

print("Angka terbesar adalah = ", l)
# 27 November 2026

# mendefinisikan fungsi turunan
def f(x, y):
    return x + y - x * y
    # mengembalikan hasil perhitungan fungsi turunan
# mendefinisikan parameter awal
x0 = 0.0
y0 = 1.0
h = 0.1
nilai_acuan = 1.104817
# menghitung nilai y1 menggunakan metode Euler
y1 = y0 + h * f(x0, y0)

# menghitung galat absolut antara nilai acuan dan hasil estimasi
galat_absolut = abs(nilai_acuan - y1)

# menampilkan garis pembatas
print("=" * 50)

# menampilkan judul hasil perhitungan
print("Hasil Estimasi Menggunakan Metode Euler Adalah:")

# menampilkan garis pembatas
print("=" * 50)

# menampilkan hasil estimasi nilai y1
print("Nilai y1 = ", y1)

# menampilkan hasil galat absolut dengan enam angka di belakang koma
print(f"Galat absolut =  {galat_absolut:.6f}")
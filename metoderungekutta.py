# mendefinisikan fungsi turunan
def f(x, y):
    return x + y - x * y
    # mengembalikan hasil perhitungan fungsi turunan
# mendefinisikan parameter awal
x0 = 0.0
y0 = 1.0
h = 0.1
nilai_acuan = 1.104817
# menghitung nilai k1, k2, k3, dan k4
k1 = h * f(x0, y0)
k2 = h * f(x0 + h/2, y0 + k1/2)
k3 = h * f(x0 + h/2, y0 + k2/2)
k4 = h * f(x0 + h, y0 + k3)
# menghitung estimasi nilai y1 menggunakan metode Runge-Kutta orde 4
y1 = y0 + 1/6 * (k1 + 2 * k2 + 2 * k3 + k4)
# menghitung galat absolut antara nilai acuan dan hasil estimasi
galat_absolut = abs(nilai_acuan - y1)
# menampilkan garis pembatas
print("=" * 50)
# menampilkan judul hasil perhitungan
print("Hasil Estimasi Menggunakan Metode Runge-Kutta Adalah")
# menampilkan garis pembatas
print("=" * 50)
# menampilkan nilai k1 dengan enam angka di belakang koma
print(f"Nilai k1 = {k1:.6f}")
# menampilkan nilai k2 dengan enam angka di belakang koma
print(f"Nilai k2 = {k2:.6f}")
# menampilkan nilai k3 dengan enam angka di belakang koma
print(f"Nilai k3 = {k3:.6f}")
# menampilkan nilai k4 dengan enam angka di belakang koma
print(f"Nilai k4 = {k4:.6f}")
# menampilkan hasil estimasi nilai y1
print(f"Nilai y1 = {y1:.6f}")
# menampilkan nilai galat absolut
print(f"Galat absolut = {galat_absolut:.6f}")
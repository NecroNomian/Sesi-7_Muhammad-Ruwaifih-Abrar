data_mahasiswa = []

jumlah = int(input("Masukkan jumlah mahasiswa: "))

for i in range(jumlah):
    print("\nData Mahasiswa Ke-", i + 1)

    nama = input("Nama: ")
    kehadiran = input("Kehadiran (tinggi/rendah): ").lower()
    tugas = input("Tugas (lengkap/tidak lengkap): ").lower()

    if kehadiran == "tinggi":
        status = "Aktif"
    else:
        status = "Tidak Aktif"

    if kehadiran == "tinggi" and tugas == "lengkap":
        keterangan = "Mahasiswa Disiplin"
    else:
        keterangan = "Perlu Evaluasi"

    data_mahasiswa.append([
        nama,
        kehadiran,
        tugas,
        status,
        keterangan
    ])

print("\n===== HASIL PRESENSI =====")

for data in data_mahasiswa:
    print("\nNama        :", data[0])
    print("Kehadiran   :", data[1])
    print("Tugas       :", data[2])
    print("Status      :", data[3])
    print("Keterangan  :", data[4])

print("\n===== MAHASISWA DISIPLIN =====")

for data in data_mahasiswa:
    if data[4] == "Mahasiswa Disiplin":
        print(data[0])

print("\nProgram Berhasil Dijalankan")
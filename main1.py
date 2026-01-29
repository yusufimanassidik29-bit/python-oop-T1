# Inisialisasi list untuk menyimpan data
data_mahasiswa = []

def tampil_data():
    print("\n" + "="*30)
    print("      DAFTAR MAHASISWA")
    print("="*30)
    
    if not data_mahasiswa:
        print("Data masih kosong!")
    else:
        print(f"{'ID':<5} | {'NAMA':<15} | {'KELAS':<10}")
        print("-" * 35)
        for d in data_mahasiswa:
            print(f"{d['id']:<5} | {d['nama']:<15} | {d['kelas']:<10}")
    print("="*30)

def tambah_data():
    print("\n--- Tambah Data Baru ---")
    try:
        id_mhs = int(input("Masukkan ID    : "))
        
        # Cek apakah ID sudah ada agar tidak duplikat
        for d in data_mahasiswa:
            if d['id'] == id_mhs:
                print("Error: ID sudah digunakan!")
                return
        
        nama = input("Masukkan Nama  : ")
        kelas = input("Masukkan Kelas : ")
        
        # Membuat dictionary data baru
        mhs_baru = {
            "id": id_mhs,
            "nama": nama,
            "kelas": kelas
        }
        
        # Menambahkan ke list utama
        data_mahasiswa.append(mhs_baru)
        print("Berhasil: Data telah ditambahkan.")
    except ValueError:
        print("Error: ID harus berupa angka!")

def ubah_data():
    tampil_data()
    if not data_mahasiswa:
        return
        
    try:
        id_cari = int(input("\nMasukkan ID yang akan diubah: "))
        found = False
        
        for d in data_mahasiswa:
            if d['id'] == id_cari:
                print(f"Data ditemukan: {d['nama']}")
                d['nama'] = input("Nama Baru  : ")
                d['kelas'] = input("Kelas Baru : ")
                print("Berhasil: Data telah diubah.")
                found = True
                break
        
        if not found:
            print("Error: ID tidak ditemukan.")
    except ValueError:
        print("Error: Input tidak valid.")

def hapus_data():
    tampil_data()
    if not data_mahasiswa:
        return
        
    try:
        id_cari = int(input("\nMasukkan ID yang akan dihapus: "))
        for i in range(len(data_mahasiswa)):
            if data_mahasiswa[i]['id'] == id_cari:
                del data_mahasiswa[i]
                print("Berhasil: Data telah dihapus.")
                return
        
        print("Error: ID tidak ditemukan.")
    except ValueError:
        print("Error: Input tidak valid.")

# Fungsi Utama (Main Loop)
def main():
    while True:
        print("\n=== MENU CRUD HSI ===")
        print("1. Tambah data")
        print("2. Tampilkan data")
        print("3. Ubah data")
        print("4. Hapus data")
        print("0. Keluar")
        
        pilihan = input("Pilih menu (0-4): ")
        
        if pilihan == '1':
            tambah_data()
        elif pilihan == '2':
            tampil_data()
        elif pilihan == '3':
            ubah_data()
        elif pilihan == '4':
            hapus_data()
        elif pilihan == '0':
            print("Program dihentikan. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")

# Menjalankan Program
if __name__ == "__main__":
    main()
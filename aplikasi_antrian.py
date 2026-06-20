from sistem_antrian import ManajerAntrian, muat_data_awal

def jalankan_aplikasi():
    sistem = ManajerAntrian()
    muat_data_awal('antrian.csv', sistem)
    
    daftar_layanan = {
        '1': 'KARTU KELUARGA', '2': 'AKTA KELAHIRAN', '3': 'AKTA KEMATIAN',
        '4': 'KTP', '5': 'KIA', '6': 'IKD', '7': 'SURAT PINDAH',
        '8': 'PEREKAM KTP', '9': 'GANTI FOTO/TTD'
    }

    while True:
        print("\n=== SISTEM ANTRIAN DISDUKCAPIL ===")
        print("1. Tampilkan Semua Antrian")
        print("2. Tambah Antrian Baru")
        print("3. Panggil Antrian (Proses)")
        print("4. Keluar")
        
        pilihan = input("Pilih menu (1-4): ")
        
        if pilihan == '1':
            sistem.tampilkan_semua()
        elif pilihan == '2':
            nomor = sistem.buat_nomor_urut()
            print(f"Nomor antrian: {nomor}")
            nik = input("NIK: ")
            nama = input("Nama: ")
            print("\nPilih Layanan:")
            for k, v in daftar_layanan.items():
                print(f"{k}. {v}")
            kode = input("Masukkan angka (1-9): ")
            layanan = daftar_layanan.get(kode, "LAIN-LAIN")
            
            sistem.tambah_antrian_belakang(nomor, nik, nama, layanan)
            sistem.simpan_ke_file(nomor, nik, nama, layanan)
            print(f"Data {nama} berhasil masuk antrian!")
        elif pilihan == '3':
            if not sistem.proses_panggil_antrian():
                print("Antrian sedang kosong.")
        elif pilihan == '4':
            print("Terima kasih, program ditutup.")
            break
        else:
            print("Pilihan salah, silakan coba lagi.")

if __name__ == "__main__":
    jalankan_aplikasi()
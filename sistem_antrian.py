import csv

class NodeAntrian:
    def __init__(self, nomor, nik, nama, layanan):
        self.nomor = nomor
        self.nik = nik
        self.nama = nama
        self.layanan = layanan
        self.selanjutnya = None

class ManajerAntrian:
    def __init__(self):
        self.kepala = None

    def tambah_antrian_belakang(self, nomor, nik, nama, layanan):
        node_baru = NodeAntrian(nomor, nik, nama, layanan)
        if not self.kepala:
            self.kepala = node_baru
            return
        penunjuk = self.kepala
        while penunjuk.selanjutnya:
            penunjuk = penunjuk.selanjutnya
        penunjuk.selanjutnya = node_baru

    def tampilkan_semua(self):
        penunjuk = self.kepala
        if not penunjuk:
            print("\nAntrian masih kosong!")
            return
        print(f"\n{'NO':<5} | {'NIK':<20} | {'NAMA':<15} | {'LAYANAN'}")
        print("-" * 65)
        while penunjuk:
            print(f"{penunjuk.nomor:<5} | {penunjuk.nik:<20} | {penunjuk.nama:<15} | {penunjuk.layanan}")
            penunjuk = penunjuk.selanjutnya

    def buat_nomor_urut(self):
        penunjuk = self.kepala
        if not penunjuk: return "N01"
        while penunjuk.selanjutnya: penunjuk = penunjuk.selanjutnya
        angka_terakhir = int(penunjuk.nomor[1:]) 
        return f"N{angka_terakhir + 1:02d}"

    def simpan_ke_file(self, nomor, nik, nama, layanan):
        try:
            with open('antrian.csv', mode='a', encoding='utf-8', newline='') as file:
                penulis = csv.writer(file, delimiter=';')
                penulis.writerow([nomor, nik, nama, layanan])
        except PermissionError:
            print("\n!!! ERROR: Tutup file antrian.csv di Excel sebelum menambah data !!!")

    def proses_panggil_antrian(self):
        if not self.kepala: return False
        print(f"\nSedang memanggil: {self.kepala.nomor} - {self.kepala.nama}")
        self.kepala = self.kepala.selanjutnya
        self._sinkronisasi_data()
        return True

    def _sinkronisasi_data(self):
        with open('antrian.csv', mode='w', encoding='utf-8', newline='') as file:
            penulis = csv.writer(file, delimiter=';')
            penulis.writerow(['NO_ANTRIAN', 'NIK', 'NAMA', 'LAYANAN'])
            penunjuk = self.kepala
            while penunjuk:
                penulis.writerow([penunjuk.nomor, penunjuk.nik, penunjuk.nama, penunjuk.layanan])
                penunjuk = penunjuk.selanjutnya

def muat_data_awal(nama_file, manajer):
    try:
        with open(nama_file, mode='r', encoding='utf-8') as file:
            pembaca = csv.DictReader(file, delimiter=';')
            for baris in pembaca:
                manajer.tambah_antrian_belakang(baris['NO_ANTRIAN'], baris['NIK'], baris['NAMA'], baris['LAYANAN'])
    except FileNotFoundError:
        pass
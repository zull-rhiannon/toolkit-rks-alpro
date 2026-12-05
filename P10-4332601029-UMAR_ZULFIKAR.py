# NAMA: Umar Zulfikar
# NIM: 4332601029
# Kelas: RKS 1A Pagi

import hashlib # mengimpor modul hashlib untuk menghitung hash dari berkas (modul bawaan Python untuk menghitung hash)
import os.path # mengimpor modul os.path untuk memeriksa keberadaan berkas (modul bawaan Python untuk operasi sistem dan path)

# Soal 3
# Memuat port dari berkas (pola nya mirip dengan slide dari ppt Program CLI Git halaman 8 ditambah dengan cheat sheet halaman 13)
# Fungsi muat() ini akan menjadi yang pertama dijalankan saat program mulai, sehingga port yang valid akan dimuat ke dalam list ports = [] dan dapat digunakan untuk pilihan 1 (cek port) dan pilihan 3 (integritas berkas)
def muat(nama): # akan membuat fungsi dengan nama muat dengan parameter nama
    ports = [] # wadah untuk menyimpan port yang valid
    try: # akan mencoba menjalankan baris, jika terjadi error akan masuk ke except
        with open(nama) as f: # akan membuka berkas dengan nama yang diberikan dalam mode baca (read)
            for baris in f: # untuk setiap baris dalam file akan mengambil isi berkas satu baris per putaran
                ports.append(int(baris)) # akan mengubah baris menjadi integer, sehingga isi dari ports.txt seperti http akan memicu ValueError, dan menambahkan port yang valid ke list ports = [] yang telah dibuat tadi
    except FileNotFoundError: # akan "menangkap" error FileNotFoundError pada berkas yang tidak ada
        print(nama, "tidak ada, mulai dengan data kosong.") # akan menampilkan teks nama berkas tidak ada, mulai dengan data kosong.
    return ports # akan mengembalikan list ports = [] yang berisi port-port yang valid dari berkas, atau list kosong jika berkas tidak ada

# Pilihan 1: cek port (pola nya mirip dengan slide dari ppt Program CLI Git halaman 6)
def menu_cek_port(ports): # akan membuat fungsi dengan nama menu_cek_port dengan parameter ports
    if len(ports) == 0: # akan memeriksa apakah list ports = [] kosong
        print("Belum ada port untuk dicek.") # jika list ports = [] kosong, maka akan menampilkan teks Belum ada port untuk dicek.
        return # akan mengembalikan kontrol ke pemanggil fungsi menu_cek_port() dan menghentikan eksekusi fungsi menu_cek_port()
    for p in ports: # untuk setiap port yang valid dalam list ports = [] akan diperiksa apakah port tersebut berisiko atau aman
        if p in [21, 23, 3389]: # akan memeriksa apakah port berada dalam list [21, 23, 3389] yang berisi port-port yang berisiko
            print(p, "berisiko") # jika port berada dalam list [21, 23, 3389], maka akan menampilkan teks port berisiko
        else: 
            print(p, "aman") # jika port tidak berada dalam list [21, 23, 3389], maka akan menampilkan teks port aman

# Pilihan 2: hash teks (pola nya mirip dengan slide dari ppt Program CLI Git halaman 6)
def menu_hash(): # akan membuat fungsi dengan nama menu_hash
    t = input("Teks: ") # akan meminta input teks dari pengguna dan menyimpannya ke dalam variabel t
    print(hashlib.sha256(t.encode()).hexdigest()[:16]) # akan menghitung hash SHA-256 dari teks yang diberikan, mengubahnya menjadi heksadesimal, mengambil 16 karakter pertama, dan menampilkannya

# Soal 1
# Fungsi hash berkas dari Pekan IX
def hash_berkas(nama):
    with open(nama, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

# Soal 1
# Pilihan 3: yang akan terjadi saat pengguna memilih menu integritas berkas, yaitu memeriksa apakah berkas telah berubah sejak baseline hash terakhir disimpan. Jika baseline hash belum ada, maka akan dibuat baru.
def menu_integritas(): # akan membuat fungsi dengan nama menu_integritas
    nama = input("Nama berkas: ") # akan meminta input nama berkas dari pengguna dan menyimpannya ke dalam variabel nama
    nama_baseline = "baseline-" + nama # akan membuat nama berkas baseline dengan menambahkan prefix "baseline-" ke nama berkas yang diberikan pengguna
    try:
        sekarang = hash_berkas(nama) # akan memanggil fungsi hash_berkas dengan parameter nama = nama berkas yang diberikan pengguna dan menyimpan hasilnya ke dalam variabel sekarang, dimana ini untuk melihat bentuk hash dari file yang diberikan pengguna
    except FileNotFoundError: # akan "menangkap" error FileNotFoundError pada berkas yang tidak ada
        print(nama, "tidak ada.") # jika berkas yang diberikan pengguna tidak ada, maka akan menampilkan teks nama berkas tidak ada.
        return

    if os.path.exists(nama_baseline): # akan memeriksa apakah berkas baseline dengan nama_baseline ada
        with open(nama_baseline) as f: # akan membuka berkas baseline dengan nama_baseline dalam mode baca (read)
            tersimpan = f.read().strip() # akan membaca seluruh isi berkas baseline, menghapus spasi dan newline di awal dan akhir, dan menyimpan hasilnya ke dalam variabel tersimpan
        if sekarang == tersimpan: # akan memeriksa apakah hash sekarang sama dengan hash tersimpan
            print("AMAN:", nama, "tidak berubah.") # jika hash sekarang sama dengan hash tersimpan, maka akan menampilkan teks AMAN: nama berkas tidak berubah.
        else:
            print("PERINGATAN:", nama, "berubah!") # jika hash sekarang tidak sama dengan hash tersimpan, maka akan menampilkan teks PERINGATAN: nama berkas berubah!
    else:
        with open(nama_baseline, "w") as f: # akan membuat berkas baseline dengan nama_baseline dalam mode tulis (write) karena berkas baseline belum ada, jadi akan dibuat baru
            f.write(sekarang) # akan menulis hash sekarang ke dalam berkas baseline dengan nama_baseline
        print("Baseline disimpan ke", nama_baseline) # akan menampilkan teks Baseline disimpan ke nama_baseline, yang menunjukkan bahwa baseline hash telah disimpan ke berkas baseline

def main(): # akan membuat fungsi dengan nama main yang akan menjadi titik masuk utama program
    ports = muat("ports.txt")   # Soal 3: dimuat saat program mulai
    while True: # akan membuat loop tak terbatas yang akan terus meminta input dari pengguna hingga pengguna memilih untuk keluar
        pilih = input("Pilih [1/2/3/0]: ").strip() # akan meminta input pilihan dari pengguna, menghapus spasi di awal dan akhir, dan menyimpannya ke dalam variabel pilih
        if pilih == "1": # akan memeriksa apakah pilihan pengguna adalah "1"
            menu_cek_port(ports) # jika pilihan pengguna adalah "1", maka akan memanggil fungsi menu_cek_port dengan parameter ports
        elif pilih == "2": # akan memeriksa apakah pilihan pengguna adalah "2"
            menu_hash() # jika pilihan pengguna adalah "2", maka akan memanggil fungsi menu_hash
        elif pilih == "3":      # Soal 1 # akan memeriksa apakah pilihan pengguna adalah "3"
            menu_integritas() # jika pilihan pengguna adalah "3", maka akan memanggil fungsi menu_integritas
        elif pilih == "0": # akan memeriksa apakah pilihan pengguna adalah "0"
            break # jika pilihan pengguna adalah "0", maka akan keluar dari loop dan menghentikan program
        else:
            print("Pilihan", pilih, "tidak dikenal.") # jika pilihan pengguna tidak dikenal tidak diantara 1, 2, 3, 0, maka akan menampilkan teks Pilihan (nomor yang dipilih) tidak dikenal.

if __name__ == "__main__": # akan memeriksa apakah modul ini dijalankan sebagai program utama, jika ya maka akan memanggil fungsi main()
    main() # akan memanggil fungsi main() untuk menjalankan program utama
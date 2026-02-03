catatan = []
target_harian = None  # dalam menit


def tambah_catatan():
    mapel = input("Masukkan mata pelajaran: ").strip()
    topik = input("Masukkan topik: ").strip()

    while True:
        durasi_str = input("Masukkan durasi belajar (menit): ").strip()
        if not durasi_str:
            print("Durasi tidak boleh kosong. Silakan masukkan angka.")
            continue
        try:
            durasi = int(durasi_str)
            if durasi <= 0:
                print("Durasi harus lebih dari 0.")
                continue
            break
        except ValueError:
            print("Masukkan angka bulat untuk durasi (mis. 30).")

    catatan_baru = {
        "mapel": mapel,
        "topik": topik,
        "durasi": durasi,
    }
    catatan.append(catatan_baru)
    print("Catatan berhasil ditambahkan.")


def lihat_catatan():
    if not catatan:
        print("Belum ada catatan belajar.")
        return

    print("\n=== Daftar Catatan Belajar ===")
    for i, c in enumerate(catatan, start=1):
        mapel = c.get("mapel", "-")
        topik = c.get("topik", "-")
        durasi = c.get("durasi", 0)
        print(f"{i}. {mapel} - {topik} ({durasi} menit)")


def total_waktu():
    if not catatan:
        print("Belum ada catatan belajar.")
        return

    total = 0
    for c in catatan:
        try:
            total += int(c.get("durasi", 0))
        except (TypeError, ValueError):
            continue

    print(f"Total waktu belajar: {total} menit")


def set_target():
    global target_harian
    while True:
        nilai = input("Masukkan target harian (menit): ").strip()
        if not nilai:
            print("Input tidak boleh kosong.")
            continue
        try:
            menit = int(nilai)
            if menit <= 0:
                print("Target harus lebih dari 0 menit.")
                continue
            target_harian = menit
            print(f"Target harian diset: {target_harian} menit")
            break
        except ValueError:
            print("Masukkan angka bulat untuk menit (mis. 60).")


def lihat_target():
    if target_harian is None:
        print("Belum ada target harian yang diset.")
        return
    jam = target_harian // 60
    menit = target_harian % 60
    if jam > 0:
        print(f"Target harian: {jam} jam {menit} menit ({target_harian} menit)")
    else:
        print(f"Target harian: {menit} menit")


def ringkasan_mingguan():
    """Menampilkan ringkasan mingguan berdasarkan catatan yang ada.
    Catatan: saat ini ringkasan menggunakan semua catatan (tidak ada tanggal).
    """
    if not catatan:
        print("Belum ada catatan untuk diringkas.")
        return

    totals = {}
    total_all = 0
    for c in catatan:
        nama = c.get("mapel", "Tidak diketahui")
        try:
            menit = int(c.get("durasi", 0))
        except (TypeError, ValueError):
            menit = 0
        totals[nama] = totals.get(nama, 0) + menit
        total_all += menit

    print("\n=== Ringkasan Mingguan ===")
    print(f"Total semua mata pelajaran: {total_all} menit")
    for mapel, menit in sorted(totals.items(), key=lambda x: -x[1]):
        jam = menit // 60
        sisa = menit % 60
        if jam > 0:
            waktu_str = f"{jam} jam {sisa} menit"
        else:
            waktu_str = f"{sisa} menit"
        persen = (menit / total_all * 100) if total_all > 0 else 0
        print(f"- {mapel}: {waktu_str} ({menit} menit, {persen:.1f}%)")


def simpan_catatan():
    import json
    nama_file = input("Nama file untuk menyimpan (default: catatan.json): ").strip()
    if not nama_file:
        nama_file = "catatan.json"
    data = {
        "catatan": catatan,
        "target_harian": target_harian,
    }
    try:
        with open(nama_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"Berhasil menyimpan ke {nama_file}")
    except Exception as e:
        print(f"Gagal menyimpan file: {e}")


def muat_catatan():
    import json
    global catatan, target_harian
    nama_file = input("Nama file untuk dimuat (default: catatan.json): ").strip()
    if not nama_file:
        nama_file = "catatan.json"
    try:
        with open(nama_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        loaded_catatan = data.get("catatan")
        loaded_target = data.get("target_harian")
        if isinstance(loaded_catatan, list):
            catatan = loaded_catatan
        else:
            print("Format file tidak sesuai: 'catatan' harus berupa list.")
            return
        if isinstance(loaded_target, int) or loaded_target is None:
            target_harian = loaded_target
        else:
            print("Format file: 'target_harian' tidak valid, diabaikan.")
        print(f"Berhasil memuat dari {nama_file}")
    except FileNotFoundError:
        print("File tidak ditemukan.")
    except Exception as e:
        print(f"Gagal memuat file: {e}")


def menu():
    print("\n=== Study Log App ===")
    print("1. Tambah catatan belajar")
    print("2. Lihat catatan belajar")
    print("3. Total waktu belajar")
    print("4. Atur target harian")
    print("5. Lihat target harian")
    print("6. Simpan ke file")
    print("7. Muat dari file")
    print("8. Ringkasan mingguan")
    print("9. Keluar")


if __name__ == "__main__":
    while True:
        menu()
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_catatan()
        elif pilihan == "2":
            lihat_catatan()
        elif pilihan == "3":
            total_waktu()
        elif pilihan == "4":
            set_target()
        elif pilihan == "5":
            lihat_target()
        elif pilihan == "6":
            simpan_catatan()
        elif pilihan == "7":
            muat_catatan()
        elif pilihan == "8":
            ringkasan_mingguan()
        elif pilihan == "9":
            print("Terima kasih, terus semangat belajar!")
            break
        else:
            print("Pilihan tidak valid")
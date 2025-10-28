def jadwal_hari(hari):
    jadwal = ["senin", "selasa", "rabu", "kamis", "jumat",]
    for j in jadwal:
        if j == hari:
            return f"Jadwal hari {hari} tersedia."
    return f"Jadwal hari {hari} tidak ditemukan."

print(jadwal_hari("rabu"))
print(jadwal_hari("sabtu"))
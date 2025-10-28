def hitung_ongkir(berat_kg, kota, asuransi=False):
    
    tarif_dasar ={
        "Solo": 10000,
        "forgetcrocodile": 15000,
        "newcoral": 20000,
        "fullhallowed": 25000
    }
    
    if kota not in tarif_dasar:
        return "kota tidak tersedia"
    
    total = tarif_dasar[kota] + 2000 * berat_kg

    if asuransi:
        total += 3000
    return total

print(hitung_ongkir(2, "Solo"))
print(hitung_ongkir(3, "forgetcrocodile", asuransi=True))

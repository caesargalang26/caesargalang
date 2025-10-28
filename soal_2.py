setoran1 = int(input("masukan setoran1:"))
setoran2 = int(input("masukan setoran2:"))
setoran3 = int(input("masukan setoran3:"))

def total_setoran():
    if setoran1 <= 0 or setoran2 <= 0 or setoran3 <= 0:
        print("input tida valid")
        return
    else :
        total = setoran1 + setoran2 + setoran3
        if total <300000:
            nilai = "rendah"
        elif 300000 <= total <= 600000:
            nilai = "sedang"
        else:
            nilai = "tinggi"

    print("total setoran:", total)
    print("nilai setoran:", nilai)

total_setoran()

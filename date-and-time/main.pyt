import datetime as dt

tanggal = input("Tanggal \t: ").split("0")
bulan = input("Bulan \t\t: ").split("0")
tahun = int(input("Tahun \t\t: "))

date = dt.date(tahun, int(bulan[0] or bulan[1]), int(tanggal[0] or tanggal[1]))
print(f"You born on {date:%A}")

umur = dt.date.today().year - date.year
print(f"Your {umur} Years old")
print(f"You have lived on earth for  {umur} years")
print(
    f"You have lived on earth for  {((dt.date.today().month / dt.date.today().month) * 12) * umur} months")
print(f"you have lived on earth for {(dt.date.today() - date).days} days")

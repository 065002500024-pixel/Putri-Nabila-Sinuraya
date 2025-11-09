def ordinal(n):
    # Aturan khusus untuk angka berakhiran 11, 12, 13
    if 11 <= n % 100 <= 13:
        suffix = "th"
    else:
        akhir = n % 10
        if akhir == 1:
            suffix = "st"
        elif akhir == 2:
            suffix = "nd"
        elif akhir == 3:
            suffix = "rd"
        else:
            suffix = "th"
    return str(n) + suffix


# PROGRAM UTAMA
while True:
    angka = int(input("Masukkan angka (0 untuk berhenti): "))

    if angka == 0:
        print("Program selesai.")
        break

    print(ordinal(angka))   # Output ordinal

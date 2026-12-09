n = int(input("Nhap so nguyen: "))

if n < 2:
    print(n, "khong phai la so nguyen to")
else:
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            print(n, "khong phai la so nguyen to")
            break
    else:
        print(n, "la so nguyen to")

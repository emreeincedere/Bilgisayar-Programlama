sayi = int(input("Bir sayı giriniz: "))
toplam = 0

for i in range(1, sayi + 1):
    if i % 2 == 0:
        toplam += i

print("Çift sayıların toplamı:", toplam)
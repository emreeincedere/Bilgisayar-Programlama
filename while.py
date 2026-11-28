boy = input("Boyunuzu cm olarak giriniz: ")

while boy.isdigit() == False or int(boy) >= 250:
    print("Geçersiz boy!")
    boy = input("Tekrar boyunuzu giriniz: ")

boy = int(boy)
print("Boyunuz:", boy, "cm")
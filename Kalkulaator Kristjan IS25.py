# Kalkulaatori klass, mis teeb erinevaid tehteid
class calculator:
    def __init__(self, a, b):
        # salvestame arvud objekti sisse
        self.a = a
        self.b = b

    # liitmine
    def liitmine(self):
        return self.a + self.b

    # lahutamine
    def lahutamine(self):
        return self.a - self.b

    # korrutamine
    def korrutamine(self):
        return self.a * self.b

    # jagamine
    def jagamine(self):
        return self.a / self.b

    # jäägi leidmine
    def jaak(self):
        return self.a % self.b

    # ruutjuur esimesest arvust
    def ruutjuur(self):
        return self.a ** 0.5

    # astendamine
    def astendamine(self):
        return self.a ** self.b

    # protsendi leidmine
    def protsent(self):
        return self.a * (self.b / 100)

# küsime kasutajalt arvud
a = float(input("Sisesta esimene number: "))
b = float(input("Sisesta teine number: "))

# see on kalkulaatori objekt
kalk = calculator(a, b)

# siia tekib menüü kasutajale
while True:
    print("\nVali tehe:")
    print("1. Liitmine")
    print("2. Lahutamine")
    print("3. Korrutamine")
    print("4. Jagamine")
    print("5. Jäägi leidmine")
    print("6. Ruutjuur")
    print("7. Astendamine")
    print("8. Protsent")
    print("0. Välju valimisest")
    valik = input("Sisesta valik: ")

# siin on valikud mis on menüüs leida
    if valik == "1":
        print("Vastus:", kalk.liitmine())
    elif valik == "2":
        print("Vastus:", kalk.lahutamine())
    elif valik == "3":
        print("Vastus:", kalk.korrutamine())
    elif valik == "4":
        print("Vastus:", kalk.jagamine())
    elif valik == "5":
        print("Vastus:", kalk.jaak())
    elif valik == "6":
        print("Vastus:", kalk.ruutjuur())
    elif valik == "7":
        print("Vastus:", kalk.astendamine())
    elif valik == "8":
        print("Vastus:", kalk.protsent())
    elif valik == "0":
        print("Programm lõpetatud.")
        break
    else:
        print("Vale valik.")
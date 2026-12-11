
class Hero:
    def __init__(self, name):
        self.name = name

    def serang(self):
        print(f"{self.name} menyerang dengan serangan biasa!")


# Class Mage
class Mage(Hero):
    def serang(self):
        print(f"{self.name} mengeluarkan sihir!")

# Class Archer
class Archer(Hero):
    def serang(self):
        print(f"{self.name} menembakkan panah!")

# Class Fighter
class Fighter(Hero):
    def serang(self):
        print(f"{self.name} menyerang menggunakan pedang!")

# Membuat objek
hero1 = Mage("Eudora")
hero2 = Archer("Miya")
hero3 = Fighter("Zilong")

# Menggabungkan objek dalam satu list
daftar_hero = [hero1, hero2, hero3]

# Polymorphism
for pahlawan in daftar_hero:
    pahlawan.serang()

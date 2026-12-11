
class Hero:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

    def info(self):
        print(f"Hero: {self.name} | HP: {self.hp} | Power: {self.attack_power}")


# Membuat objek
hero1 = Hero("Layla", 100, 15)
hero2 = Hero("Zilong", 120, 20)

# Menampilkan informasi hero
hero1.info()
hero2.info()

# Analisis 1
hero1.hp = 500
print("HP Layla setelah diubah:", hero1.hp)

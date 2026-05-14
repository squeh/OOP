import random

class Monster:
    def __init__(self, name, hp, dmg):
        self.name = name
        self.hp = hp
        self.dmg = dmg

    def take_damage(self, damage):
        self.hp -= damage
        print(f"{self.name} получает {damage} урона. У него {self.hp} ХП.")

    def attack_hunter(self, hunter):
        hunter.hp -= self.dmg
        print(f"{self.name} атакует охотника на {self.dmg} урона. У него {self.hp} ХП.")

class Weapon:
    def __init__(self, name, dmg):
        self.name = name
        self.dmg = dmg

    def use(self, monster):
        monster.take_damage(self.dmg)

class Hunter:
    def __init__(self, name):
        self.__name = name
        self.__hp = 100
        self.__weapons = []

    def get_name(self):
        return self.__name

    def get_hp(self):
        return self.__hp

    def add_weapon(self, weapon):
        self.__weapons.append(weapon)

    def show_inventory(self):
        for i, t in enumerate(self.__weapons, 1):
            print(f"{i}. {t}")

    def attack(self, weapon_index, monster):
        self.__weapons[weapon_index].use(monster)

    def is_alive(self):
        if self.__hp >= 0:
            return True
        else:
            return False

class Zombie(Monster):
    def __init__(self):
        super().__init__("Зомби", 120, 10)

    def take_damage(self, damage):
        self.hp -= damage
        print(f"{self.name} теряет {damage} ХП. Сейчас у него {self.hp} ХП.")

class Vampire(Monster):
    def __init__(self):
        super().__init__("Дракула", 80, 15)

    def take_damage(self, damage):
        self.hp -= (damage - 5)
        print(f"{self.name} поглощает 5 урона! Получено {damage - 5} урона. Сейчас у него {self.hp} ХП.")

class Ghost(Monster):
    def __init__(self):
        super().__init__("Призрак", 60, 20)

    def take_damage(self, damage):
        if random.random() < 0.3:
            print(f"{self.name} уклонился!")
        else:
            self.hp -= damage
            print(f"{self.name} теряет {damage} ХП. Сейчас у него {self.hp} ХП.")

class Werewolf(Monster):
    def __init__(self):
        super().__init__("Оборотень", 100, 25)

    def take_damage(self, damage):
        self.hp -= damage
        print(f"{self.name} теряет {damage} ХП. Сейчас у него {self.hp} ХП.")
        if self.hp < 50:
            print(f"{self.name} трансфортируется!")

class SilverSword(Weapon):
    def __init__(self):
        super().__init__("Серебрянный меч", 30)

class HolyWater(Weapon):
    def __init__(self):
        super().__init__("Святая вода", 20)

class CrossbowBolt(Weapon):
    def __init__(self):
        super().__init__("Арбалет с болтом", 25)

z = Zombie()
z.take_damage(30)
# Зомби теряет конечность! Получено: 30. HP: 90

v = Vampire()
v.take_damage(30)
# Дракула поглощает 5 урона! Получено: 25. HP: 55

g = Ghost()
g.take_damage(30)

w = Werewolf()
w.take_damage(51)

weapons = [SilverSword(), HolyWater(), CrossbowBolt()]
zombie = Zombie()
for w in weapons:
    w.use(zombie)

h = Hunter("крут")
h.add_weapon(SilverSword())
h.add_weapon(HolyWater())
h.add_weapon(CrossbowBolt())
h.show_inventory()
h.attack(0, zombie)
h.attack(1, zombie)
h.attack(2, zombie)
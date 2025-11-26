class Character:
    def __init__(self, name):
        self.name = name
class HydroCharacter(Character):
    def __init__(self, name, hydro_power):
        super().__init__(name)
        self.hydro_power = hydro_power
    def display_power(self):
        print(f"{self.name} memiliki Hydro power level sebesar: {self.hydro_power}")
class PyroCharacter(Character):
    def __init__(self, name, pyro_power):
        super().__init__(name)
        self.pyro_power = pyro_power
    def display_power(self):
        print(f"{self.name} memiliki Pyro power level sebesar: {self.pyro_power}")

class Weapon:
    def __init__(self, tipe_serangan):
        self.tipe_serangan = tipe_serangan
class Sword(Weapon):
    def __init__ (self, tipe_serangan):
        super().__init__(tipe_serangan)
    def __str__(self):
        return "Sword dengan tipe serangan: " + self.tipe_serangan
class Claymore(Weapon):
    def __init__ (self, tipe_serangan):
        super().__init__(tipe_serangan)
    def __str__(self):
        return "Claymore dengan tipe serangan: " + self.tipe_serangan

hydro_char = HydroCharacter("Furina", 85)
hydro_char.display_power()
pyro_char = PyroCharacter("Arlecchino", 90)
pyro_char.display_power()
sword_weapon = Sword("Soloist Solicitation")
print(sword_weapon)
claymore_weapon = Claymore("Invitation to a Beheading")
print(claymore_weapon)
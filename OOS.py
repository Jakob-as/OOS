
class Gegner:
    def __init__ (self, name, hp):
        self.name = name
        self.hp = hp

    def vorstellen(self):
        print(f"Ich bin {self.name} und habe {self.hp} HP.")

    def schaden_nehmen(self, menge):
        self.hp = self.hp - menge
        if self.hp > 0:
            print(f"{self.name} hat {menge} Schaden genommen und jetzt noch {self.hp} HP.")
        else:
            print(f"{self.name} hat {menge} Schaden genommen und ist jetzt tot")


class Drache(Gegner):
    def feuer_speien(self, target, damage):
        print(f"{self.name} speit Feuer und macht {damage} Schaden")
        target.schaden_nehmen(damage)
    


goblin = Gegner("Goblin", 50)
drache = Drache("Drache", 300)
spieler = Gegner("Spieler", 80)

print(goblin.name)
print(goblin.hp)

print(drache.name)
print(drache.hp)


drache.feuer_speien(spieler, 100)

# You are building the core engine for a dungeon crawler game.
#  A hero explores a dungeon made up of rooms, picking up items and 
# fighting monsters along the way.

# Interfaces

# Define two abstract base classes:

# Interactable — enforces an interact(self, character) method.
from abc import ABC, abstractmethod
class Interactable(ABC):
    @abstractmethod
    def interact(self, character):
        pass
#  Items like Potion and Sword inherit from this.
# Fightable — enforces a take_hit(self, damage) method. 
class Fightable(ABC):
    @abstractmethod
    def take_hit(self, damage):
        pass
# Both Hero and Monster inherit from this. 
# The method should reduce health (not below 0) and
#  return True if still alive, False if dead.
# Items

# A Potion has a power value.
#  When it interacts with a character, 
# it increases the character’s health by power and
#  returns "Healed {power} HP".
class Potion(Interactable):
    def __init__(self, power_value):
        self.power_value = power_value
    def interact(self, character):
        character.health += self.power_value
        return f"Healed {self.power_value} HP"
    
# A Sword has a bonus value.
#  When it interacts with a character, 
# it increases the character’s attack by bonus and returns "Attack +{bonus}"
class Sword(Interactable):
    def __init__(self, bonus_val):
        self.bonus_val = bonus_val
    def interact(self, character):
        character.attack += self.bonus_val
        return f"Attack +{self.bonus_val}"

# .
# A Mimic also has an interact method — 
# but it is not part of the Interactable hierarchy.
#  It deals 15 damage to the character and returns "It's a Mimic! -15 HP".
#  It works purely through duck typing.
# Characters

class Mimic:
    def interact(self, character):
        character.health -= 15
        return "It's a Mimic -15 HP"
    

# A Monster has name, health, and attack.
class Monster(Fightable):
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack
# The method should reduce health (not below 0) and
#  return True if still alive, False if dead.
    def take_hit(self, damage):
        self.health = max(self.health - damage, 0)
        return self.health > 0
    

# A Hero has name, starts with health = 100, attack = 10, and an empty inventory.
class Hero(Fightable):
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.attack = 10
        self.inventory = []
    def pick_up(self, item):
        self.inventory.append(item)
    def take_hit(self, damage):
        self.health = max(self.health - damage, 0)
        return self.health > 0
    def fight(self, monster):
        while min(monster.health, self.health) != 0:
            monster.take_hit(self.attack)
            print(f"{self.name} hits {monster.name} for {self.attack} damage")
            self.take_hit(monster.attack)
            print(f"{monster.name} hits {self.name} for {monster.attack} damage")
        print()
#  The hero can pick_up items (storing them and calling interact) 
# and fight monsters. In combat, the hero and
#  monster alternate hits (hero first) until one dies.
#  Each hit prints who hits whom and for how much damage.
#  When one dies, print that they have been defeated.
# Dungeon

# A Room has a name, can hold items (place_item) and
#  optionally a monster (place_monster). It has an is_cleared method 
# that returns True if there are no items and no living monster.
# A Dungeon takes a list of rooms. 
# Its explore method moves the hero through each room:
#  print the room name, pick up all items (printing each result),
#  then fight the monster if present. If the hero dies, print "Game Over" and stop.
#  After all rooms, print "Dungeon cleared!".
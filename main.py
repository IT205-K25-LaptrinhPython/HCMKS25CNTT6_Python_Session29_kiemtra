from abc import ABC, abstractmethod

class BaseCharacter(ABC):
    def __init__(self,base_hp):
        self.__base_hp = base_hp
    
    @property
    def base_hp(self):
        return self.__base_hp

    def attack_enemy(self):
        pass

    def __add__(self, other):
        if isinstance(other,BaseCharacter):
            return self.base_hp + other.base_hp
        return 0

class Warrior(BaseCharacter):
    def __init__(self,base_hp,strength):
        super().__init__(base_hp)
        self.strength=strength

    def attack_enemy(self):
        return self.strength*2.5
    
class MagicalStance:
    def attack_enemy(self):
        return 150.0
    
class Spellblade(Warrior,MagicalStance):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp, strength)
    
    def attack_enemy(self):
        warrior_damage = Warrior.attack_enemy(self)
        magical_stance_damage = MagicalStance.attack_enemy(self)
        return warrior_damage+magical_stance_damage
    
class VolcanoZone:
    def activate_buff(self,character):
        print(f"Volcano buff cho {character}")
    
def apply_battleground_effect(environment, character):
    environment.activate_buff(character)

def main():
    current_hero = None
    while True:
        print("""
==== PRG GAME CORE MENU ====
1. Khởi tạo Ma kiếm sĩ Spellblade & Xem cấu trúc MRO
2. Ra lệnh tấn công & Kích hoạt chiến trường (Duck Typing)""")
         
        choice = input("Chọn chức năng (1-2): ")
        match choice:
            case "1":
                pass
            case "2":
                pass
            case _:
                print("Lựa chọn không hợp lệ")

import random

class Character:
    def __init__(self, hp: int, base_damage: int, parry_prob: float, crit_prob: float):
        self.hp = hp
        self.base_damage = base_damage
        self.parry_prob = parry_prob   # "defensa" (bloqueo)
        self.crit_prob = crit_prob     # prob. de crítico
        self.name = "default"

    @property
    def is_alive(self) -> bool:
        return self.hp > 0

    def set_name(self, name: str):
        self.name = name

    def __str__(self) -> str:
        return (f"{self.name} (HP={self.hp}, DMG={self.base_damage}, "
                f"parry={self.parry_prob:.0%}, crit={self.crit_prob:.0%})")

    def attack(self, other: "Character") -> int:
        # crítico = daño x2
        damage = self.base_damage * 2 if random.random() <= self.crit_prob else self.base_damage
        dealt = other.hurt(damage)
        return dealt

    def hurt(self, damage: int) -> int:
        # parry/bloqueo: si activa, daño recibido = 0
        damage_taken = 0 if random.random() <= self.parry_prob else int(damage)
        self.hp -= damage_taken
        return damage_taken
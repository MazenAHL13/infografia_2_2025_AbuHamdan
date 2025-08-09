from character import Character

# Plantillas por clase (hp, daño, defensa(parry), crítico)
# Basado en la pizarra: rogue ↑daño ↓def/HP; tank ↑def/HP; wizard ↑crit ↓def/HP; paladin ↑def/HP ↓daño/crit
CLASS_TEMPLATES = {
    "rogue":   (100, 10, 0.10, 0.40),
    "tank":    (500,  8, 0.35, 0.10),
    "wizard":  ( 90,  9, 0.05, 0.45),
    "paladin": (420,  7, 0.40, 0.05),
}

def make_character(kind: str, name: str) -> Character:
    kind = kind.lower()
    if kind not in CLASS_TEMPLATES:
        raise ValueError(f"Clase desconocida: {kind}")
    hp, dmg, parry, crit = CLASS_TEMPLATES[kind]
    c = Character(hp, dmg, parry, crit)
    c.set_name(name)
    return c
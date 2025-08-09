import random
from classes import CLASS_TEMPLATES, make_character

def ask_int(prompt: str, min_v: int, max_v: int) -> int:
    while True:
        try:
            v = int(input(prompt))
            if v < min_v or v > max_v:
                raise ValueError
            return v
        except ValueError:
            print(f"Ingresa un número entero entre {min_v} y {max_v}.")

def choose_from_list(prompt: str, options):
    while True:
        for idx, opt in enumerate(options, start=1):
            print(f"{idx}) {opt}")
        try:
            sel = int(input(prompt))
            if 1 <= sel <= len(options):
                return sel - 1
            else:
                raise ValueError
        except ValueError:
            print("Opción inválida.")

def show_status(players):
    vivos = [p for p in players if p.is_alive]
    muertos = [p for p in players if not p.is_alive]
    print("\n== ESTADO ==")
    for p in vivos:
        print(f"⚔️  {p.name:10}  HP: {max(p.hp,0)}")
    for p in muertos:
        print(f"☠️  {p.name:10}  HP: 0")
    print()

def main():
    print("=== Juego por turnos (2-4 jugadores) ===")
    n_players = ask_int("¿Cuántos jugadores? (2-4): ", 2, 4)
    n_turns   = ask_int("¿Número de turnos? (1-50): ", 1, 50)

    # Registro de jugadores
    kinds = list(CLASS_TEMPLATES.keys())
    players = []
    for i in range(n_players):
        print(f"\nJugador {i+1}:")
        kind_idx = choose_from_list("Elige clase: ",
                                    [f"{k} {CLASS_TEMPLATES[k]}" for k in kinds])
        kind = kinds[kind_idx]
        name = input("Nombre del personaje: ").strip() or f"Jugador{i+1}"
        players.append(make_character(kind, name))

    # Orden aleatorio de juego
    random.shuffle(players)
    print("\nOrden de juego aleatorio: " + " → ".join(p.name for p in players))

    # Bucle principal
    for t in range(1, n_turns + 1):
        print(f"\n===== TURNO {t} =====")
        for attacker in players:
            if not attacker.is_alive:
                continue
            vivos = [p for p in players if p.is_alive and p is not attacker]
            if not vivos:
                print(f"\n>>> {attacker.name} es el único en pie. ¡GANA!")
                return

            show_status(players)
            print(f"Le toca a {attacker.name}. ¿A quién atacar?")
            target_idx = choose_from_list("Elige objetivo: ", [p.name for p in vivos])
            target = vivos[target_idx]

            dealt = attacker.attack(target)
            if dealt == 0:
                print(f"{attacker.name} atacó a {target.name} pero fue bloqueado.")
            else:
                crit_msg = " (CRIT!)" if dealt >= attacker.base_damage * 2 else ""
                print(f"{attacker.name} golpea a {target.name} por {dealt} dmg{crit_msg}. "
                      f"HP de {target.name}: {max(target.hp,0)}")

        # ¿queda solo uno vivo?
        vivos_fin = [p for p in players if p.is_alive]
        if len(vivos_fin) <= 1:
            if vivos_fin:
                print(f"\n>>> {vivos_fin[0].name} es el único en pie. ¡GANA!")
            else:
                print("\n>>> Todos cayeron. Empate :(")
            return

    # Si se terminaron los turnos, gana el de mayor HP
    vivos = [p for p in players if p.is_alive]
    if not vivos:
        print("\n>>> Empate: todos fueron derrotados.")
        return
    max_hp = max(p.hp for p in vivos)
    ganadores = [p for p in vivos if p.hp == max_hp]
    if len(ganadores) == 1:
        print(f"\n>>> Fin de turnos. Gana {ganadores[0].name} con {ganadores[0].hp} HP restantes.")
    else:
        nombres = ", ".join(p.name for p in ganadores)
        print(f"\n>>> Fin de turnos. Empate entre: {nombres} ({max_hp} HP).")

if __name__ == "__main__":
    main()
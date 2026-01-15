class Jugador:
    def __init__(self, nombre, vida, ataque):
        self.nombre = nombre
        self.vida = vida
        self.vida_maxima = vida
        self.ataque = ataque
        self.pociones = 3

    def atacar(self, enemigo):
        enemigo.vida -= self.ataque
        print(f"{self.nombre} ataca y hace {self.ataque} de daño")

    def usar_pocion(self):
        if self.pociones <= 0:
            print("No te quedan pociones ❌")
            return

        if self.vida == self.vida_maxima:
            print("Tu vida ya está al máximo 💚")
            return

        self.vida += 20
        self.pociones -= 1

        if self.vida > self.vida_maxima:
            self.vida = self.vida_maxima

        print(f"{self.nombre} usa una poción 🧪")
        print(f"Vida: {self.vida} | Pociones restantes: {self.pociones}")


class Enemigo:
    def __init__(self, nombre, vida, ataque):
        self.nombre = nombre
        self.vida = vida
        self.ataque = ataque

    def atacar(self, jugador):
        jugador.vida -= self.ataque
        print(f"{self.nombre} ataca y hace {self.ataque} de daño")


# ------------------ PROGRAMA PRINCIPAL ------------------

jugador = Jugador("Héroe", 100, 20)
enemigo = Enemigo("Goblin", 60, 15)

print("⚔️ ¡Comienza el combate! ⚔️")

while jugador.vida > 0 and enemigo.vida > 0:

    print("\n¿Qué quieres hacer?")
    print("1. Atacar")
    print("2. Usar poción")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        jugador.atacar(enemigo)
    elif opcion == "2":
        jugador.usar_pocion()
    else:
        print("Opción inválida")
        continue

    if enemigo.vida <= 0:
        print("¡Has derrotado al enemigo! 🏆")
        break

    enemigo.atacar(jugador)

    if jugador.vida <= 0:
        print("Has sido derrotado 💀")
        break

    print("\nEstado actual:")
    print(f"Héroe → Vida: {jugador.vida} | Pociones: {jugador.pociones}")
    print(f"Goblin → Vida: {enemigo.vida}")

#!/usr/bin/env python3
"""Toque y Fama — juego de adivinanza de números en terminal."""

from __future__ import annotations

import getpass
import random
import sys
from itertools import permutations
from typing import NamedTuple, Optional

NUM_DIGITS = 5


class GuessResult(NamedTuple):
    toques: int
    famas: int


# ---------------------------------------------------------------------------
# Lógica central
# ---------------------------------------------------------------------------

def calculate_score(secret: str, guess: str) -> GuessResult:
    """Calcula toques y famas entre dos números de 5 dígitos sin repetir."""
    famas = sum(s == g for s, g in zip(secret, guess))
    common = len(set(secret) & set(guess))
    return GuessResult(toques=common - famas, famas=famas)


def validate_input(raw: str) -> Optional[str]:
    """Valida entrada: 5 dígitos, solo números, sin repetidos. Retorna limpio o None."""
    cleaned = raw.strip()
    if len(cleaned) != NUM_DIGITS:
        print(f"  Debe tener exactamente {NUM_DIGITS} dígitos.")
        return None
    if not cleaned.isdigit():
        print("  Solo se permiten dígitos (0-9).")
        return None
    if len(set(cleaned)) != NUM_DIGITS:
        print("  Los dígitos no se pueden repetir.")
        return None
    return cleaned


def generate_secret() -> str:
    """Genera un número secreto aleatorio de 5 dígitos sin repetir."""
    return "".join(str(d) for d in random.sample(range(10), NUM_DIGITS))


# ---------------------------------------------------------------------------
# IA
# ---------------------------------------------------------------------------

class ComputerPlayer:
    """Jugador computadora que filtra candidatos con cada pista."""

    def __init__(self) -> None:
        self.candidates: list[str] = [
            "".join(str(d) for d in p)
            for p in permutations(range(10), NUM_DIGITS)
        ]

    def make_guess(self) -> str:
        return random.choice(self.candidates)

    def receive_feedback(self, guess: str, result: GuessResult) -> None:
        self.candidates = [
            c for c in self.candidates
            if calculate_score(c, guess) == result
        ]


# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------

def print_header() -> None:
    print("\n" + "=" * 50)
    print("         TOQUE Y FAMA")
    print("=" * 50)
    print(f"""
Reglas:
  - Cada jugador elige un número de {NUM_DIGITS} dígitos (0-9, sin repetir).
  - Por turnos, intentan adivinar el número del otro.
  - Fama = dígito correcto en posición correcta.
  - Toque = dígito correcto en posición incorrecta.
  - ¡Gana quien adivine primero!
""")


def print_turn(player: str, guess: str, result: GuessResult) -> None:
    print(f"  {player} intenta: {guess}  →  {result.famas} Fama(s), {result.toques} Toque(s)")


def print_history(human_history: list, computer_history: list) -> None:
    print("\n" + "-" * 50)
    print("HISTORIAL DE LA PARTIDA")
    print("-" * 50)
    turns = max(len(human_history), len(computer_history))
    for i in range(turns):
        print(f"\n  Turno {i + 1}:")
        if i < len(human_history):
            g, r = human_history[i]
            print(f"    Tú       → {g}  ({r.famas}F, {r.toques}T)")
        if i < len(computer_history):
            g, r = computer_history[i]
            print(f"    Compu    → {g}  ({r.famas}F, {r.toques}T)")
    print()


def prompt_for_secret() -> str:
    """Pide al jugador su número secreto (entrada oculta)."""
    while True:
        try:
            raw = getpass.getpass(f"Ingresa tu número secreto de {NUM_DIGITS} dígitos (oculto): ")
        except EOFError:
            raise KeyboardInterrupt
        result = validate_input(raw)
        if result is not None:
            return result


def prompt_for_guess() -> str:
    """Pide al jugador su intento."""
    while True:
        try:
            raw = input("Tu intento: ")
        except EOFError:
            raise KeyboardInterrupt
        result = validate_input(raw)
        if result is not None:
            return result


# ---------------------------------------------------------------------------
# Game loop
# ---------------------------------------------------------------------------

def play_game() -> None:
    print_header()

    # Preparación
    computer_secret = generate_secret()
    computer = ComputerPlayer()

    print("La computadora ya eligió su número.\n")
    human_secret = prompt_for_secret()
    print("\n¡Que comience el juego!\n")

    human_history: list[tuple[str, GuessResult]] = []
    computer_history: list[tuple[str, GuessResult]] = []
    turn = 0

    while True:
        turn += 1
        print(f"\n--- Turno {turn} ---")

        # Turno del jugador
        guess = prompt_for_guess()
        result = calculate_score(computer_secret, guess)
        print_turn("Tú", guess, result)
        human_history.append((guess, result))

        if result.famas == NUM_DIGITS:
            print(f"\n¡GANASTE en {turn} turno(s)! El número era {computer_secret}.")
            break

        # Turno de la computadora
        comp_guess = computer.make_guess()
        comp_result = calculate_score(human_secret, comp_guess)
        computer.receive_feedback(comp_guess, comp_result)
        print_turn("Compu", comp_guess, comp_result)
        computer_history.append((comp_guess, comp_result))

        remaining = len(computer.candidates)
        print(f"  (La computadora tiene {remaining} candidato(s) restantes)")

        if comp_result.famas == NUM_DIGITS:
            print(f"\n¡La COMPUTADORA adivinó tu número ({human_secret}) en {turn} turno(s)!")
            print(f"El número de la computadora era: {computer_secret}")
            break

    print_history(human_history, computer_history)


def main() -> None:
    try:
        while True:
            play_game()
            again = input("¿Jugar de nuevo? (s/n): ").strip().lower()
            if again != "s":
                print("¡Hasta luego!")
                break
    except KeyboardInterrupt:
        print("\n\n¡Hasta luego!")
        sys.exit(0)


if __name__ == "__main__":
    main()

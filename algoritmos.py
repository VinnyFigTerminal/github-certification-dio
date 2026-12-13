"""Seis exercícios de Python com uma interface de terminal."""

import operator
import unicodedata
from math import isfinite
from statistics import mean


def concatenar(primeiro: str, segundo: str) -> str:
    return primeiro + segundo


def repetir(texto: str, vezes: int) -> str:
    if vezes < 0:
        raise ValueError("Use uma quantidade maior ou igual a zero.")
    return texto * vezes


def calcular(a: float, sinal: str, b: float) -> float:
    operacoes = {"+": operator.add, "-": operator.sub,
                 "*": operator.mul, "/": operator.truediv}
    if sinal not in operacoes:
        raise ValueError("Escolha +, -, * ou /.")
    if sinal == "/" and b == 0:
        raise ValueError("Não é possível dividir por zero.")
    return operacoes[sinal](a, b)


def paridade(numero: int) -> str:
    return "par" if numero % 2 == 0 else "ímpar"


def media(a: float, b: float, c: float) -> float:
    return mean((a, b, c))


def palindromo(texto: str) -> bool:
    letras = unicodedata.normalize("NFD", texto.casefold())
    limpo = "".join(c for c in letras if c.isalnum())
    if not limpo:
        raise ValueError("Informe ao menos uma letra ou um número.")
    return limpo == limpo[::-1]


def ler_numero(pergunta: str) -> float:
    try:
        valor = float(input(pergunta).replace(",", "."))
    except ValueError:
        raise ValueError("Informe um número como 7 ou 7,5.") from None
    if not isfinite(valor):
        raise ValueError("Informe um número finito.")
    return valor


def ler_inteiro(pergunta: str) -> int:
    try:
        return int(input(pergunta))
    except ValueError:
        raise ValueError("Informe um número inteiro.") from None


def executar(opcao: str):
    if opcao == "1":
        return concatenar(input("Primeiro texto: "), input("Segundo texto: "))
    if opcao == "2":
        return repetir(input("Texto: "), ler_inteiro("Repetições: "))
    if opcao == "3":
        return calcular(ler_numero("Primeiro número: "), input("Operação: ").strip(),
                        ler_numero("Segundo número: "))
    if opcao == "4":
        return paridade(ler_inteiro("Inteiro: "))
    if opcao == "5":
        notas = [ler_numero(f"Nota {i}: ") for i in range(1, 4)]
        return f"{media(*notas):.2f}".replace(".", ",")
    if opcao == "6":
        return "Sim" if palindromo(input("Palavra ou frase: ")) else "Não"
    raise ValueError("Escolha uma opção de 0 a 6.")


def main():
    while True:
        print("\n1 Concatenar   2 Repetir     3 Calculadora")
        print("4 Paridade     5 Média       6 Palíndromo   0 Sair")
        try:
            opcao = input("Opção: ").strip()
            if opcao == "0":
                return
            print("Resultado:", executar(opcao))
        except ValueError as erro:
            print(erro)
        except (EOFError, KeyboardInterrupt):
            print()
            return


if __name__ == "__main__":
    main()

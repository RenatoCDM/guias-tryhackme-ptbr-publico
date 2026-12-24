#!/usr/bin/env python3
"""Decodifica a mensagem de largura zero da sala The Impossible Challenge."""

import sys
from pathlib import Path


ALFABETO = {"\u200c": 0, "\u200d": 1, "\u202c": 2, "\ufeff": 3}


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(f"Uso: {sys.argv[0]} descricao.txt")

    texto = Path(sys.argv[1]).read_text(encoding="utf-8-sig")
    digitos = [ALFABETO[caractere] for caractere in texto if caractere in ALFABETO]
    if not digitos or len(digitos) % 8:
        raise SystemExit(
            f"Quantidade inválida de caracteres ocultos: {len(digitos)}; "
            "copie a descrição completa da sala."
        )

    mensagem = "".join(
        chr(sum(digito << (2 * (7 - posicao)) for posicao, digito in enumerate(digitos[inicio : inicio + 8])))
        for inicio in range(0, len(digitos), 8)
    )
    print(f"Caracteres ocultos: {len(digitos)}")
    print(mensagem)


if __name__ == "__main__":
    main()

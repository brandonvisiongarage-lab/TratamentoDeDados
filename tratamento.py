import re
from typing import Any

def somente_numeros (valor: Any) -> str:
    return re.sub(r"\D", "", str(valor or ""))

def padronizar_idade (valor: Any) -> int | None:
    numeros = somente_numeros(valor)

    if not numeros:
        return None

    idade = int (numeros)

    if not 0 <= idade <= 120:
        return None

    return idade

def padronizar_codigo_postal (valor : Any) -> str:
    numeros = somente_numeros (valor)

    if len(numeros) != 7:
        return ""

    return f"{numeros [:3]}-{numeros [3:]}"


def padronizar_telefone (valor : Any) -> str:
    numeros = somente_numeros(valor)

    if numeros.startswith("81") and len(numeros) in (11, 12):
        numeros = "0" + numeros[2:]

    if len(numeros) == 11:
        return f"{numeros[:3]}-{numeros[3:7]}-{numeros [7:]}"

    if len(numeros) == 10:
        return f"{somente_numeros[:4]}-{numeros[4:6]}-{numeros[6:]}"

    return ""


def extrair_numero_decimal(valor : Any) -> float | None:
    texto = str(valor or "").strip().replace(",", ".")
    resultado = re.search(r"\d+(?:\.\d+)?", texto)
    
    if not resultado:
        return None

    

    return float(resultado.group())


def padronizar_tempo_japao (valor : Any) -> str:
    numero = extrair_numero_decimal(valor)

    if numero is None or numero < 0:
        return " "

    if numero.is_integer():
        numero_formatado = str(int(numero))

    else: 
        numero_formatado = str(numero).replace (".", ",")
    
    unidade = "ano" if numero == 1 else "anos" 
    return f"{numero_formatado} {unidade}"


def padronizar_altura (valor : Any) -> str:
    altura = extrair_numero_decimal(valor)

    if altura is None or not 50 <= altura <= 250:
        return ""

    if altura.is_integer():
        return f"{round(altura)}cm"
    
    return f"{altura: .1f}cm"


def padronizar_peso(valor : Any) -> str:
    peso = extrair_numero_decimal(valor)

    if peso is None or not 1 <= peso <= 500:
        return ""

    return f"{round(peso)}kg"
#!/usr/bin/env python3
"""Compara pares de recorridos de UX sin mezclar tareas, perfiles o unidades."""

import argparse
import json
import re
import sys
import unicodedata
from decimal import Decimal, InvalidOperation
from pathlib import Path

METRICAS = {
    "acciones": "Acciones",
    "entradas": "Entradas manuales",
    "retrocesos": "Retrocesos",
    "errores": "Errores",
    "segundos": "Segundos",
}
ESTADOS = {"cumple", "falla", "pendiente"}


def objeto(pares):
    resultado = {}
    for clave, valor in pares:
        if clave in resultado:
            raise ValueError("Hay una clave JSON repetida.")
        resultado[clave] = valor
    return resultado


def texto(valor):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError("Se esperaba una etiqueta con texto.")
    if any(unicodedata.category(c) in {"Cc", "Cf", "Zl", "Zp", "Cs"} for c in valor):
        raise ValueError("Usa etiquetas de una línea sin caracteres de control.")
    # Los nombres son datos. Impide que alteren la estructura del informe Markdown.
    return re.sub(r"([\\`*_{}\[\]()<>#+.!|~&])", r"\\\1", valor.strip())


def validar_medicion(datos):
    if not isinstance(datos, dict) or type(datos.get("completada")) is not bool:
        raise ValueError("Cada medición necesita «completada» con true o false.")
    for clave, valor in datos.items():
        if clave == "completada":
            continue
        if clave not in METRICAS:
            raise ValueError("Métrica desconocida. Revisa la guía de comparación.")
        if type(valor) not in (int, Decimal) or not 0 <= valor <= 10**12:
            raise ValueError("Usa números finitos entre 0 y 10¹².")
        if clave != "segundos" and type(valor) is not int:
            raise ValueError("Los conteos deben ser enteros.")
        if clave == "segundos" and valor:
            _, cifras, exponente = Decimal(valor).as_tuple()
            if exponente < -3 and any(cifras[exponente + 3:]):
                raise ValueError("Usa como máximo milésimas de segundo.")


def numero(n):
    return format(Decimal(n).normalize(), "f").replace(".", ",") if n else "0"


def diferencia(antes, despues):
    cambio = Decimal(despues) - Decimal(antes)
    signo = "+" if cambio > 0 else ""
    absoluto = signo + numero(cambio)
    if not antes:
        return absoluto, "Sin base"
    porcentaje = cambio * 100 / Decimal(antes)
    if 0 < abs(porcentaje) < Decimal("0.1"):
        return absoluto, ("Sube" if cambio > 0 else "Baja") + " menos de 0,1 %"
    return absoluto, signo + numero(round(porcentaje, 1)) + " %"


def comparar(caso, indice, vistos):
    campos = {"tarea", "contexto", "antes", "despues", "controles"}
    if not isinstance(caso, dict) or set(caso) != campos:
        raise ValueError("Se requieren tarea, contexto, antes, despues y controles.")
    tarea, contexto = texto(caso["tarea"]), texto(caso["contexto"])
    clave = tarea.casefold(), contexto.casefold()
    if clave in vistos:
        raise ValueError("Par repetido. Distingue las repeticiones en el contexto.")
    vistos.add(clave)
    antes, despues = caso["antes"], caso["despues"]
    validar_medicion(antes)
    validar_medicion(despues)
    controles = caso["controles"]
    if not isinstance(controles, dict) or not controles:
        raise ValueError("Indica al menos una condición que deba mantenerse.")
    detalles = []
    nombres = set()
    for nombre, estado in controles.items():
        etiqueta = texto(nombre)
        if etiqueta.casefold() in nombres:
            raise ValueError("Hay nombres de control repetidos.")
        nombres.add(etiqueta.casefold())
        if not isinstance(estado, str) or estado not in ESTADOS:
            raise ValueError("Los controles admiten cumple, falla o pendiente.")
        detalles.append(f"- {etiqueta} — **{estado}**")

    motivos = []
    if not antes["completada"]:
        motivos.append("la tarea inicial quedó incompleta")
    if not despues["completada"]:
        motivos.append("la tarea revisada quedó incompleta")
    if "falla" in controles.values():
        motivos.append("falló un control")
    if "pendiente" in controles.values():
        motivos.append("quedan controles pendientes")
    if not set(METRICAS).intersection(antes, despues):
        motivos.append("faltan métricas comunes")
    estado = "Sin comparar — " + ", ".join(motivos) if motivos else "Comparable"
    lineas = [
        f"## {indice}. {tarea}", "", contexto, "", f"**{estado}**", "", *detalles, "",
        "| Indicador | Antes | Después | Cambio | Variación |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for campo, titulo in METRICAS.items():
        if campo not in antes and campo not in despues:
            continue
        a, d = antes.get(campo), despues.get(campo)
        previo = numero(a) if a is not None else "Sin medir"
        actual = numero(d) if d is not None else "Sin medir"
        delta, porcentaje = "—", "—"
        if not motivos and a is not None and d is not None:
            delta, porcentaje = diferencia(a, d)
        lineas.append(f"| {titulo} | {previo} | {actual} | {delta} | {porcentaje} |")
    return "\n".join(lineas), bool(motivos)


def informe(contenido):
    datos = json.loads(contenido, object_pairs_hook=objeto, parse_float=Decimal)
    if not isinstance(datos, list) or not datos:
        raise ValueError("Se esperaba una lista JSON con al menos un par de recorridos.")
    bloques = ["# Comparación de recorridos"]
    vistos = set()
    incompleto = False
    for indice, caso in enumerate(datos, start=1):
        try:
            bloque, bloqueado = comparar(caso, indice, vistos)
        except ValueError as error:
            raise ValueError(f"Caso {indice}. {error}") from error
        bloques.append(bloque)
        incompleto |= bloqueado
    bloques.append("Cambio = después − antes. La variación usa el valor inicial. "
                   "Una diferencia por sí sola no demuestra una mejora.")
    return "\n\n".join(bloques), int(incompleto)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", type=Path, help="Archivo JSON local con pares de mediciones")
    args = parser.parse_args()
    try:
        resultado, codigo = informe(args.archivo.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError):
        print("No se pudo leer el archivo local en UTF-8.", file=sys.stderr)
        return 2
    except json.JSONDecodeError as error:
        print(f"JSON inválido en la línea {error.lineno}, columna {error.colno}.", file=sys.stderr)
        return 2
    except (InvalidOperation, RecursionError):
        print("El archivo excede los límites de precisión o anidamiento.", file=sys.stderr)
        return 2
    except ValueError as error:
        print(f"Datos inválidos. {error}", file=sys.stderr)
        return 2
    print(resultado)
    return codigo


if __name__ == "__main__":
    sys.exit(main())

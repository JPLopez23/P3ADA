"""
Algoritmos de listas auto-organizadas.
"""

from typing import Iterable, List, Sequence, Tuple


def mtf_acceso(lista: List, solicitud) -> Tuple[int, List]:
    """Realiza un acceso MTF a `lista`. Devuelve (costo, lista_resultante).
    """
    nueva = list(lista)
    pos = nueva.index(solicitud) + 1  # 1-indexado
    costo = pos
    nueva.pop(pos - 1)
    nueva.insert(0, solicitud)
    return costo, nueva


def imtf_acceso(
    lista: List, solicitud, lookahead: Sequence
) -> Tuple[int, List, bool]:
    """Realiza un acceso IMTF.
    """
    nueva = list(lista)
    pos = nueva.index(solicitud) + 1
    costo = pos
    se_movio = pos > 1 and solicitud in lookahead
    if se_movio:
        nueva.pop(pos - 1)
        nueva.insert(0, solicitud)
    return costo, nueva, se_movio


def ejecutar_mtf(
    config: Iterable, secuencia: Sequence, verbose: bool = True, label: str = ""
) -> int:
    """Corre MTF completo sobre una secuencia. Imprime traza si verbose."""
    lista = list(config)
    total = 0
    if verbose:
        print(f"\n=== MTF {label} ===")
        print(f"Lista inicial: {lista}")
        print(f"Secuencia    : {list(secuencia)}")
        print(f"{'#':>3} {'sol':>4} {'pos':>4} {'costo':>6}  lista resultante")
    for idx, req in enumerate(secuencia, start=1):
        costo, lista = mtf_acceso(lista, req)
        total += costo
        if verbose:
            print(f"{idx:>3} {req:>4} {costo:>4} {costo:>6}  {lista}")
    if verbose:
        print(f"Costo total MTF: {total}")
    return total


def ejecutar_imtf(
    config: Iterable, secuencia: Sequence, verbose: bool = True, label: str = ""
) -> int:
    """Corre IMTF completo sobre una secuencia. Imprime traza si verbose."""
    lista = list(config)
    secuencia = list(secuencia)
    total = 0
    if verbose:
        print(f"\n=== IMTF {label} ===")
        print(f"Lista inicial: {lista}")
        print(f"Secuencia    : {secuencia}")
        print(
            f"{'#':>3} {'sol':>4} {'pos':>4} {'costo':>6} {'mov?':>5}"
            f"  lista resultante"
        )
    for idx, req in enumerate(secuencia, start=1):
        # posición previa para determinar el tamaño del look-ahead
        pos_prev = lista.index(req) + 1
        ventana = secuencia[idx : idx + (pos_prev - 1)]
        costo, lista, movido = imtf_acceso(lista, req, ventana)
        total += costo
        if verbose:
            print(
                f"{idx:>3} {req:>4} {pos_prev:>4} {costo:>6} {str(movido):>5}"
                f"  {lista}"
            )
    if verbose:
        print(f"Costo total IMTF: {total}")
    return total


def construir_mejor_caso(config: Sequence, n: int) -> List:
    """Genera la secuencia de `n` solicitudes que minimiza el costo MTF.

    El mínimo es n: basta repetir el primer elemento (siempre en posición 1).
    """
    return [config[0]] * n


def construir_peor_caso(config: Sequence, n: int) -> List:
    """Genera la secuencia de `n` solicitudes que maximiza el costo MTF.
    """
    lista = list(config)
    seq = []
    for _ in range(n):
        req = lista[-1]
        seq.append(req)
        lista.pop()
        lista.insert(0, req)
    return seq

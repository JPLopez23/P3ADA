"""
Ejecuta las 6 actividades del Proyecto 3 (MTF / IMTF).
Uso:   python actividades.py
"""

from algoritmos import (
    construir_mejor_caso,
    construir_peor_caso,
    ejecutar_imtf,
    ejecutar_mtf,
)


def main() -> None:
    config = [0, 1, 2, 3, 4]

    # Actividad 1
    seq1 = [0, 1, 2, 3, 4] * 4
    c1 = ejecutar_mtf(config, seq1, label="Actividad 1")

    # Actividad 2
    seq2 = [4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4]
    c2 = ejecutar_mtf(config, seq2, label="Actividad 2")

    # Actividades 3 y 4
    min_seq = construir_mejor_caso(config, 20)
    max_seq = construir_peor_caso(config, 20)
    print("\n=== Actividad 3 (mejor caso, 20 solicitudes) ===")
    print(f"Secuencia mínima: {min_seq}")
    c_min = ejecutar_mtf(config, min_seq, label="Actividad 3 - mejor caso")

    print("\n=== Actividad 4 (peor caso, 20 solicitudes) ===")
    print(f"Secuencia máxima: {max_seq}")
    c_max = ejecutar_mtf(config, max_seq, label="Actividad 4 - peor caso")

    # Actividad 5
    c5a = ejecutar_mtf(config, [2] * 20, label="Actividad 5 - 2s")
    c5b = ejecutar_mtf(config, [3] * 20, label="Actividad 5 - 3s")

    # Actividad 6
    ci_min = ejecutar_imtf(config, min_seq, label="Actividad 6 - mejor caso MTF")
    ci_max = ejecutar_imtf(config, max_seq, label="Actividad 6 - peor caso MTF")

    print("\n" + "=" * 60)
    print("RESUMEN DE COSTOS TOTALES")
    print("=" * 60)
    print(f"Actividad 1  (MTF)            : {c1}")
    print(f"Actividad 2  (MTF)            : {c2}")
    print(f"Actividad 3  (MTF, mejor)     : {c_min}   secuencia: {min_seq}")
    print(f"Actividad 4  (MTF, peor)      : {c_max}   secuencia: {max_seq}")
    print(f"Actividad 5a (MTF, todos 2)   : {c5a}")
    print(f"Actividad 5b (MTF, todos 3)   : {c5b}")
    print(f"Actividad 6  (IMTF mejor MTF) : {ci_min}")
    print(f"Actividad 6  (IMTF peor MTF)  : {ci_max}")


if __name__ == "__main__":
    main()

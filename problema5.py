# -*- coding: utf-8 -*-
"""
Problema 5 - Evaluación Final POA
Tema: Matriz de horas trabajadas, cálculo de total semanal y clasificación
"""

def calcular_total_y_clasificar(horas_diarias):
    total = sum(horas_diarias)
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar o inferior"
    return total, clasificacion

def main():
    recursos = [
        ["Ana",      8, 8, 8, 8, 8],
        ["Luis",     9, 9, 8, 9, 9],
        ["Marta",    7, 7, 7, 7, 7],
        ["Carlos",  10, 9, 10, 9, 10]
    ]

    print("=== INFORME DE HORAS SEMANALES ===\n")
    for recurso in recursos:
        nombre = recurso[0]
        horas_diarias = recurso[1:6]
        total, clasificacion = calcular_total_y_clasificar(horas_diarias)
        print(f"Recurso: {nombre}")
        print(f"  Total horas: {total}")
        print(f"  Clasificación: {clasificacion}\n")

if __name__ == "__main__":
    main()
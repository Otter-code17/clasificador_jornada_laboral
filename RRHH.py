# ==============================================================================
# Nombre del estudiante: Jonathan Jiménez Marin
# Grupo: 213022B_2204
# Programa: Ingeniería Multimedia
# Actividad: Fase 5 - Problema 5
# Código fuente: Autoría Propia
# ==============================================================================


Limite_jornada_estandar = 40

def main():
    matriz_horas = [
        ["Carlos Vizcaino", 8, 8, 8, 8, 8],     # Total: 40 -> Horario estándar
        ["Jose Bermudez", 9, 9, 8, 9, 8],        # Total: 43 -> Sobretiempo
        ["Andrés Vela", 7, 8, 7, 8, 6],       
        ["Sofía Guerrero", 5, 6, 5, 4, 6],
        ["Wendy Mendivelso", 7, 6, 5, 6, 7],
        ["Dayana Cely", 9, 10, 9, 10, 8],     
    ]

    generar_informe_semanal(matriz_horas)

def clasificacion_jornada(fila_recurso):
    total_horas = 0
    for i in range(1, len(fila_recurso)):
        total_horas += fila_recurso[i]

    if total_horas > Limite_jornada_estandar:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion

def generar_informe_semanal(matriz_recursos):

    print("=======================================================================================")
    print("=======================================================================================")
    print("|                    INFORME SEMANAL DE JORNADA LABORAL - RRHH                        |")
    print("=======================================================================================")

    for recurso in matriz_recursos:
        nombre = recurso[0]
        horas_totales, estado_jornada = clasificacion_jornada(recurso)
        print(
            f"| Recurso: {nombre:<18} | Total Horas: {horas_totales:<4} | "
            f"Clasificación: {estado_jornada:<18} |"
        )

    print("=======================================================================================")
    print("=======================================================================================")

if __name__ == "__main__":
    main()
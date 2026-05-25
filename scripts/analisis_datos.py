
import pandas as pd
import matplotlib.pyplot as plt
import os

def procesar_estadisticas_deportivas():
    print("Iniciando procesamiento analítico del Escenario D...")

    ruta_csv = os.path.join('datos', 'partidos.csv')
    if not os.path.exists(ruta_csv):
        print("Error: No se encontró el archivo partidos.csv")
        return

    df = pd.read_csv(ruta_csv)

    df['goles_totales'] = df['goles_local'] + df['goles_visitante']
    promedio_goles = df['goles_totales'].mean()
    print(f"-> Promedio de goles por partido en el torneo: {promedio_goles:.2f}")

    ganadores = []
    for idx, row in df.iterrows():
        if row['goles_local'] > row['goles_visitante']:
            ganadores.append(row['equipo_local'])
        elif row['goles_visitante'] > row['goles_local']:
            ganadores.append(row['equipo_visitante'])

    tabla_victorias = pd.Series(ganadores).value_counts()
    print("\n--- TABLA DE PARTIDOS GANADOS ---")
    print(tabla_victorias.to_string())

    plt.figure(figsize=(8, 4))
    tabla_victorias.plot(kind='bar', color=['blue', 'red', 'lightblue', 'green'])
    plt.title('Cantidad de Partidos Ganados por Equipo - UTN 2026')
    plt.xlabel('Equipos')
    plt.ylabel('Victorias')
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    ruta_grafico = os.path.join('resultados', 'grafico_resultados.png')
    plt.tight_layout()
    plt.savefig(ruta_grafico)
    plt.close()
    print(f"\nGráfico exportado de forma segura a: {ruta_grafico}")

procesar_estadisticas_deportivas()

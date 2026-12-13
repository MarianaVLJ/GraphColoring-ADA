from experimentos import ejecutar_experimentos
from graficas import generar_graficas


def main():
    print("=== GRUPO 6: COLOREO DE GRAFOS (BACKTRACKING VS WELSH-POWELL) ===")
    ruta_csv = ejecutar_experimentos(limite_segundos=5.0)
    generar_graficas(ruta_csv)
    print("\nListo. Revisa la carpeta 'resultados/' para ver el CSV y las 4 gráficas.")


if __name__ == "__main__":
    main()

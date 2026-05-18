import os
from procesador_dicom import ProcesadorDICOM

def main():

    ruta_base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    directorio_entrada = os.path.join(ruta_base, "data", "dicom")
    directorio_salida = os.path.join(ruta_base, "output")

    os.makedirs(directorio_entrada, exist_ok=True)
    os.makedirs(directorio_salida, exist_ok=True)

    print("Ruta de entrada: ", directorio_entrada)
    print("Ruta de salida: ", directorio_salida)

    procesador = ProcesadorDICOM(directorio_entrada, directorio_salida)
    procesador.leer_archivos_dicom()

    dataframe = procesador.guardar_csv()

    print("Procesamiento finalizado.")
    print(dataframe)

if __name__ == "__main__":
    main()
import os
import cv2
import pydicom
import numpy as np
import pandas as pd

class ProcesadorDICOM:
    def __init__(self, directorio_entrada, directorio_salida):
        self.directorio_entrada = directorio_entrada
        self.directorio_salida = directorio_salida
        self.datos = []

        self.dir_ecualizadas = os.path.join(directorio_salida, "imagenes_ecualizadas")
        self.dir_bordes = os.path.join(directorio_salida, "bordes_canny")

        os.makedirs(self.dir_ecualizadas, exist_ok=True)
        os.makedirs(self.dir_bordes, exist_ok=True)
    
    def leer_archivos_dicom(self):
        for archivo in os.listdir(self.directorio_entrada):
            ruta_archivo = os.path.join(self.directorio_entrada, archivo)

            if os.path.isfile(ruta_archivo):
                try:
                    dicom = pydicom.dcmread(ruta_archivo)
                    self.extraer_metadatos(dicom, archivo)
                except Exception as error:
                    print(f"[ERROR] {archivo}: {error}")
    
    def obtener_tag(self, dicom, tag, valor_defecto="No disponible"):
        return getattr(dicom, tag, valor_defecto)
    
    def extraer_metadatos(self, dicom, nombre_archivo):
        metadatos = {
            "Archivo": nombre_archivo,
            "PatientID": self.obtener_tag(dicom, "PatientID"),
            "PatientName": str(self.obtener_tag(dicom, "PatientName")),
            "StudyInstanceUID": self.obtener_tag(dicom, "StudyInstanceUID"),
            "StudyDescription": self.obtener_tag(dicom, "StudyDescription"),
            "StudyDate": self.obtener_tag(dicom, "StudyDate"),
            "Modality": self.obtener_tag(dicom, "Modality"),
            "Rows": self.obtener_tag(dicom, "Rows"),
            "Columns": self.obtener_tag(dicom, "Columns"),
            "IntensidadPromedio": "No aplica",
        }

        try:
            imagen = dicom.pixel_array
            metadatos["IntensidadPromedio"] = float(np.mean(imagen))
            self.procesar_imagen(imagen, nombre_archivo, metadatos["StudyInstanceUID"])
        except Exception:
            print(f"El archivo {nombre_archivo} no contiene imagen procesable.")

        self.datos.append(metadatos)
    
    def normalizar_imagen(self, imagen):
        imagen = imagen.astype(np.float32)
        imagen_normalizada = cv2.normalize(imagen, None, 0, 255, cv2.NORM_MINMAX)
        return imagen_normalizada.astype(np.uint8)

    def procesar_imagen(self, imagen, nombre_archivo, study_uid):
        imagen_normalizada = self.normalizar_imagen(imagen)

        imagen_ecualizada = cv2.equalizeHist(imagen_normalizada)

        #Umbrales elegidos: 50 y 150.add()
        #Son valores comunes para resaltar bordes sin generar demasiado ruido.
        bordes = cv2.Canny(imagen_ecualizada, 50, 150)

        identificador = str(study_uid).replace(".", "-")
        nombre_base = os.path.splitext(nombre_archivo)[0]

        archivo_ecualizado = f"{nombre_base}_{identificador}_ecualizada.png"
        archivos_bordes = f"{nombre_base}_{identificador}_bordes.png"

        cv2.imwrite(os.path.join(self.dir_ecualizadas, archivo_ecualizado), imagen_ecualizada)
        cv2.imwrite(os.path.join(self.dir_bordes, archivos_bordes), bordes)

    def crear_dataframe(self):
        return pd.DataFrame(self.datos)
    
    def guardar_csv(self):
        df = self.crear_dataframe()
        ruta_csv = os.path.join(self.directorio_salida, "metadatos.csv")
        df.to_csv(ruta_csv, index=False)
        return df
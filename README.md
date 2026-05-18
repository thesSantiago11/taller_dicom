# Taller 3 - Informática 2

## Introducción a la Informática Médica

## Integrantes

- Santiago Hincapie Giraldo
- Maria Jose Garcia Parra

---

# Descripción del Proyecto

Este proyecto desarrolla una aplicación en Python capaz de procesar archivos médicos en formato DICOM, extraer metadatos clínicos y aplicar técnicas básicas de procesamiento de imágenes médicas utilizando OpenCV.

El programa automatiza tareas comunes en informática médica relacionadas con sistemas PACS y manejo de imágenes diagnósticas.

---

# Objetivos

- Leer archivos DICOM automáticamente.
- Extraer metadatos médicos relevantes.
- Almacenar la información en un DataFrame de Pandas.
- Calcular intensidad promedio usando NumPy.
- Aplicar procesamiento de imágenes con OpenCV:
  - Normalización.
  - Ecualización de histograma.
  - Detección de bordes con Canny.
- Guardar imágenes procesadas en formato PNG.

---

# Tecnologías Utilizadas

- Python 3
- pydicom
- NumPy
- Pandas
- OpenCV

---

# Estructura del Proyecto

```txt
taller_dicom/
│
├── data/
│   └── dicom/
│
├── output/
│   ├── imagenes_ecualizadas/
│   ├── bordes_canny/
│   └── metadatos.csv
│
├── src/
│   ├── main.py
│   └── procesador_dicom.py
│
├── requirements.txt
└── README.md
```

---

# Instalación

## 1. Crear entorno virtual

### Windows

```bash
python -m venv venv
```

### Linux / Mac

```bash
python3 -m venv venv
```

---

## 2. Activar entorno virtual

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

# Dependencias

El archivo `requirements.txt` contiene:

```txt
pydicom
numpy
pandas
opencv-python
```

---

# Ejecución del Proyecto

Desde la raíz del proyecto ejecutar:

```bash
python src/main.py
```

---

# Flujo de Funcionamiento

1. El programa escanea el directorio `data/dicom`.
2. Identifica archivos DICOM válidos.
3. Extrae metadatos clínicos.
4. Calcula intensidad promedio con NumPy.
5. Procesa imágenes con OpenCV:
   - Normalización.
   - Ecualización.
   - Detección de bordes.
6. Guarda resultados en:
   - CSV.
   - PNG.

---

# Metadatos Extraídos

El programa extrae:

- PatientID
- PatientName
- StudyInstanceUID
- StudyDescription
- StudyDate
- Modality
- Rows
- Columns
- IntensidadPromedio

---

# Procesamiento de Imágenes con OpenCV

## 1. Normalización

Las imágenes DICOM suelen tener profundidades de 12 o 16 bits.  
Por esta razón se normalizan al rango `[0,255]` usando:

```python
cv2.normalize()
```

---

## 2. Ecualización del Histograma

Se utiliza:

```python
cv2.equalizeHist()
```

para mejorar el contraste y resaltar estructuras anatómicas importantes.

### Ventajas

- Mejora visibilidad.
- Resalta detalles anatómicos.
- Facilita preprocesamiento.

### Limitaciones

- Puede aumentar ruido.
- Puede alterar percepción clínica.
- No siempre mejora todas las imágenes médicas.

---

## 3. Detección de Bordes con Canny

Se utilizó:

```python
cv2.Canny(imagen, 50, 150)
```

### Justificación de Umbrales

Los valores `50` y `150` permiten detectar bordes relevantes sin introducir demasiado ruido, logrando un equilibrio adecuado para imágenes médicas de contraste moderado.

### Ventajas

- Resalta contornos anatómicos.
- Útil para segmentación.
- Ayuda en análisis estructural.

### Limitaciones

- Sensible al ruido.
- Puede generar falsos bordes.
- Requiere ajuste de umbrales.

---

# DICOM y HL7

## DICOM

DICOM (Digital Imaging and Communications in Medicine) es un estándar utilizado para almacenar, transmitir y visualizar imágenes médicas como:

- Radiografías
- Tomografías
- Resonancias magnéticas

Además de la imagen, DICOM almacena metadatos clínicos importantes.

---

## HL7

HL7 (Health Level Seven) es un estándar orientado al intercambio de información clínica y administrativa entre sistemas hospitalarios.

Ejemplos:

- Historias clínicas
- Resultados de laboratorio
- Órdenes médicas
- Información de pacientes

---

## Diferencias Conceptuales

| DICOM                              | HL7                                   |
| ---------------------------------- | ------------------------------------- |
| Maneja imágenes médicas            | Maneja mensajes clínicos              |
| Orientado a diagnóstico por imagen | Orientado a interoperabilidad clínica |
| Incluye PixelData                  | No maneja imágenes                    |
| Utilizado en PACS                  | Utilizado en HIS/EHR                  |

---

# Manejo de Errores

El programa utiliza bloques `try/except` para manejar:

- Archivos DICOM inválidos.
- Tags faltantes.
- Archivos sin `PixelData`.
- Imágenes no procesables.

Esto garantiza robustez durante la ejecución.

---

# Resultados Generados

El sistema genera:

## CSV de Metadatos

```txt
output/metadatos.csv
```

---

## Imágenes Ecualizadas

```txt
output/imagenes_ecualizadas/
```

---

## Bordes Detectados

```txt
output/bordes_canny/
```

---

# Ejemplo de Resultado

## Imagen Ecualizada

Agregar captura aquí:

```md
![Ecualizada](output/imagenes_ecualizadas/MR2_UNCR_1-3-6-1-4-1-5962-1-2-5-20040826185059-5457_ecualizada.png)
```

---

## Detección de Bordes

Agregar captura aquí:

```md
![Canny](output/bordes_canny/MR2_J2KR_1-3-6-1-4-1-5962-1-2-5-20040826185059-5457_bordes.png)
```

---

# Dificultades Encontradas

Durante el desarrollo se encontraron varios desafíos:

- Algunos archivos DICOM no contenían imágenes procesables.
- Algunos tags estaban ausentes debido al anonimizado.
- Diferentes profundidades de bits requerían normalización.
- Algunos archivos tenían formatos especiales incompatibles.

Estas situaciones fueron manejadas mediante validaciones y manejo de excepciones.

---

# Importancia de Python en Informática Médica

Python ofrece herramientas poderosas para el análisis de datos médicos gracias a librerías especializadas como:

- pydicom
- NumPy
- Pandas
- OpenCV

Estas herramientas permiten automatizar tareas clínicas, analizar imágenes diagnósticas y facilitar investigaciones biomédicas.

---

# Conclusiones

El proyecto permitió comprender:

- El funcionamiento básico del estándar DICOM.
- La importancia de la interoperabilidad médica.
- Técnicas básicas de procesamiento de imágenes médicas.
- El uso de herramientas de software libre aplicadas a bioingeniería.

Además, se evidenció cómo Python facilita el manejo eficiente de datos clínicos e imágenes médicas.

---

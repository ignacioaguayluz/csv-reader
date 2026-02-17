# 📄 Lectura de Archivos CSV en Python

Este proyecto implementa la lectura manual de un archivo CSV en Python
sin utilizar el módulo `csv` ni librerías externas.

## 🎯 Objetivo

Convertir un archivo CSV en una lista de diccionarios,
donde cada diccionario representa una fila del archivo.

## 🧠 Conceptos Practicados

- Manejo de archivos con `open()`
- Iteración eficiente línea por línea
- Manipulación de strings (`strip`, `split`)
- Uso de `zip()` para emparejar columnas y valores
- Validación de integridad de datos
- Manejo de excepciones (`ValueError`)
- Estructura profesional con `main()` y `if __name__ == "__main__"`

## 📌 Ejemplo

CSV:

producto,cantidad,precio  
A,10,50  

Salida:

```python
[
    {"producto": "A", "cantidad": "10", "precio": "50"}
]

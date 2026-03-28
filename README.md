# repo-guia-3 — Análisis y limpieza de datos deportivos

Este proyecto realiza un proceso completo de limpieza y análisis sobre un dataset de deportistas, generando archivos finales listos para usar en reportes.

## Estructura del repositorio

- `data/deportistas.csv`  
  Dataset original (sin limpiar).
- `src/limpieza.py`  
  Funciones para limpiar y estandarizar los datos.
- `src/analisis.py`  
  Funciones para resumir datos y obtener métricas de análisis.
- `notebooks/analisis.ipynb`  
  Notebook donde se ejecuta el flujo completo paso a paso.
- `outputs/deportistas_limpios.csv`  
  Dataset final limpio (generado por el notebook).
- `outputs/analisis_por_deporte.csv`  
  Promedio de rendimiento por deporte (generado por el notebook).

---

## Objetivo del proyecto

1. **Cargar** el dataset original `deportistas.csv`.
2. **Explorar** su estructura (columnas, tipos, nulos, duplicados).
3. **Limpiar y estandarizar** datos (texto y valores numéricos).
4. **Analizar** métricas generales y por deporte.
5. **Exportar resultados** en archivos `.csv` dentro de `outputs/`.

---

## Paso a paso de lo construido (lo que se efectuó)

### 1) Carga de datos
En el notebook `notebooks/analisis.ipynb` se carga el archivo:

- Se lee `../data/deportistas.csv`
- Se imprime la cantidad de registros y las columnas

Ejemplo de columnas encontradas:
- `nombre`, `deporte`, `edad`, `peso_kg`, `altura_cm`,
  `frecuencia_cardiaca_bpm`, `horas_entrenamiento_semana`,
  `rendimiento_score`, `posicion`

---

### 2) Exploración inicial (EDA básico)
Antes de limpiar:
- Se muestran las primeras filas (`head`)
- Se revisan tipos de datos (`dtypes`)
- Se cuentan valores nulos por columna (`isnull().sum()`)
- Se detectan duplicados (`duplicated().sum()`)

Esto permite identificar problemas como:
- Valores faltantes (NaN)
- Duplicados
- Inconsistencias en texto (por ejemplo deportes escritos de varias formas)
- Números guardados como texto (ej. `"56,5"`)

---

### 3) Limpieza de datos (`src/limpieza.py`)
Se implementó la función:

- `limpiar_deportistas(df)`

Acciones principales realizadas:

**a. Normalización de nombres de columnas**
- Se pasan a minúsculas y se reemplazan espacios por guiones bajos.

**b. Estandarización del campo `deporte`**
- Se limpian espacios y se convierten valores a un formato consistente mediante un mapeo.
  Ejemplos normalizados:
  - `fútbol`, `FUTBOL`, `futbol` → `Futbol`
  - `natación`, `NATACIÓN`, `natacion` → `Natacion`
  - `tennis` → `Tenis`, etc.

**c. Conversión de variables numéricas**
- Se convierten columnas como `edad`, `altura_cm`, `frecuencia_cardiaca_bpm`,
  `horas_entrenamiento_semana`, `rendimiento_score` a tipo numérico.
- Se corrigen decimales con coma en `peso_kg` y `horas_entrenamiento_semana` (ej. `56,5` → `56.5`).

**d. Eliminación de duplicados**
- Se eliminan registros repetidos (`drop_duplicates()`).

**e. Eliminación de outliers (IQR)**
- Para `peso_kg` y `horas_entrenamiento_semana` se aplica el método del rango intercuartílico (IQR)
  para filtrar valores atípicos.

**f. Imputación de valores faltantes**
- En columnas numéricas se reemplazan `NaN` con el **promedio** de la columna.
- En `posicion`, si existe, se llena con `"No especificada"`.

Resultado: un DataFrame limpio y consistente para análisis.

---

### 4) Análisis de datos (`src/analisis.py`)
Se implementaron tres funciones principales:

**a. `resumen_datos(df)`**
Devuelve un resumen con:
- Total de deportistas
- Promedio de rendimiento (`rendimiento_score`)
- Promedio de edad (`edad`)

**b. `promedio_por_deporte(df)`**
- Agrupa por `deporte` y calcula el **promedio de rendimiento** por cada deporte.
- Entrega una tabla con: `deporte` y `rendimiento_promedio`.

**c. `deportistas_destacados(df, umbral=7.0)`**
- Filtra deportistas con `rendimiento_score > umbral`.
- Por defecto, el umbral usado fue **7.0**.

---

### 5) Exportación de resultados
Al final del notebook se generan los archivos en `outputs/`:

- `outputs/deportistas_limpios.csv`  
  Dataset limpio final para uso posterior.
- `outputs/analisis_por_deporte.csv`  
  Tabla con promedio de rendimiento por deporte.

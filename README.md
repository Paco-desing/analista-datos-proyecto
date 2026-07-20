# Mi primer proyecto de Análisis de Datos

Este es tu proyecto de entrada al mundo del análisis de datos. No necesitás saber nada de antemano: acá vas a aprender haciendo, con un dataset de ejemplo (ventas de una tienda de ropa durante 2025) y un notebook que te explica cada paso.

## ¿Qué es exactamente un analista de datos?

Un analista de datos toma información cruda (ventas, usuarios, encuestas, lo que sea) y la convierte en respuestas útiles para tomar decisiones. El trabajo del día a día se parece a esto: cargar datos, limpiarlos (porque casi nunca vienen perfectos), analizarlos, hacer gráficos, y explicar qué significan los números en palabras simples.

Las herramientas que vas a usar en este proyecto son exactamente las que se usan en trabajos reales:

- **Python**: el lenguaje de programación más usado para análisis de datos.
- **pandas**: la librería que te deja trabajar con tablas de datos (como un Excel gigante y programable).
- **matplotlib / seaborn**: para hacer gráficos.
- **Jupyter Notebook**: el formato de archivo (.ipynb) que mezcla texto explicativo con código ejecutable. Es el estándar de la industria para explorar datos.
- **SQL** (próximo paso, no en este proyecto): el lenguaje para consultar bases de datos. Es imprescindible, pero primero conviene afianzar Python.

## Qué hay en esta carpeta

```
analista-datos-proyecto/
├── data/
│   └── ventas.csv          → el dataset (600+ filas de ventas simuladas, con errores reales a propósito)
├── analisis_ventas.ipynb    → el notebook guiado, paso a paso
├── requirements.txt         → lista de librerías necesarias
└── README.md                → este archivo
```

El dataset `ventas.csv` fue generado con datos simulados pero realistas: tiene productos, categorías, precios, regiones, canales de venta y fechas de todo 2025 — e incluye a propósito nulos, duplicados e inconsistencias de texto (ej. "CABA" vs "caba"), porque limpiar datos sucios es el 60-70% del trabajo real de un analista.

## Cómo instalar todo y abrir el proyecto en VS Code

### 1. Instalar Python
Si no lo tenés, descargalo de [python.org](https://www.python.org/downloads/) (versión 3.11 o superior). Durante la instalación en Windows, marcá la casilla "Add Python to PATH".

### 2. Instalar VS Code
Descargalo de [code.visualstudio.com](https://code.visualstudio.com/) si todavía no lo tenés.

### 3. Instalar las extensiones necesarias en VS Code
Abrí VS Code, andá al ícono de extensiones (el de los cuadraditos, en la barra izquierda) e instalá:
- **Python** (de Microsoft) — da soporte para correr código Python
- **Jupyter** (de Microsoft) — te permite abrir y ejecutar archivos `.ipynb` directamente en VS Code

### 4. Abrir esta carpeta en VS Code
`Archivo > Abrir Carpeta...` y seleccioná `analista-datos-proyecto`.

### 5. Crear un entorno virtual e instalar las librerías
Esto evita mezclar las librerías de este proyecto con otras cosas que tengas instaladas. Abrí una terminal dentro de VS Code (`Terminal > Nueva Terminal`) y corré:

```bash
python -m venv venv
```

Activalo:
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

Instalá las librerías:

```bash
pip install -r requirements.txt
```

### 6. Abrir el notebook
Hacé clic en `analisis_ventas.ipynb` dentro de VS Code. Arriba a la derecha, elegí el kernel (intérprete de Python) que corresponda al `venv` que creaste. Después andá ejecutando las celdas de a una con `Shift + Enter`, leyendo las explicaciones en el camino.

## Cómo seguir después de este proyecto

1. **Terminá de responder las conclusiones** que quedan al final del notebook — es la parte más importante y la que menos se practica.
2. **Reemplazá el dataset** por uno real de [Kaggle](https://www.kaggle.com/datasets) (elegí algo que te interese: fútbol, música, clima, lo que sea) y repetí el mismo proceso de punta a punta vos solo, sin la guía.
3. **Segui con SQL**: es la herramienta que te van a pedir en casi cualquier entrevista. Podés practicar consultas SQL sobre este mismo `ventas.csv` usando SQLite, que ya viene con Python.
4. **Sumá Excel/Google Sheets y Power BI o Tableau**: muchas empresas todavía usan estas herramientas en paralelo a Python, así que conviene tener nociones básicas.
5. **Subí el proyecto a GitHub**: es tu portfolio. Un reclutador de analista de datos junior espera ver justamente esto: un notebook bien documentado con conclusiones claras.

No hace falta que dediques años a esto. Con constancia (unas horas por semana), en 2-3 meses podés tener una base sólida de Python + pandas + SQL, que es lo mínimo que piden en la mayoría de las búsquedas junior.

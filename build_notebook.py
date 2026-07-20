import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

def md(text):
    cells.append(nbf.v4.new_markdown_cell(text))

def code(text):
    cells.append(nbf.v4.new_code_cell(text))

md("""# Mi primer análisis de datos 📊

Este notebook es tu primer proyecto como analista de datos. Vamos a analizar un dataset de **ventas de una tienda de ropa** durante el año 2025.

No necesitás saber nada de antemano. Cada celda tiene una explicación de **qué hacemos** y **por qué**. La idea es que lo ejecutes celda por celda (con `Shift + Enter`) y leas los comentarios.

## ¿Qué es un notebook?
Es un documento donde podés mezclar texto explicativo (como este) con código que se ejecuta y muestra resultados al instante (tablas, gráficos, números). Es la herramienta más usada por analistas de datos para explorar información.

## El proceso de un analista de datos (lo que vamos a hacer hoy)
1. **Cargar los datos** — traer la información a Python
2. **Explorar y limpiar** — encontrar errores, datos faltantes, duplicados
3. **Analizar** — calcular totales, promedios, tendencias
4. **Visualizar** — convertir números en gráficos que cuenten una historia
5. **Concluir** — responder preguntas de negocio concretas
""")

code("""# Paso 0: importar las herramientas que vamos a usar
# pandas: para trabajar con tablas de datos (como Excel pero mucho más potente)
# matplotlib/seaborn: para hacer gráficos

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# esto hace que los gráficos se vean mejor
sns.set_theme(style="whitegrid")
pd.set_option("display.max_columns", None)

print("Librerías cargadas correctamente ✅")
""")

md("""## Paso 1: Cargar los datos

Vamos a leer el archivo `data/ventas.csv`. Es un archivo CSV (valores separados por comas), el formato más común para compartir datos tabulares — es básicamente una versión simple de un Excel.
""")

code("""df = pd.read_csv("data/ventas.csv")

# .shape nos dice (filas, columnas)
print("Filas y columnas:", df.shape)

# .head() muestra las primeras 5 filas, para tener una primera vista
df.head()
""")

md("""## Paso 2: Explorar la estructura de los datos

Antes de analizar nada, necesitamos entender **qué tenemos**: qué columnas hay, qué tipo de dato es cada una, y si hay datos faltantes.
""")

code("""# .info() muestra el tipo de dato de cada columna y cuántos valores no nulos tiene
df.info()
""")

code("""# .isna().sum() cuenta cuántos valores faltantes (nulos) hay por columna
# Esto es CLAVE en el trabajo real: los datos casi nunca vienen perfectos
df.isna().sum()
""")

md("""**Qué encontramos:** las columnas `cantidad`, `precio_unitario` y `region` tienen algunos valores faltantes. Esto es normal en datos reales (errores de carga, sistemas que fallan, etc.) y es trabajo del analista decidir qué hacer con ellos.
""")

code("""# ¿Hay filas duplicadas? (la misma venta cargada dos veces por error, por ejemplo)
print("Filas duplicadas (sin contar id_venta):", df.drop(columns=["id_venta"]).duplicated().sum())
""")

md("""## Paso 3: Limpieza de datos

Vamos a resolver, uno por uno, los problemas que encontramos. Esta etapa suele ocupar el 60-70% del tiempo real de un analista de datos — por eso es tan importante practicarla.
""")

code("""# 3.1 Eliminar duplicados
antes = len(df)
df = df.drop_duplicates(subset=[c for c in df.columns if c != "id_venta"])
print(f"Filas eliminadas por duplicado: {antes - len(df)}")
""")

code("""# 3.2 Estandarizar texto: 'CABA', 'caba' y 'Tienda fisica', 'Tienda Fisica' deberían ser lo mismo
# .str.strip() saca espacios de más, .str.title() pone Mayúscula Inicial
df["region"] = df["region"].str.strip().str.title()
df["canal"] = df["canal"].str.strip().str.title()

# vemos los valores únicos para confirmar que quedó limpio
print(df["region"].unique())
print(df["canal"].unique())
""")

code("""# 3.3 Manejar valores faltantes
# Para 'region', al ser categórica, la marcamos como 'Desconocida' en vez de inventar un dato
df["region"] = df["region"].fillna("Desconocida")

# Para 'cantidad' y 'precio_unitario', al ser numéricas, usamos la MEDIANA del producto
# (mejor que el promedio porque no se distorsiona con valores extremos)
df["cantidad"] = df.groupby("producto")["cantidad"].transform(lambda x: x.fillna(x.median()))
df["precio_unitario"] = df.groupby("producto")["precio_unitario"].transform(lambda x: x.fillna(x.median()))

print("Nulos restantes:")
print(df.isna().sum())
""")

code("""# 3.4 Crear una columna nueva: el total vendido por cada operación (cantidad x precio)
df["total_venta"] = df["cantidad"] * df["precio_unitario"]

# 3.5 Convertir la fecha de texto a un tipo de dato 'fecha' real, para poder trabajar por mes/día
df["fecha"] = pd.to_datetime(df["fecha"])
df["mes"] = df["fecha"].dt.month

df.head()
""")

md("""## Paso 4: Análisis — responder preguntas de negocio

Ya tenemos datos limpios. Ahora hacemos lo que realmente le importa a una empresa: **responder preguntas concretas con evidencia**.
""")

md("### Pregunta 1: ¿Cuáles son los productos que más facturan?")

code("""ventas_por_producto = df.groupby("producto")["total_venta"].sum().sort_values(ascending=False)
ventas_por_producto
""")

code("""plt.figure(figsize=(8,5))
ventas_por_producto.plot(kind="bar", color="steelblue")
plt.title("Facturación total por producto (2025)")
plt.ylabel("Total vendido ($)")
plt.xlabel("Producto")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
""")

md("### Pregunta 2: ¿Hay estacionalidad? ¿Se vende distinto según el mes?")

code("""ventas_por_mes = df.groupby("mes")["total_venta"].sum()

plt.figure(figsize=(9,5))
ventas_por_mes.plot(kind="line", marker="o", color="darkorange")
plt.title("Facturación total por mes (2025)")
plt.ylabel("Total vendido ($)")
plt.xlabel("Mes")
plt.xticks(range(1,13))
plt.tight_layout()
plt.show()
""")

md("""**Tip de análisis:** en Argentina, mayo-agosto es invierno. Fijate si camperas y buzos venden más en esos meses (dato: en este dataset simulado, así lo diseñamos a propósito, para que practiques detectar el patrón vos mismo).
""")

md("### Pregunta 3: ¿Qué canal de venta funciona mejor, Online o Tienda Física?")

code("""ventas_por_canal = df.groupby("canal")["total_venta"].sum().sort_values(ascending=False)

plt.figure(figsize=(6,5))
ventas_por_canal.plot(kind="bar", color="seagreen")
plt.title("Facturación por canal de venta")
plt.ylabel("Total vendido ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
""")

md("### Pregunta 4: ¿Qué región compra más?")

code("""ventas_por_region = df.groupby("region")["total_venta"].sum().sort_values(ascending=False)
ventas_por_region
""")

md("""## Paso 5: Conclusiones

Esta es la parte que un analista de datos real le entrega a su jefe o cliente: no una tabla de números, sino **conclusiones accionables**, en lenguaje simple.

Completá vos mismo, mirando los resultados de arriba, estas 3 frases (así practicás a comunicar hallazgos, que es una habilidad tan importante como el código):

1. El producto que más factura es **______**, por lo tanto convendría **______**.
2. Se observa estacionalidad en **______**, por lo tanto convendría **______** (ej. reforzar stock en esos meses).
3. El canal / región con mejor desempeño es **______**, por lo tanto convendría **______**.
""")

md("""## Siguientes pasos para seguir practicando

- Agregá una pregunta propia (ej: "¿cuál es el ticket promedio por venta?") y respondela con código.
- Probá reemplazar `data/ventas.csv` por un dataset real descargado de [Kaggle](https://www.kaggle.com/datasets) y repetí este mismo proceso.
- Cuando te sientas cómodo con pandas, segui con SQL (podés practicar consultas sobre este mismo CSV usando SQLite).
""")

nb['cells'] = cells

with open("analisis_ventas.ipynb", "w") as f:
    nbf.write(nb, f)

print("Notebook creado.")

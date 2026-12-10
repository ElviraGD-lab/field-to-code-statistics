---
title: "Lección 3. Variables numéricas"
---

En la lección 2 averiguamos qué describe una fila de la tabla de árboles: un registro sobre un árbol de una parcela. Ahora miramos la tabla desde el otro lado, por columnas.

Cada columna es una propiedad anotada para cada fila: el diámetro, la altura, la especie. En estadística, una propiedad así se llama **variable**: su valor cambia de una fila a otra. En SIG la conocemos con otro nombre: un campo de la tabla de atributos, un **atributo**. Una celda es un **valor** de la variable en una fila.

¿Se puede calcular con cualquier variable? En la lección 2 vimos que pandas mostraba el código de especie como `72.0`, que a primera vista es un número normal. Pero restar una especie de otra no tiene ningún sentido. Así que unos números de la tabla son magnitudes de verdad, con las que se puede calcular, y otros solo están escritos con cifras. La pregunta de hoy: **¿cómo distinguirlos y qué se puede hacer con los números de verdad?** De la respuesta depende todo lo demás. Cualquier cálculo del libro (la media, la dispersión, la relación, el modelo) se hace solo con números de verdad.

## Pregunta e hipótesis

**Pregunta:** ¿qué columnas de la tabla de árboles son variables numéricas, con las que se puede calcular?

**Hipótesis:** las variables numéricas son las columnas en las que pandas guarda números.

Si la hipótesis es correcta, tienen que cumplirse dos cosas:

1. Cada columna en la que pandas guarda números es una variable numérica.
2. Con cualquiera de esas columnas, la aritmética da una respuesta con sentido. Por ejemplo, la diferencia entre los valores de dos árboles mide algo.

Lo comprobamos.

## Los datos y el archivo

La tabla es la misma que en la lección 2: `data/ifn4_asturias_trees.csv`, los árboles de la base abierta del IFN4 de Asturias. Trabajamos en un archivo nuevo, `ch03/03_numeric.py`. Cada paso se añade al final del archivo, y el archivo se ejecuta entero:

```bash
python ch03/03_numeric.py
```

Debajo de cada paso mostramos solo la parte nueva de la salida. El principio del archivo es la lectura de la tabla, como en la lección 2:

```python
# Lesson 3. Numeric variables
# Question: which columns of the tree table are real numbers we can calculate with,
# and what can we do with them?
# Run from the folder statistics-lessons:  python ch03/03_numeric.py

import pandas as pd

trees = pd.read_csv("data/ifn4_asturias_trees.csv")
```

## Paso 1. En qué columnas guarda pandas números

La primera consecuencia de la hipótesis habla de cómo guarda pandas las columnas. Así que lo primero es verlo.

```python
# Step 1. How pandas stores each column
print(trees.dtypes)
```

```text
plot_id             str
tree_number       int64
ifn3_tree         int64
ifn4_tree         int64
species_code    float64
diameter1_mm    float64
diameter2_mm    float64
height_m        float64
quality         float64
form            float64
dtype: object
```

**Qué dice el código**

**`trees.dtypes`**
«De la tabla `trees`, toma los tipos de almacenamiento de las columnas». Es una propiedad, sin paréntesis, como `shape` y `columns` en la lección 2. *dtype* viene de *data type*, «tipo de dato».

**En la salida** aparece, para cada columna, su tipo de almacenamiento. Hay tres:
- **`str`**: texto;
- **`int64`**: números enteros;
- **`float64`**: números que pueden tener parte decimal.

`64` es cuánta memoria se reserva para un número. Ahora no nos importa.

**Resultado parcial.** Solo `plot_id` se guarda como texto. Las otras nueve columnas pandas las guarda como números. Si la hipótesis es correcta, la tabla tiene nueve variables numéricas.

De paso, aquí está la respuesta a la pregunta de la lección 2: por qué el código de especie aparece como `72.0`. La columna `species_code` se guarda como `float64`, aunque los códigos son enteros. Tiene celdas vacías (las de los tocones), y en una columna normal de enteros (`int64`) no hay sitio para una celda vacía. Por eso, en cuanto aparece un vacío en una columna de enteros, pandas, al leer el archivo, guarda toda la columna como números decimales y escribe el vacío como `NaN`. Esto habla de cómo se guarda la columna, no de que el código se haya vuelto decimal.

## Paso 2. Una columna, una variable

Antes de comprobar la segunda consecuencia, miramos una variable entera, de arriba abajo.

```python
# Step 2. One column: one variable
print(trees["diameter1_mm"])
```

```text
0         254.0
1         109.0
2           NaN
3           NaN
4           NaN
          ...  
54102     172.0
54103     225.0
54104     297.0
54105     239.0
54106    1082.0
Name: diameter1_mm, Length: 54107, dtype: float64
```

**Qué dice el código**

**`trees["diameter1_mm"]`**
Los corchetes son «tomar una parte». En la lección 2 pusimos corchetes dobles con una lista de nombres y obtuvimos una tabla de varias columnas. Aquí los corchetes son simples, y dentro va un solo nombre de columna entre comillas. Obtenemos una columna, una variable. En pandas, una columna sola se llama **Series**, «serie de valores».

**En la salida**, a la izquierda está el número de la fila; a la derecha, el valor del diámetro en esa fila. pandas no ha escrito los 54 107 valores: ha mostrado los cinco primeros y los cinco últimos, y entre ellos ha puesto `...`. Abajo están el nombre de la columna, su longitud (`Length: 54107`, tantas como filas tiene la tabla) y el tipo de almacenamiento.

**Resultado parcial.** Una variable es una columna leída de arriba abajo: una propiedad recorrida por todas las filas. Los tocones (filas 2–4) no tienen valor: `NaN`.

## Paso 3. Dos árboles, uno al lado del otro

La segunda consecuencia de la hipótesis es que la aritmética tiene sentido con cualquier columna numérica. Para comprobarlo hacen falta dos árboles cuyos valores vamos a comparar. Tomamos la parcela `0446-A1` de la lección 2: en ella, el primer árbol y el último están vivos, y los dos se midieron.

```python
# Step 3. Two trees of plot 0446-A1 side by side
plot_0446 = trees.query("plot_id == '0446-A1'")
print(plot_0446.iloc[0])
print(plot_0446.iloc[6])
```

```text
plot_id         0446-A1
tree_number           1
ifn3_tree             1
ifn4_tree             1
species_code      255.0
diameter1_mm      565.0
diameter2_mm      570.0
height_m           21.0
quality             4.0
form                5.0
Name: 6990, dtype: object
plot_id         0446-A1
tree_number           7
ifn3_tree             5
ifn4_tree             6
species_code       54.0
diameter1_mm      613.0
diameter2_mm      596.0
height_m           19.5
quality             2.0
form                2.0
Name: 6996, dtype: object
```

**Qué dice el código**

**`trees.query("plot_id == '0446-A1'")`**
Selección de filas por una condición, como en la lección 2: quedarse con las filas de la parcela `0446-A1`.

**`plot_0446 = ...`**
Le ponemos nombre a la tabla de la parcela.

**`plot_0446.iloc[0]`** y **`plot_0446.iloc[6]`**
Filas por posición, contando desde cero, pero ahora en la tabla pequeña de la parcela. Tiene siete filas, posiciones de la 0 a la 6. Así que `0` es el primer árbol de la parcela y `6`, el último.

**`Name: 6990` y `Name: 6996` en la salida**
La fila conserva el número que tenía en la tabla grande. En cambio, `iloc` cuenta las posiciones en la tabla a la que se aplica. Por eso la posición 0 de la tabla de la parcela es la fila con el número 6990 de la tabla grande.

**Resultado parcial.** Tenemos delante dos árboles: el árbol 1 y el árbol 7 de una misma parcela. Los dos tienen rellenas las nueve columnas numéricas. Ya podemos compararlos.

## Paso 4. Una diferencia que significa algo y otra que no significa nada

Restamos los valores del segundo árbol de los del primero en dos columnas: el diámetro y el código de especie. Si la hipótesis es correcta, las dos diferencias miden algo.

```python
# Step 4. A difference that means something, and one that does not
print(plot_0446["diameter1_mm"].iloc[6] - plot_0446["diameter1_mm"].iloc[0])
print(plot_0446["species_code"].iloc[6] - plot_0446["species_code"].iloc[0])
```

```text
48.0
-201.0
```

**Qué dice el código**

**`plot_0446["diameter1_mm"]`**
De la tabla de la parcela tomamos una columna, el diámetro, como en el paso 2.

**`.iloc[6]`** y **`.iloc[0]`**
De esa columna tomamos el valor por posición: el último y el primer árbol de la parcela. `iloc` funciona igual que en una tabla: corchetes, y se cuenta desde cero.

**`-`**
Una resta normal.

**Resultado parcial.** Leemos las dos diferencias.

**48.0**: el diámetro del árbol 7 es 48 mm mayor que el del árbol 1: 613 − 565 = 48. Es una magnitud en milímetros; se puede medir sobre el tronco con una cinta.

**−201.0**: la diferencia de los códigos de especie, 54 − 255. ¿Qué es «menos 201 especies»? Nada. Los códigos 54 y 255 son nombres de especies escritos con cifras. La diferencia entre dos nombres no mide nada.

La segunda consecuencia no se ha cumplido, y con ella cae la hipótesis: **cómo guarda pandas una columna no dice nada de lo que significan sus números.** El almacenamiento es asunto del ordenador. El sentido es asunto de los datos, y lo averiguamos con la descripción de los datos y con una pregunta: *¿tiene sentido la diferencia entre dos valores, en unidades de medida?*

Recorremos con esta pregunta las nueve columnas «numéricas»:

| Columna | Diferencia entre dos valores | Qué es |
|---|---|---|
| `diameter1_mm`, `diameter2_mm` | sí: cuántos milímetros más grueso | variable numérica |
| `height_m` | sí: cuántos metros más alto | variable numérica |
| `tree_number` | no: «árbol 7 menos árbol 1» no es una magnitud | número, el nombre del árbol en la parcela |
| `ifn3_tree`, `ifn4_tree` | no: son números, y el 0 y el 888 son códigos especiales | números y códigos |
| `species_code` | no: −201 no significa nada | código de especie |
| `quality`, `form` | no: «clase 4 menos clase 2» no mide nada en unidades | códigos de clase |

De las nueve columnas que pandas guarda como números, solo tres son variables numéricas de verdad: los dos diámetros y la altura. Las otras seis son números de orden y códigos. Qué tipo de variables son y cómo tratarlas lo veremos en la lección siguiente. Ahora lo que importa es que no se puede calcular con ellas como si fueran magnitudes.

De aquí se entiende también lo que hemos hecho desde el principio: en el nombre de cada columna numérica de verdad va la unidad, `_mm`, `_m`. Una magnitud siempre tiene unidad de medida. Un código no la tiene.

## Paso 5. Qué se puede hacer con una variable numérica: cambiar de unidades

Ahora que sabemos qué columnas son magnitudes, vemos qué se puede hacer con ellas. Lo primero es algo imposible con un código: pasarlas a otras unidades. Los forestales suelen hablar del diámetro en centímetros. Pasamos los milímetros a centímetros.

```python
# Step 5. Change the unit: millimetres to centimetres, as a new column
trees["diameter1_cm"] = trees["diameter1_mm"] / 10
plot_0446 = trees.query("plot_id == '0446-A1'")
print(plot_0446[["plot_id", "tree_number", "diameter1_mm", "diameter1_cm"]])
```

```text
      plot_id  tree_number  diameter1_mm  diameter1_cm
6990  0446-A1            1         565.0          56.5
6991  0446-A1            2           NaN           NaN
6992  0446-A1            3         227.0          22.7
6993  0446-A1            4         369.0          36.9
6994  0446-A1            5         399.0          39.9
6995  0446-A1            6         315.0          31.5
6996  0446-A1            7         613.0          61.3
```

**Qué dice el código**

**`trees["diameter1_mm"] / 10`**
Tomamos la columna del diámetro y la dividimos entre 10. La división se aplica **a todos los valores de la columna a la vez**: los 54 107 números se dividen entre 10 en una sola línea, sin recorrerlos uno a uno. Una celda vacía `NaN` sigue vacía: «no lo sabemos» dividido entre 10 sigue siendo «no lo sabemos».

**`trees["diameter1_cm"] = ...`**
A la izquierda del `=` hay una columna que todavía no existe en la tabla. Esta expresión significa: crear en la tabla una columna nueva con ese nombre y poner en ella lo que hay a la derecha. El nombre lo inventamos nosotros, y en él ponemos ya la unidad (`_cm`).

**`plot_0446 = trees.query(...)`**
Volvemos a seleccionar la parcela. La tabla de la parcela del paso 3 se hizo antes de que existiera la columna nueva, y no la tiene. `query` da una tabla nueva a partir de lo que hay ahora en `trees`.

**`plot_0446[[...]]`**
Mostramos solo las columnas necesarias: corchetes dobles con una lista de nombres, como en la lección 2.

**Resultado parcial.** 565 mm se han convertido en 56,5 cm, y el tocón sigue vacío. Ahora la tabla tiene 11 columnas: las diez originales y la nuestra nueva. El archivo original del disco no ha cambiado: la columna nueva vive solo en la tabla `trees` en memoria, mientras se ejecuta el script.

## Paso 6. Qué se puede hacer con una variable numérica: encontrar los valores extremos

Lo segundo que se puede hacer con una magnitud: encontrar el valor más grande y el más pequeño. Con un código no tiene sentido: «la especie más grande» no significa nada. Con la altura es una primera mirada a cómo es el bosque en Asturias.

```python
# Step 6. The largest and the smallest height
print(trees["height_m"].max())
print(trees["height_m"].min())
```

```text
49.5
1.5
```

**Qué dice el código**

**`trees["height_m"]`**
Una columna: la altura.

**`.max()`** y **`.min()`**
Las acciones «encontrar el mayor» y «encontrar el menor». Los paréntesis están vacíos: aparte de la propia columna, la acción no necesita nada. Las celdas vacías pandas se las salta. Un vacío no es una altura, y no entra en la búsqueda del mayor.

**Resultado parcial.** El árbol medido más alto tiene 49,5 m y el más bajo, 1,5 m. Son valores extremos, no la altura «habitual». De la habitual hablaremos cuando lleguemos a la distribución. Si los propios valores extremos son verosímiles es una cuestión de comprobación de los datos; ya llegaremos a ella.

## Paso 7. Qué se puede hacer con una variable numérica: comparar con un umbral

Lo tercero que se puede hacer con una magnitud: compararla con un umbral, «más de 30 m», «menos de 10 cm de grosor». Comparar «mayor que, menor que» solo se puede donde los números miden algo. Contamos los árboles de más de 30 m.

```python
# Step 7. Comparing with a threshold: trees taller than 30 m
tall = trees.query("height_m > 30")
print(tall.shape)
```

```text
(863, 11)
```

**Qué dice el código**

**`"height_m > 30"`**
La condición para `query`. El signo `>` es «mayor que». Para «menor que» se escribe `<`. El número 30 va sin comillas.

**`tall = ...`**, **`tall.shape`**
Le ponemos nombre a lo seleccionado y miramos el tamaño. Es el mismo movimiento que en la lección 2: seleccionar y después mirar cuántas filas han pasado.

**Resultado parcial.** Hay 863 árboles de más de 30 m. En el tamaño hay 11 columnas: la columna nueva del paso 5 está en su sitio.

## Paso 8. Números que salen de contar

El diámetro y la altura se **miden**. Un valor medido puede ser cualquiera dentro de los límites del instrumento: una altura de 19,5 m, 19,52 m, 19,523 m; la precisión solo la limita el instrumento. Una variable así se llama **continua**.

Hay números de otro tipo, los que salen de **contar**: cuántos árboles hay en una parcela. Contamos los árboles medidos de la parcela `0446-A1`. En la lección 2 vimos que un tocón es una fila con `ifn4_tree` igual a 0, y vimos todas las filas de esta parcela: aparte de los tocones, no tiene otros códigos especiales. Así que aquí los árboles medidos son las filas donde ese número es mayor que cero. Para toda la tabla esta regla no basta: en esta columna hay también otros códigos especiales, por ejemplo 888, el árbol ha muerto. Los veremos en la lección siguiente.

```python
# Step 8. A count: how many trees were measured on plot 0446-A1
measured_0446 = plot_0446.query("ifn4_tree > 0")
print(measured_0446.shape)
```

```text
(6, 11)
```

**Qué dice el código**

**`plot_0446.query("ifn4_tree > 0")`**
Selección en la tabla de la parcela: el número en este inventario es mayor que cero, es decir, no es un tocón.

**`measured_0446.shape`**
El primer número es cuántas filas así hay.

**Resultado parcial.** En la parcela hay 6 árboles medidos, como contamos a mano en la lección 2. El número de árboles puede ser 5, 6 o 7, pero no 6,4. Entre dos valores vecinos no hay otros valores. Una variable así se llama **discreta**: sus valores salen de contar.

Fijémonos en de quién es esta propiedad. El diámetro es una propiedad del árbol, y está en cada fila de la tabla. «El número de árboles» es una propiedad de la parcela, no del árbol. En nuestra tabla no hay ninguna columna así: el valor lo hemos obtenido contando. En una tabla de parcelas, donde una fila es una parcela, sería una columna normal. Cada variable pertenece a su unidad de observación.

## Qué hemos encontrado

La hipótesis «una variable numérica es una columna donde se guardan números» no se ha confirmado. De las nueve columnas así, solo tres son magnitudes de verdad. Esto es lo que sabemos ahora.

Una **variable** es una propiedad anotada para cada fila; una columna de la tabla; en SIG, un atributo. Un **valor** es una celda.

Una **variable numérica** es aquella en la que la diferencia entre dos valores mide algo en unidades. Siempre tiene unidad de medida. Las variables numéricas son de dos tipos:
- **continuas**: salen de medir y pueden tomar cualquier valor dentro de la precisión del instrumento (diámetro, altura);
- **discretas**: salen de contar, solo enteros (número de árboles en una parcela).

**Qué se puede hacer con una variable numérica**: lo que no se puede hacer con un código: cambiar de unidades, sumar y restar, encontrar el mayor y el menor, comparar con un umbral.

**El tipo de almacenamiento de pandas no es el tipo de variable.** `int64` y `float64` dicen cómo guarda el ordenador los números, pero no qué significan. El número de árbol se guarda como un entero, pero es un nombre.

El cuadro completo de las variables, visto desde arriba:

```text
Variable
├── Numeric: the difference of two values means something, in units
│   ├── continuous — measured  (diameter, height)
│   └── discrete   — counted   (number of trees on a plot)
└── Categorical: values are names of groups, even when written as numbers
    (species code, quality class, tree number) — next lesson
```

## Cómo se hace con cualquier dato

Para cada columna de cualquier tabla, cuatro preguntas:

1. **¿De quién es esta propiedad?** De qué unidad de observación: un árbol, una parcela, un día, un concejo.
2. **¿Tiene sentido la diferencia entre dos valores, en unidades?** Sí: variable numérica. No: número de orden o código, aunque esté escrito con cifras.
3. **¿Se ha medido o se ha contado?** Medido: continua. Contado: discreta.
4. **¿En qué unidades?** Poner la unidad en el nombre de la columna (`_mm`, `_m`, `_cm`) y no mezclar unidades en un cálculo.

El tipo de almacenamiento en pandas (`dtypes`) lo miramos, pero no decidimos por él el tipo de variable.

## El archivo completo de la lección

```python
# Lesson 3. Numeric variables
# Question: which columns of the tree table are real numbers we can calculate with,
# and what can we do with them?
# Run from the folder statistics-lessons:  python ch03/03_numeric.py

import pandas as pd

trees = pd.read_csv("data/ifn4_asturias_trees.csv")

# Step 1. How pandas stores each column
print(trees.dtypes)

# Step 2. One column: one variable
print(trees["diameter1_mm"])

# Step 3. Two trees of plot 0446-A1 side by side
plot_0446 = trees.query("plot_id == '0446-A1'")
print(plot_0446.iloc[0])
print(plot_0446.iloc[6])

# Step 4. A difference that means something, and one that does not
print(plot_0446["diameter1_mm"].iloc[6] - plot_0446["diameter1_mm"].iloc[0])
print(plot_0446["species_code"].iloc[6] - plot_0446["species_code"].iloc[0])

# Step 5. Change the unit: millimetres to centimetres, as a new column
trees["diameter1_cm"] = trees["diameter1_mm"] / 10
plot_0446 = trees.query("plot_id == '0446-A1'")
print(plot_0446[["plot_id", "tree_number", "diameter1_mm", "diameter1_cm"]])

# Step 6. The largest and the smallest height
print(trees["height_m"].max())
print(trees["height_m"].min())

# Step 7. Comparing with a threshold: trees taller than 30 m
tall = trees.query("height_m > 30")
print(tall.shape)

# Step 8. A count: how many trees were measured on plot 0446-A1
measured_0446 = plot_0446.query("ifn4_tree > 0")
print(measured_0446.shape)
```

## Lo que ya sabemos escribir

| Queremos | Escribimos | Por qué así |
|---|---|---|
| ver los tipos de almacenamiento de las columnas | `name.dtypes` | propiedad, sin paréntesis |
| tomar una columna | `name["column"]` | `[ ]` simples y un nombre: una columna (Series) |
| tomar un valor de una columna por su posición | `name["column"].iloc[0]` | primero la columna, después la posición en ella; se cuenta desde cero |
| recalcular toda una columna | `name["column"] / 10` | la acción se aplica a todos los valores a la vez; `NaN` sigue siendo `NaN` |
| crear una columna nueva | `name["new_column"] = ...` | una columna que no existe, a la izquierda de `=`: crearla |
| el mayor y el menor | `name["column"].max()`, `.min()` | acciones; las celdas vacías se saltan |
| seleccionar por un umbral | `name.query("column > 30")`, `"column < 5"` | `>` es mayor que, `<` es menor que; el número, sin comillas |

## Comprobamos lo aprendido

1. pandas guarda la columna `tree_number` como `int64`, números enteros. ¿Por qué no es una variable numérica?

::::{dropdown} Respuesta
La diferencia entre dos números de árbol no mide nada: «árbol 7 menos árbol 1» no es una magnitud en ninguna unidad. El número es el nombre del árbol en la parcela, escrito con cifras. El tipo de almacenamiento solo dice cómo guarda el ordenador el valor, no qué significa.
::::

2. ¿Por qué pandas muestra el código de especie `72` como `72.0`?

::::{dropdown} Respuesta
En la columna `species_code` hay celdas vacías, las de los tocones. En una columna normal de enteros (`int64`) no hay sitio para una celda vacía; en una columna de números decimales (`float64`) se escribe como `NaN`. Por eso toda la columna se guarda como números decimales, y el código entero aparece con `.0`. El código en sí no se ha vuelto decimal.
::::

3. La superficie de una parcela del inventario y el número de árboles que hay en ella, ¿son variables continuas o discretas? ¿De quién son propiedad, del árbol o de la parcela?

::::{dropdown} Respuesta
La superficie se mide y puede ser cualquiera dentro de la precisión: es continua. El número de árboles se cuenta y solo es entero: es discreta. Las dos son propiedades de la parcela, no del árbol. En una tabla donde una fila es un árbol, no tienen sitio como columnas. Su sitio es una tabla donde una fila es una parcela.
::::

## Ejercicios

1. Creamos una columna con el segundo diámetro en centímetros y buscamos en ella el valor más grande. Antes de ejecutar, pensamos: ¿será verosímil lo que salga?

::::{dropdown} Solución
Dividimos toda la columna entre 10 y ponemos el resultado en una columna nueva con la unidad en el nombre. Después buscamos el mayor.

```python
trees["diameter2_cm"] = trees["diameter2_mm"] / 10
print(trees["diameter2_cm"].max())
```

```text
251.4
```

Un tronco de 2,5 m de grosor. En un árbol muy viejo puede darse, pero también puede ser un error de anotación. Con un solo número no se puede saber: estos valores hay que comprobarlos, y de eso nos ocuparemos cuando comprobemos los datos. Un hábito que conviene adquirir desde ya: al ver un valor extremo, preguntarse si es verosímil.
::::

2. ¿Cuántos árboles medidos hay en la parcela `0743-A1`? Primero recordamos, por la lección 2, cuántos tiene que haber; después lo comprobamos con código.

::::{dropdown} Solución
En la lección 2 analizamos esta parcela a mano: siete filas, dos tocones y cinco árboles medidos. Aparte de los tocones, tampoco tiene otros códigos especiales, así que lo comprobamos con el mismo movimiento que en el paso 8.

```python
plot_0743 = trees.query("plot_id == '0743-A1'")
measured_0743 = plot_0743.query("ifn4_tree > 0")
print(measured_0743.shape)
```

```text
(5, 11)
```

Cinco, como contamos a mano. Hay 11 columnas si antes se ha creado `diameter1_cm` en el paso 5.
::::

3. ¿Cuántos árboles miden menos de 5 m?

::::{dropdown} Solución
El umbral por el otro lado: el signo `<`.

```python
low = trees.query("height_m < 5")
print(low.shape)
```

```text
(689, 11)
```

Hay 689 árboles de menos de 5 m.
::::

## Fuentes

- Datos: Fuente: Ministerio para la Transición Ecológica y el Reto Demográfico (MITECO), Inventario Forestal Nacional (IFN4), base de datos de campo abierta de Asturias, tabla de árboles. Página de descarga de las bases del IFN4: https://www.miteco.gob.es/es/biodiversidad/temas/inventarios-nacionales/inventario-forestal-nacional/cuarto_inventario.html
- MITECO, «Cuarto Inventario Forestal Nacional: descripción de los códigos de la base de datos de campo»: diámetros en milímetros, altura en metros, códigos de número, especie, calidad y forma: https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/temas/inventarios-nacionales/ifn/ifn4/documentador_ifn4_campo_tcm30-536595.pdf
- Documentación de pandas: tipos de datos (`dtypes`), omisión de los valores vacíos en `max` y `min`.

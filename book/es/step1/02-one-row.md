---
title: "Lección 2. Qué significa una fila de una tabla"
---

Cualquier número que calculemos en este libro se calcula a partir de las filas de una tabla. Cuántos hay de algo es cuántas filas hay. La media es la suma de los valores de las filas dividida entre el número de filas. Una proporción es una parte de las filas respecto a todas. Por eso, mientras no sepamos qué describe una fila, no sabemos qué estamos calculando exactamente. El número puede salir exacto y, aun así, responder a otra pregunta.

En estadística, lo que describe una fila se llama **unidad de observación**. Hoy averiguamos cuál es en nuestra tabla de árboles del inventario forestal de Asturias. De paso montamos un método para averiguarlo en cualquier tabla.

## Pregunta e hipótesis

**Pregunta:** ¿qué describe una fila de la tabla de árboles?

**Hipótesis:** una fila es un árbol. Es lo primero que se nos ocurre: la tabla se llama «árboles» y tiene diámetros y alturas.

Una hipótesis no se puede comprobar solo con mirarla. Pero sí se puede comprobar lo que se deduce de ella. Si una fila es un árbol, tienen que cumplirse dos cosas:

1. **Cada árbol aparece en la tabla una sola vez.** Así que lo que identifica al árbol no debe repetirse.
2. **En cada fila están las medidas del árbol.** Si la fila es un árbol, tiene diámetro y altura.

Comprobamos las dos consecuencias con los datos. Si se cumplen las dos, la hipótesis es correcta. Si no, veremos dónde falla y cómo tiene que ser en realidad.

## Los datos

La tabla de árboles está hecha a partir de la base de datos de campo abierta del cuarto Inventario Forestal Nacional (IFN4) de Asturias. La base la publica MITECO. Hemos traducido al inglés los nombres de las columnas, hemos unido los tres códigos de la parcela en un solo número (por ejemplo, `0446-A1`) y hemos redondeado la altura a 0,1 m, como se mide en el campo. No hemos cambiado nada más. El script que lo hace está en el repositorio del libro.

El archivo está aquí: https://github.com/ElviraGD-lab/field-to-code-statistics/blob/main/data/ifn4_asturias_trees.csv; con el botón **Download raw file** lo descargamos y lo ponemos en la carpeta `statistics-lessons/data`.

Qué hay en las columnas, según la descripción de la base de MITECO:

| Columna | Qué contiene |
|---|---|
| `plot_id` | número de la parcela |
| `tree_number` | número del árbol en la parcela |
| `ifn3_tree` | número del árbol en el inventario anterior (IFN3, en Asturias de 1998); 0: el árbol es nuevo, la vez anterior no se midió |
| `ifn4_tree` | número del árbol en este inventario (IFN4, 2009–2010); 0: el árbol se midió en el IFN3, después se taló y la brigada solo encontró el tocón |
| `species_code` | especie, código de MITECO |
| `diameter1_mm`, `diameter2_mm` | diámetro del tronco a 1,3 m de altura, mm; dos medidas en ángulo recto |
| `height_m` | altura del árbol, m |
| `quality` | calidad del tronco, código de 1 a 6 |
| `form` | forma del tronco, código de 1 a 6 |

Trabajamos en el archivo `ch02/02_one_row.py` de la carpeta `statistics-lessons`. Cada trozo nuevo de código se añade al final del archivo, y el archivo se ejecuta entero:

```bash
python ch02/02_one_row.py
```

Python ejecuta el archivo de arriba abajo, así que la salida de los pasos anteriores se vuelve a escribir. Debajo de cada paso mostramos solo la parte nueva de la salida.

## Cómo se lee una línea de código

Antes de comprobar nada, vemos de qué se compone una línea de código. Los signos son pocos, y cada uno tiene un solo sentido.

**El signo `=`: nombrar.**
La expresión `name = something` significa: calcula lo que hay a la derecha y ponle al resultado la etiqueta `name`. No es la igualdad de las matemáticas. Nombramos el resultado para luego tomarlo por su nombre en lugar de volver a calcularlo.

**El punto `.`: «de esto, toma» o «con esto, haz».**
A la izquierda del punto está aquello de lo que tomamos. A la derecha, lo que tomamos. En la lección 1 escribimos `pd.__version__`: «de pandas, toma el número de versión».

**Los paréntesis `( )`: hacer una acción.**
Si después de un nombre hay paréntesis, se está haciendo algo. Dentro de los paréntesis va con qué hacerlo. Sin paréntesis no se hace nada: solo miramos lo que ya existe.

**Los corchetes `[ ]`: tomar una parte.**
Una fila de la tabla, columnas de la tabla, un elemento de una lista.

**Las comillas: texto.**
Todo lo que va entre comillas, Python lo toma literalmente, como texto: el nombre de un archivo, el nombre de una columna, el número de parcela `0446-A1`. Los números se escriben sin comillas.

## Paso 1. Cuántas filas tiene la tabla

Empezamos por el hecho más sencillo: cuántas filas tiene la tabla. Si la hipótesis es correcta, ese es el número de árboles.

```python
# Lesson 2. What one row of a table means
# Question: what does one row of the IFN4 tree table describe?
# Run from the folder statistics-lessons:  python ch02/02_one_row.py

import pandas as pd

# Step 1. Open the table and look at its size
trees = pd.read_csv("data/ifn4_asturias_trees.csv")
print(trees.shape)
```

```text
(54107, 10)
```

**Qué dice el código**

**`import pandas as pd`**
Cargamos pandas, el paquete para tablas. Python por sí mismo no sabe leer tablas. `as pd` le da al paquete un nombre corto, y a partir de aquí escribimos `pd` en lugar de `pandas`.

**`pd.read_csv(...)`**
«De pandas (`pd.`), toma la acción "leer CSV" (`read_csv`) y hazla (`( )`) con este archivo». Un CSV es un archivo de texto: cada línea del archivo es una fila de la tabla, los valores van separados por comas y la primera línea son los nombres de las columnas. pandas lee el archivo y monta con él una tabla en la memoria. Una tabla así, en pandas, se llama **DataFrame**.

**`"data/ifn4_asturias_trees.csv"`**
La ruta del archivo. Es texto, así que va entre comillas. La ruta parte de la carpeta desde la que ejecutamos el script: la carpeta `data` y, dentro, el archivo.

**`trees = ...`**
Le ponemos a la tabla leída el nombre `trees`. Sin nombre, la tabla se leería y se perdería: no habría por dónde llamarla.

**`trees.shape`**
«De la tabla `trees`, toma el tamaño». No hay paréntesis: la tabla ya tiene un tamaño, solo lo miramos. Esto que «ya existe» se llama **propiedad**. El tamaño son dos números: primero las filas, después las columnas.

**`print(...)`**
Escribe lo que va entre paréntesis. Sin `print`, Python calcularía el tamaño y no mostraría nada.

**Resultado parcial.** 54 107 filas y 10 columnas. Si la hipótesis es correcta, en la tabla hay 54 107 árboles. Nos quedamos con este número: después comprobaremos si tiene derecho a llamarse así.

## Paso 2. Qué información hay en una fila

Para entender qué describe una fila, hay que saber qué hay escrito en ella. Miramos los nombres de las columnas.

```python
# Step 2. The names of the columns
print(trees.columns)
```

```text
Index(['plot_id', 'tree_number', 'ifn3_tree', 'ifn4_tree', 'species_code',
       'diameter1_mm', 'diameter2_mm', 'height_m', 'quality', 'form'],
      dtype='str')
```

**Qué dice el código**

**`trees.columns`**
«De la tabla `trees`, toma los nombres de las columnas». También es una propiedad, sin paréntesis.

**En la salida** lo que importa son los nombres entre corchetes. `Index` y `dtype='str'` son marcas internas de pandas: «esto es una lista de nombres, y los nombres son texto».

**Resultado parcial.** Las columnas se dividen en tres grupos, y cada uno tiene su papel:
- **quién es**: `plot_id` y `tree_number`;
- **qué le pasó entre los inventarios**: `ifn3_tree` y `ifn4_tree`;
- **las medidas**: especie, diámetros, altura, calidad, forma.

Por la descripción de la base ya sabemos que en `ifn4_tree` existe el código 0, «tocón». Es una pista directa de que la segunda consecuencia de la hipótesis puede no cumplirse. Pero primero miramos una fila entera.

## Paso 3. Una fila entera

```python
# Step 3. One row as a whole
print(trees.iloc[0])
```

```text
plot_id         0002-A1
tree_number           1
ifn3_tree             0
ifn4_tree             1
species_code       72.0
diameter1_mm      254.0
diameter2_mm      212.0
height_m            9.0
quality             2.0
form                2.0
Name: 0, dtype: object
```

**Qué dice el código**

**`trees.iloc`**
«De la tabla, toma la fila por su posición (su número)». `iloc` viene de *index location*, «posición por número».

**`[0]`**
Corchetes: tomamos una parte de la tabla, no hacemos una acción. 0 es el número de la posición. Python cuenta las posiciones desde cero: la primera fila es la 0 y la segunda, la 1. Esta regla es la misma en todo Python, sin excepciones.

**En la salida** la fila aparece «de pie»: a la izquierda el nombre de la columna, a la derecha el valor. `Name: 0` es el número de la fila que hemos tomado.

**Resultado parcial.** La fila se lee como un registro de la libreta de campo: parcela `0002-A1`, árbol 1, en el inventario anterior no estaba (0), en este tiene el número 1; así que el árbol es nuevo. Diámetro de 254 y 212 mm, altura de 9 m. Parece un árbol, y de momento la hipótesis se sostiene. El código de especie aparece como `72.0`, con parte decimal, aunque el código es entero. Por qué pasa esto lo veremos cuando lleguemos a las categorías: ahora no afecta a nuestra pregunta.

## Paso 4. Comprobamos la primera consecuencia: ¿se repite el número de árbol?

Si una fila es un árbol, el número de árbol tiene que identificar un solo árbol y aparecer una sola vez. Lo comprobamos con el número 1: si la hipótesis es correcta, habrá una sola fila con el número 1.

```python
# Step 4. Test: if one row were one tree, tree number 1 would appear once
tree_1 = trees.query("tree_number == 1")
print(tree_1.shape)
```

```text
(2310, 10)
```

**Qué dice el código**

**`trees.query(...)`**
«Tabla `trees`, selecciona las filas que cumplan una condición». Los paréntesis son redondos: es una acción. El resultado es una tabla nueva solo con las filas que cumplen. La propia `trees` no cambia.

**`"tree_number == 1"`**
La condición se escribe como texto, porque pandas la lee por sí mismo y la comprueba en cada fila. Se lee como una frase: «el número de árbol es igual a 1». El nombre de la columna dentro de la condición va sin comillas: pandas reconoce sus columnas por sí mismo.

**`==`**
«¿Es igual a?». Un solo signo `=` ya está ocupado: significa «nombra». Por eso, para preguntar «¿es igual a?» se escriben dos signos.

**`1`**
Un número, así que va sin comillas.

**`tree_1 = ...`**
Le ponemos nombre a la tabla seleccionada.

**`tree_1.shape`**
El tamaño de lo seleccionado. El primer número es cuántas filas han cumplido la condición. El movimiento «seleccionar → mirar el tamaño» es la forma principal de contar algo en una tabla.

**Resultado parcial.** El número de árbol 1 aparece en 2310 filas, no en una. La primera consecuencia no se cumple: el número de árbol, por sí solo, no identifica un árbol. ¿Por qué? Cada parcela numera sus árboles desde el uno, igual que cada poligonal numera sus estaciones. «El árbol 1» sin la parcela es como «la estación 5» sin el nombre de la poligonal.

Así que hay que precisar la hipótesis: el árbol lo identifican **la parcela y el número juntos**. Esto también hay que comprobarlo.

## Paso 5. Comprobamos la precisión: ¿identifica el par «parcela + número» una sola fila?

Si el par «parcela + número» identifica un árbol, cada par aparece en la tabla una sola vez. ¿Cómo se comprueba? Tomamos de la tabla solo esas dos columnas y quitamos los pares repetidos. Si no había repeticiones, quedarán las mismas filas: 54 107. Si las había, quedarán menos.

```python
# Step 5. Test: does the pair plot + tree number appear only once?
pairs = trees[["plot_id", "tree_number"]].drop_duplicates()
print(pairs.shape)
```

```text
(54107, 2)
```

**Qué dice el código**

**`trees[[...]]`**
Los corchetes de fuera: «de la tabla `trees`, toma una parte».

**`["plot_id", "tree_number"]`**
Los corchetes de dentro son una **lista**: varios valores separados por comas. Aquí, una lista de nombres de columnas, cada nombre entre comillas, porque un nombre es texto. Junto con los corchetes de fuera: «toma de la tabla estas dos columnas».

**`.drop_duplicates()`**
La acción «quitar repeticiones»: si el mismo par de valores aparece varias veces, se queda una sola. Los paréntesis están vacíos: la acción no necesita nada más que la propia tabla. El punto del principio significa que la acción se aplica a lo que está a la izquierda: a la tabla de dos columnas.

**`pairs = ...`**
Le ponemos nombre al resultado: la tabla de pares sin repeticiones.

**Resultado parcial.** Después de quitar las repeticiones quedan 54 107 filas, las mismas que había. No hay pares repetidos: cada par «parcela + número» aparece exactamente una vez. La precisión se confirma.

Las columnas que juntas identifican una fila sin ambigüedad se llaman **clave** de la tabla. La clave de nuestra tabla es `plot_id` + `tree_number`.

## Paso 6. Comprobamos la segunda consecuencia: ¿hay un árbol medido en todas las filas?

La segunda consecuencia de la hipótesis: en cada fila están las medidas del árbol. Según la descripción de la base, en `ifn4_tree` existe el código 0, tocón. Si hay filas así, la consecuencia no se cumple. Las buscamos.

```python
# Step 6. Test: are there rows of trees cut after IFN3 (stumps)?
stumps = trees.query("ifn4_tree == 0")
print(stumps.shape)
```

```text
(2884, 10)
```

**Qué dice el código**

**`trees.query("ifn4_tree == 0")`**
La misma acción de selección que en el paso 4. La condición: «el número en este inventario es igual a 0». El cero es un número, así que va sin comillas. Si escribimos `'0'` entre comillas, pandas buscará el texto «0», y como en la columna hay números, no encontrará nada.

**`stumps = ...`**, **`stumps.shape`**
Le ponemos nombre a lo seleccionado y miramos cuántas filas han cumplido la condición.

**Resultado parcial.** Hay 2884 filas así. La segunda consecuencia no se cumple: no en todas las filas hay un árbol medido. Pero el número por sí solo no dice cómo es una fila así. Miramos una parcela donde la haya.

## Paso 7. Cómo es de cerca una fila de tocón

Tomamos la parcela `0446-A1`: tiene un tocón y es pequeña, se ve entera de una vez. Mostramos solo las columnas que necesitamos para la pregunta.

```python
# Step 7. What a stump row looks like: one plot that has one
plot_0446 = trees.query("plot_id == '0446-A1'")
print(plot_0446[["plot_id", "tree_number", "ifn3_tree", "ifn4_tree", "diameter1_mm", "height_m"]])
```

```text
      plot_id  tree_number  ifn3_tree  ifn4_tree  diameter1_mm  height_m
6990  0446-A1            1          1          1         565.0      21.0
6991  0446-A1            2          2          0           NaN       NaN
6992  0446-A1            3          0          2         227.0      11.2
6993  0446-A1            4          3          3         369.0      17.0
6994  0446-A1            5          0          4         399.0      14.8
6995  0446-A1            6          4          5         315.0      15.0
6996  0446-A1            7          5          6         613.0      19.5
```

**Qué dice el código**

**`"plot_id == '0446-A1'"`**
La condición: «el número de parcela es igual a `0446-A1`». El número de parcela es texto (tiene letras y un guion), así que va entre comillas. La condición entera ya va entre comillas dobles. Si dentro también hubiera dobles, Python creería que la condición termina antes de tiempo. Por eso, dentro van simples.

**`plot_0446[[...]]`**
De la tabla de la parcela tomamos solo las seis columnas necesarias: el mismo recurso con una lista de nombres que en el paso 5. Las diez columnas no cabrían en la pantalla, y pandas escondería una parte detrás de `...`.

**En la salida**, a la izquierda está el número de la fila en toda la tabla grande. **`NaN`** (*Not a Number*, «no es un número») es como pandas muestra una celda vacía.

**Resultado parcial.** Leemos la parcela fila a fila:
- **Los árboles 1, 4, 6 y 7** están en el inventario anterior y en este. Se midieron dos veces.
- **Los árboles 3 y 5** tienen 0 en el inventario anterior. Son árboles nuevos: en 1998 todavía no se medían.
- **El árbol 2** tiene 0 en este inventario, y el diámetro y la altura vacíos. Es un tocón: el árbol estaba en 1998 y después se taló.

Hay 7 filas y 6 árboles vivos medidos. Así es cada una de las 2884 filas de tocón: tiene lugar y número anterior, pero no medidas.

## Qué hemos encontrado

La hipótesis «una fila es un árbol» no se ha confirmado. Cada comprobación ha mostrado dónde exactamente falla.

1. El número de árbol se repite (paso 4), y el par «parcela + número» no (paso 5). Así que la fila la identifica un par de columnas: la clave de la tabla.
2. No en todas las filas hay un árbol medido (pasos 6–7): 2884 filas son tocones de árboles talados después del inventario anterior.

De aquí sale la respuesta a la pregunta de la lección. **La unidad de observación de esta tabla es el registro del IFN4 sobre un árbol de una parcela.** El registro se identifica con el par «parcela + número» y puede ser de tres tipos: árbol medido en los dos inventarios, árbol nuevo o tocón. En la base hay también otros códigos especiales (por ejemplo, 888: el árbol ha muerto). De ellos nos ocuparemos cuando comprobemos los datos.

Qué significa esto para los números que vamos a calcular:
- **54 107 es el número de registros, no de árboles.** Los árboles medidos en el IFN4 son, con seguridad, menos: incluso sin los demás códigos especiales, no más de 54 107 − 2884 = 51 223.
- Si contamos algo «por filas» sin tenerlo en cuenta, nos equivocaremos aunque cada cifra del cálculo sea correcta.

## Cómo se hace con cualquier dato

El mismo razonamiento sirve para cualquier tabla: llamadas al 112, focos de incendio, apoyos de una línea.

1. **Formular una hipótesis:** qué describe una fila.
2. **Deducir sus consecuencias:** qué tiene que cumplirse en los datos si la hipótesis es correcta.
3. **Encontrar la clave:** qué columnas juntas identifican la fila. La comprobación: quitar las repeticiones de esas columnas. Si el número de filas no cambia, es la clave.
4. **Encontrar las filas especiales:** leer la descripción de los datos, encontrar códigos como «0: tocón», seleccionar esas filas y mirarlas de cerca.
5. **Escribir la conclusión en una frase:** «una fila es…, la clave es…, las filas especiales son…». Con esta frase empieza cualquier trabajo con datos.

## El archivo completo de la lección

```python
# Lesson 2. What one row of a table means
# Question: what does one row of the IFN4 tree table describe?
# Run from the folder statistics-lessons:  python ch02/02_one_row.py

import pandas as pd

# Step 1. Open the table and look at its size
trees = pd.read_csv("data/ifn4_asturias_trees.csv")
print(trees.shape)

# Step 2. The names of the columns
print(trees.columns)

# Step 3. One row as a whole
print(trees.iloc[0])

# Step 4. Test: if one row were one tree, tree number 1 would appear once
tree_1 = trees.query("tree_number == 1")
print(tree_1.shape)

# Step 5. Test: does the pair plot + tree number appear only once?
pairs = trees[["plot_id", "tree_number"]].drop_duplicates()
print(pairs.shape)

# Step 6. Test: are there rows of trees cut after IFN3 (stumps)?
stumps = trees.query("ifn4_tree == 0")
print(stumps.shape)

# Step 7. What a stump row looks like: one plot that has one
plot_0446 = trees.query("plot_id == '0446-A1'")
print(plot_0446[["plot_id", "tree_number", "ifn3_tree", "ifn4_tree", "diameter1_mm", "height_m"]])
```

## Lo que ya sabemos escribir

| Queremos | Escribimos | Por qué así |
|---|---|---|
| leer una tabla y ponerle nombre | `name = pd.read_csv("folder/file.csv")` | de pandas, la acción «leer CSV», con este archivo; `=` es nombrar |
| saber el tamaño | `name.shape` | propiedad, sin paréntesis: miramos lo que ya existe |
| saber los nombres de las columnas | `name.columns` | propiedad, sin paréntesis |
| tomar una fila por su posición | `name.iloc[0]` | `[ ]` es tomar una parte; se cuenta desde cero |
| seleccionar filas por una condición | `new = name.query("column == value")` | acción; la condición es texto; `==` es «¿es igual a?»; un valor de texto, entre comillas simples |
| tomar las columnas necesarias | `name[["col_a", "col_b"]]` | los `[ ]` de fuera toman una parte; los de dentro son la lista de nombres |
| quitar repeticiones | `name.drop_duplicates()` | acción sin más indicaciones |
| contar las filas que cumplen una condición | seleccionar y después `.shape` | el primer número del tamaño es cuántas filas quedan |
| comprobar si algo es una clave | tomar las columnas, quitar repeticiones, comparar el número de filas | si no cambia, es una clave |

## Comprobamos lo aprendido

1. Para saber qué describe una fila, ¿por qué no hemos comprobado la hipótesis en sí, sino sus consecuencias?

::::{dropdown} Respuesta
La hipótesis «una fila es un árbol» no se puede ver directamente en los datos. Sus consecuencias, en cambio, sí se pueden comprobar: «el número no se repite», «en cada fila hay medidas». Si una consecuencia no se cumple, la hipótesis es falsa, y vemos dónde exactamente falla. Así, el paso 4 nos llevó a la clave y el paso 6, a los tocones.
::::

2. Después de `drop_duplicates()` sobre las columnas `plot_id` y `tree_number` quedaron 54 107 filas. ¿Qué habría pasado si hubieran quedado menos?

::::{dropdown} Respuesta
Que algunos pares «parcela + número» aparecen más de una vez. Entonces ese par no sería una clave: un mismo par identificaría varias filas. Habría que buscar qué columna falta para que la fila se identifique sin ambigüedad.
::::

3. Un compañero escribe en un informe: «En las parcelas del IFN4 en Asturias se han medido 54 107 árboles». ¿Qué está mal y qué debería escribir?

::::{dropdown} Respuesta
54 107 es el número de registros, no de árboles medidos: entre ellos hay 2884 tocones y otros registros especiales. Sería más honesto escribir: «la tabla tiene 54 107 registros de árboles; de ellos, 2884 son tocones de árboles talados después del IFN3». El número exacto de árboles medidos saldrá después de comprobar los demás códigos especiales.
::::

## Ejercicios

1. Comprobamos si el número de parcela, por sí solo y sin el número de árbol, puede ser la clave de la tabla. Primero pensamos qué respuesta esperamos y por qué; después lo comprobamos con código.

::::{dropdown} Solución
Esperamos que no: en una parcela hay muchos árboles, y el número de parcela se repite en cada una de sus filas. La comprobación es el mismo movimiento que en el paso 5: tomamos la columna, quitamos las repeticiones y comparamos el número de filas con 54 107.

```python
plots = trees[["plot_id"]].drop_duplicates()
print(plots.shape)
```

```text
(2310, 1)
```

Quedan 2310 filas en lugar de 54 107, así que el número de parcela se repite y no es una clave. De paso hemos sabido cuántas parcelas con registros de árboles hay en la tabla: 2310, exactamente tantas como filas con el número de árbol 1 en el paso 4. Cada parcela tiene su árbol 1.
::::

2. La parcela `0743-A1`. La analizamos igual que `0446-A1` en el paso 7: qué filas son árboles medidos dos veces, cuáles son árboles nuevos y cuáles son tocones. ¿Cuántos árboles vivos medidos hay en la parcela?

::::{dropdown} Solución
```python
plot_0743 = trees.query("plot_id == '0743-A1'")
print(plot_0743[["plot_id", "tree_number", "ifn3_tree", "ifn4_tree", "diameter1_mm", "height_m"]])
```

```text
       plot_id  tree_number  ifn3_tree  ifn4_tree  diameter1_mm  height_m
11832  0743-A1            1          1          0           NaN       NaN
11833  0743-A1            2          2          1         239.0      12.7
11834  0743-A1            3          3          2         237.0      12.5
11835  0743-A1            4          0          3         239.0      15.5
11836  0743-A1            5          0          4         394.0      16.5
11837  0743-A1            6          4          0           NaN       NaN
11838  0743-A1            7          5          5         635.0       8.9
```

- **Tocones** (0 en este inventario, sin medidas): los árboles 1 y 6.
- **Nuevos** (0 en el inventario anterior): los árboles 4 y 5.
- **Medidos dos veces**: los árboles 2, 3 y 7.

Hay 7 filas y 5 árboles vivos medidos.
::::

## Fuentes

- Datos: Fuente: Ministerio para la Transición Ecológica y el Reto Demográfico (MITECO), Inventario Forestal Nacional (IFN4), base de datos de campo abierta de Asturias, tabla de árboles. Página de descarga de las bases del IFN4: https://www.miteco.gob.es/es/biodiversidad/temas/inventarios-nacionales/inventario-forestal-nacional/cuarto_inventario.html
- MITECO, «Cuarto Inventario Forestal Nacional: descripción de los códigos de la base de datos de campo»: significado de los números de árbol en el IFN3 y el IFN4, unidades del diámetro y la altura, códigos de calidad y forma (anexo 39: números de árbol): https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/temas/inventarios-nacionales/ifn/ifn4/documentador_ifn4_campo_tcm30-536595.pdf
- MITECO, «Cuarto Inventario Forestal Nacional: Principado de Asturias»: años del trabajo de campo, IFN3 en 1998 e IFN4 de octubre de 2009 a abril de 2010: https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/temas/inventarios-nacionales/asturias_tcm30-531782.pdf

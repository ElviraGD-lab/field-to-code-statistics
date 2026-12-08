---
title: "Lección 1. El puesto de trabajo"
---

Un topógrafo no sale al campo con un nivel sin comprobar. Primero la comprobación: se pone el instrumento sobre un punto de cota conocida y se mira si da lo que tiene que dar. Solo después empiezan las medidas.

Nuestro instrumento en este libro es el ordenador: Python y un conjunto de paquetes para estadística. La pregunta del libro, si podemos fiarnos de un número, empieza aquí mismo. Si acabamos con versiones distintas de los paquetes, el mismo código puede dar números distintos, y no sabremos por qué. Por eso hoy montamos el puesto de trabajo una sola vez y bien, y después lo comprobamos como un instrumento: si da la respuesta que ya conocemos de antemano.

## De qué consta el puesto de trabajo

Necesitamos tres cosas, y cada una tiene su papel.

**Miniforge** instala Python y los paquetes. Lo que mejor sabe hacer es mantener **entornos** separados. Un entorno es una caja aparte con su propia versión de Python y su propio conjunto de paquetes. Instalemos lo que instalemos para otros trabajos, la caja del libro queda intacta.

**El entorno del libro** se llama `field-to-code-statistics`. Su contenido está escrito en el archivo `environment.yml`: Python 3.12 y todos los paquetes que harán falta hasta el final del libro. Se instala una sola vez.

**VS Code** es el editor en el que escribimos el código y lo ejecutamos.

## Paso 1. Instalamos Miniforge

En la página https://conda-forge.org/download/ están los instaladores: para Mac con procesador Apple Silicon e Intel, para Linux y para Windows.

**macOS y Linux.** Descargamos el instalador para nuestro ordenador, abrimos Terminal en la carpeta de descargas y lo ejecutamos:

```bash
bash Miniforge3-$(uname)-$(uname -m).sh
```

A las preguntas del instalador respondemos `yes`. Después cerramos Terminal y lo volvemos a abrir.

**Windows.** Descargamos el archivo `.exe` y lo ejecutamos como cualquier programa. Todos los comandos siguientes los escribimos en el programa **Miniforge Prompt**, del menú Start.

Comprobamos que conda está en su sitio:

```bash
conda --version
```

Si el comando ha escrito un número de versión, Miniforge está instalado.

## Paso 2. Creamos el entorno del libro

Primero creamos la carpeta donde vivirán todas nuestras lecciones: `statistics-lessons`, dentro de la carpeta `projects` de la carpeta personal. Dentro de ella, dos más: `data` para los datos y `ch01` para el código de esta lección. Las carpetas se crean como siempre, en Finder o en File Explorer.

Después descargamos el archivo del entorno. Abrimos https://github.com/ElviraGD-lab/field-to-code-statistics/blob/main/environment.yml, pulsamos a la derecha el botón **Download raw file** y ponemos el archivo en `statistics-lessons`.

En el terminal, entramos en esa carpeta.

macOS y Linux:

```bash
cd ~/projects/statistics-lessons
```

Windows (Miniforge Prompt):

```bat
cd %USERPROFILE%\projects\statistics-lessons
```

Creamos el entorno a partir del archivo:

```bash
conda env create -f environment.yml
```

Tardará unos minutos: conda descarga unas cuantas decenas de paquetes y comprueba que encajan entre sí.

Activamos el entorno:

```bash
conda activate field-to-code-statistics
```

Al principio de la línea del terminal aparece `(field-to-code-statistics)`. Es la señal de que estamos dentro de la caja del libro.

## Paso 3. Instalamos VS Code

Descargamos VS Code de https://code.visualstudio.com y lo instalamos. Dentro, abrimos a la izquierda **Extensions**, buscamos **Python** de Microsoft y pulsamos **Install**.

Ahora conectamos VS Code con nuestra caja:

1. **File → Open Folder…** → la carpeta `statistics-lessons`.
2. **View → Command Palette…** → escribimos **Python: Select Interpreter** → elegimos la línea con `field-to-code-statistics`.
3. **Terminal → New Terminal.** Al principio de la línea tiene que aparecer `(field-to-code-statistics)`.

Con estas tres acciones empezamos cada lección, hasta que se conviertan en costumbre. Si nos saltamos la segunda, VS Code tomará algún otro Python, y el código del libro no encontrará sus paquetes.

## Paso 4. La comprobación

En la carpeta `ch01` creamos el archivo `01_workplace.py`. Lo montamos en dos partes. Después de cada parte ejecutamos el archivo y miramos qué ha escrito.

### Parte 1. ¿Es este el instrumento?

La primera pregunta de la comprobación: ¿funcionan el Python y los paquetes que hemos instalado? Escribimos:

```python
# Lesson 1. The workplace
# Check the tool before we measure: is this the book environment,
# and does it give an answer we already know?
# Run from the folder statistics-lessons:  python ch01/01_workplace.py

# Step 1. Which Python and which pandas are we using?
import sys
import pandas as pd

print("Python:", sys.version.split()[0])
print("pandas:", pd.__version__)
```

Vamos línea por línea:

- **Las líneas que empiezan por `#`** son comentarios. Python se las salta; son para nosotros.
- **`import sys`** carga una herramienta que sabe qué Python está funcionando ahora.
- **`import pandas as pd`** carga pandas, el paquete principal para tablas, con el que trabajaremos todo el libro. Para abreviar lo llamamos `pd`, como es costumbre.
- **`print(...)`** escribe lo que va entre paréntesis. El texto entre comillas se escribe tal cual, y lo que va después de la coma, como valor.
- **`sys.version.split()[0]`** es el número de versión de Python. La cadena completa de la versión es larga, y esta expresión deja solo el número. Cómo lo hace no nos importa ahora: en esta lección solo necesitamos el número.
- **`pd.__version__`** es el número de versión de pandas. El punto después de `pd` significa: «de pandas, toma…».

Lo ejecutamos en el terminal de VS Code:

```bash
python ch01/01_workplace.py
```

En nuestro Mac, la salida es esta:

```text
Python: 3.12.16
pandas: 3.1.1
```

**Qué vemos.** Python empieza por `3.12`, justo lo que está escrito en el archivo del entorno. Así que funciona el Python de la caja del libro. pandas se ha cargado sin errores, así que los paquetes están en su sitio. Las últimas cifras de los números pueden ser más nuevas: conda instala las versiones recientes. Es normal.

### Parte 2. Una respuesta conocida

La segunda pregunta de la comprobación: ¿da el instrumento una respuesta que ya conocemos de antemano? Como el nivel sobre un punto de cota conocida. Tomamos las alturas de tres árboles, 18, 21 y 24 m, y las sumamos. A mano: 18 + 21 + 24 = 63.

Añadimos al final del archivo:

```python
# Step 2. A known answer: three tree heights in metres added together
print("Sum of heights, m:", 18.0 + 21.0 + 24.0)
```

Aquí Python primero calcula la suma y después `print` la escribe. La unidad (`m`) la ponemos directamente en la etiqueta, para no tener que adivinar dentro de un mes si son metros o centímetros.

Ejecutamos el mismo archivo:

```bash
python ch01/01_workplace.py
```

```text
Python: 3.12.16
pandas: 3.1.1
Sum of heights, m: 63.0
```

**Qué vemos.** El ordenador ha dado 63.0, lo mismo que hemos calculado a mano. El `.0` significa que Python ha calculado con parte decimal: así escribimos las alturas, `18.0`. El instrumento está comprobado; podemos trabajar.

### El archivo completo de la lección

```python
# Lesson 1. The workplace
# Check the tool before we measure: is this the book environment,
# and does it give an answer we already know?
# Run from the folder statistics-lessons:  python ch01/01_workplace.py

# Step 1. Which Python and which pandas are we using?
import sys
import pandas as pd

print("Python:", sys.version.split()[0])
print("pandas:", pd.__version__)

# Step 2. A known answer: three tree heights in metres added together
print("Sum of heights, m:", 18.0 + 21.0 + 24.0)
```

### Si algo no va bien

El error `ModuleNotFoundError: No module named 'pandas'` significa que está funcionando otro Python. Repetimos **Python: Select Interpreter** y abrimos un terminal nuevo.

El error `can't open file … 01_workplace.py` significa que el terminal no está en la carpeta `statistics-lessons`. Abrimos en VS Code justo esa carpeta.

## Comprobamos lo aprendido

1. ¿Para qué necesita el libro un entorno propio, si en el ordenador ya hay Python?

::::{dropdown} Respuesta
Para que todos los que siguen el libro tengan el mismo conjunto de paquetes y los demás programas no lo toquen. Así, el mismo código da los mismos números. Si no, una diferencia en la salida puede venir de las versiones de los paquetes y no de los datos.
::::

2. Al principio de la línea del terminal no aparece `(field-to-code-statistics)`. ¿Qué pasará si ejecutamos el script?

::::{dropdown} Respuesta
Se ejecutará otro Python. Lo más probable es que el script se pare con el error `ModuleNotFoundError`, porque allí no están los paquetes del libro. Si por casualidad los paquetes están, pero en otras versiones, el script puede funcionar. Eso es incluso peor: los números pueden ser distintos y no se ve la causa.
::::

3. ¿Por qué para la comprobación hemos tomado una suma que conocemos de antemano?

::::{dropdown} Respuesta
Un instrumento solo se puede comprobar con una respuesta que se conoce sin él. El nivel se comprueba sobre un punto de cota conocida. Si el ordenador da 63 donde a mano hemos obtenido 63, podemos confiarle un cálculo que ya no se puede hacer a mano.
::::

## Ejercicios

1. Añadimos un cuarto árbol de 27 m de altura. Primero sumamos las cuatro alturas a mano, después cambiamos la línea de la parte 2 y ejecutamos el archivo.

::::{dropdown} Solución
A mano: 18 + 21 + 24 + 27 = 90.

```python
print("Sum of heights, m:", 18.0 + 21.0 + 24.0 + 27.0)
```

```text
Sum of heights, m: 90.0
```
::::

2. En el entorno del libro hay otro paquete, numpy, el paquete para trabajar con números. Lo comprobamos igual que pandas: lo cargamos y escribimos su versión.

::::{dropdown} Solución
```python
import numpy as np

print("numpy:", np.__version__)
```

```text
numpy: 2.5.4
```

El número puede ser más nuevo que el nuestro; lo importante es que el paquete se ha cargado sin errores.
::::

## Fuentes

- conda-forge, Miniforge: https://conda-forge.org/download/
- Visual Studio Code: https://code.visualstudio.com
- El archivo del entorno del libro: `environment.yml` en el repositorio https://github.com/ElviraGD-lab/field-to-code-statistics

---
title: "1.1. El puesto de trabajo"
---

**Qué sabremos hacer:** instalar el entorno del libro, abrir la carpeta de las lecciones en VS Code, elegir el intérprete, ejecutar un script y comparar la salida; saber por la salida qué Python está funcionando y desde qué carpeta.
**En el proyecto:** cada cálculo de Pajares se ejecuta igual, en su entorno y desde su carpeta, y por eso cualquier persona puede repetirlo.
**En qué nos basamos:** README de Miniforge (conda-forge); documentación de VS Code «Python environments»; documentación de conda.

## Dónde estamos

Tenemos la pregunta del libro: dónde caerá el bosque sobre las líneas en un temporal y de qué números nos podemos fiar. Tenemos los datos del proyecto Pajares: la tabla de apoyos de la línea de 400 kV junto a Puerto de Pajares, la tabla de llamadas al servicio 112 Asturias y la capa de concejos. Todavía no los hemos abierto con ningún programa.

Hoy montamos el sitio donde vamos a calcular y lo comprobamos con un primer script.

## Qué necesitamos

- un ordenador con macOS, Windows o Linux, e internet para descargarlo todo una vez;
- unos 3 GB de espacio libre;
- el repositorio del libro: https://github.com/ElviraGD-lab/field-to-code-statistics; de él tomamos el archivo `environment.yml` y la carpeta `data`.

## Para qué necesita la estadística un puesto de trabajo

Un número es de fiar solo si se puede repetir: el mismo cálculo con los mismos datos da el mismo número a cualquier persona. Esto se llama **reproducibilidad**. La dan tres cosas:

1. **El entorno** (environment): una carpeta aparte con su propio Python y sus propios paquetes, en las versiones necesarias. La lista de paquetes está en el archivo `environment.yml`, y el entorno lo monta a partir de esa lista el programa **conda**.
2. **La carpeta de las lecciones**: un único sitio donde están los datos y los scripts. El script busca cada archivo con una ruta que parte de esta carpeta.
3. **La forma de ejecutar**: desde esta carpeta y en este entorno.

Ahora los instalamos uno a uno.

## Paso 1. Miniforge

Miniforge es conda con una configuración en la que todos los paquetes llegan del repositorio abierto `conda-forge`.

::::{tab-set}
:::{tab-item} macOS
Descarga el instalador `.pkg` para tu procesador (Intel o Apple Silicon) desde la página https://github.com/conda-forge/miniforge/releases/latest y sigue los pasos de instalación. Hace falta macOS 11 o posterior. Si el instalador pregunta si debe preparar conda para la shell, responde «sí».
:::
:::{tab-item} Windows
Descarga y ejecuta `Miniforge3-Windows-x86_64.exe`: https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-Windows-x86_64.exe . Después de la instalación aparecerá en el menú Inicio **Miniforge Prompt**: escribe ahí todos los comandos de conda.
:::
:::{tab-item} Linux
En el terminal:

```bash
curl -L -O "https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-$(uname)-$(uname -m).sh"
bash Miniforge3-$(uname)-$(uname -m).sh
```

Cuando pregunte si debe preparar conda para la shell (`conda init`), responde «yes».
:::
::::

Cierra el terminal y vuelve a abrirlo. Comprobación:

```bash
conda --version
```

Aparecerá el número de versión, por ejemplo `conda 26.1.1`.

## Paso 2. La carpeta de las lecciones y los datos

1. Abre https://github.com/ElviraGD-lab/field-to-code-statistics, pulsa el botón verde **Code** → **Download ZIP** y descomprime el archivo.
2. Crea la carpeta `statistics-lessons` donde te resulte cómodo.
3. Copia en ella, desde lo descomprimido, el archivo `environment.yml` y la carpeta `data` entera.
4. Crea dentro una carpeta vacía `ch01`.

Queda así:

```text
statistics-lessons/
├── environment.yml
├── data/
│   ├── towers.csv
│   ├── spans.csv
│   ├── lines.csv
│   ├── sepa_112_trees_powerlines_2012_2026.csv
│   └── asturias_municipalities.gpkg
└── ch01/
```

## Paso 3. El entorno

En el terminal, entra en la carpeta de las lecciones con el comando `cd` (change directory, «cambiar de carpeta»). Después de `cd` se escribe la ruta de **tu** carpeta. Lo más fácil es escribir `cd`, un espacio y arrastrar la carpeta `statistics-lessons` desde el Finder (en Windows, desde el Explorador de archivos) a la ventana del terminal: la ruta se escribe sola. Pulsa Enter.

Comprueba que estás en el sitio correcto:

```bash
ls
```

`ls` muestra lo que hay en la carpeta: tienen que estar `ch01`, `data` y `environment.yml`. En Windows, en lugar de `ls`, `dir`.

Montamos el entorno a partir de la lista:

```bash
conda env create -f environment.yml
```

`conda env create` es crear un entorno; `-f environment.yml`, tomar la lista de paquetes de este archivo. Tardará unos minutos. El nombre del entorno está en la primera línea del archivo: `field-to-code-statistics`.

Lo activamos:

```bash
conda activate field-to-code-statistics
```

Al principio de la línea del terminal aparecerá `(field-to-code-statistics)`. Ahora comprobamos qué Python va a funcionar:

```bash
which python
```

`which` muestra qué programa ejecutará un comando. En Windows, en lugar de `which`, `where`. Nuestra salida es esta:

```text
/opt/miniconda3/envs/field-to-code-statistics/bin/python
```

Lo importante de esta ruta es `envs/field-to-code-statistics`: es el Python del entorno del libro. El principio de la ruta depende de dónde esté instalado conda; después de instalar Miniforge, la tuya empezará por la carpeta `miniforge3`.

## Paso 4. VS Code, cada vez que nos ponemos a trabajar

1. Instala Visual Studio Code: https://code.visualstudio.com . A la izquierda abre **Extensions** e instala la extensión **Python** de Microsoft.
2. **File → Open Folder…** → la carpeta `statistics-lessons`.
3. **Elige el intérprete**, es decir, el Python con el que VS Code va a ejecutar los scripts. Abajo a la derecha de la ventana, pulsa sobre la versión de Python (o **View → Command Palette…** → **Python: Select Interpreter**) y elige la línea con `field-to-code-statistics`.
4. Abre un terminal nuevo: **Terminal → New Terminal**. Al principio de la línea tiene que aparecer `(field-to-code-statistics)`.

Los puntos 2–4 se repiten cada vez que te pones a trabajar. Si te saltas el punto 3, VS Code ejecutará el primer Python que encuentre en el ordenador, y en él no estarán los paquetes del libro.

## Paso 5. El primer script, en tres partes

En VS Code, crea en la carpeta `ch01` el archivo `01_01_workplace.py`.

**Parte 1. Qué Python funciona.** Escribe en el archivo:

```python
import sys

print("Python:", sys.version.split()[0])
```

- `import sys`: cargamos el módulo `sys`. Viene con el propio Python y sabe qué Python está funcionando ahora.
- `sys.version`: la cadena con la versión, por ejemplo `3.12.16 (main, Oct 26 2026, 11:52:02) [Clang 21.1.8 ]`. Solo nos hace falta la primera palabra.
- `.split()` corta la cadena en trozos por los espacios; `[0]` toma el primer trozo.
- `print(...)` escribe en el terminal todo lo que va entre paréntesis, separado por espacios.

Ejecuta en el terminal de VS Code:

```bash
python ch01/01_01_workplace.py
```

```text
Python: 3.12.16
```

Es Python 3.12, el que figura en `environment.yml`.

**Parte 2. Los paquetes del entorno están en su sitio.** Añade al principio del archivo, debajo de `import sys`, la línea `import pandas as pd`, y al final otro `print`:

```python
import sys

import pandas as pd

print("Python:", sys.version.split()[0])
print("pandas:", pd.__version__)
```

- `import pandas as pd`: cargamos pandas, el paquete para tablas, con el nombre corto `pd`. No venía con el propio Python: solo está en nuestro entorno. Así que, si esta línea pasa, está funcionando el Python del entorno del libro.
- `pd.__version__`: el número de versión de pandas.

Se ejecuta con el mismo comando (en el terminal, la flecha hacia arriba recupera el comando anterior):

```text
Python: 3.12.16
pandas: 3.1.1
```

**Parte 3. Los datos están en su sitio.** Añadimos la comprobación del archivo de apoyos. El archivo completo:

```python
# Lesson 1.1. The workplace
# Checks that the environment and the data are in place.
# Run from the folder statistics-lessons:  python ch01/01_01_workplace.py

from pathlib import Path
import sys

import pandas as pd

# 1. Which Python and which pandas are running this script
print("Python:", sys.version.split()[0])
print("pandas:", pd.__version__)

# 2. Where the data file should be, written relative to the working folder
towers_file = Path("data") / "towers.csv"
print("Data file:", towers_file)
print("Found:", towers_file.exists())
```

Lo nuevo aquí:

- Las líneas con `#` son **comentarios**: Python no las ejecuta, son para las personas.
- `from pathlib import Path`: una herramienta para las rutas de los archivos. Escribe la ruta como es costumbre en cada sistema: `data/towers.csv` en macOS y Linux, `data\towers.csv` en Windows.
- `towers_file = Path("data") / "towers.csv"`: componemos la ruta «carpeta `data`, y dentro el archivo `towers.csv`» y le damos el nombre `towers_file`. Aquí el signo `/` significa «dentro de», no una división. La ruta es **relativa**: se cuenta desde la carpeta desde la que se ejecuta el script.
- `towers_file.exists()`: si hay un archivo en esa ruta: `True` (sí) o `False` (no).

Ejecución:

```text
Python: 3.12.16
pandas: 3.1.1
Data file: data/towers.csv
Found: True
```

**Qué vemos.** Funciona Python 3.12 del entorno del libro con pandas 3.1, y el archivo de apoyos está donde lo va a buscar cada lección. El puesto de trabajo está listo. Si instalas el entorno más tarde que nosotros, la última cifra de la versión puede ser otra; las dos primeras tienen que coincidir.

## Dato curioso

En un ordenador no suele haber un solo Python. El comando `which -a python3` muestra, por orden, todos los que encuentra el terminal: el primero de la lista es el que se ejecuta. En nuestro Mac, con el entorno activado:

```text
/opt/miniconda3/envs/field-to-code-statistics/bin/python3
/usr/local/bin/python3
/usr/bin/python3
/opt/miniconda3/bin/python3
```

Cuatro Python distintos: el del entorno del libro, uno instalado aparte, el que trae macOS y el Python base del propio conda. En `/usr/local/bin/python3` tenemos Python 3.14 sin pandas. Cuando VS Code ejecuta el script con él, sale `ModuleNotFoundError: No module named 'pandas'`. Precisamente por eso el intérprete se elige de forma explícita.

## Trucos de programador

- **La flecha hacia arriba** del terminal recupera los comandos anteriores; **Tab** completa el nombre de un archivo o de una carpeta.
- **Arrastrar la carpeta al terminal** es la forma más segura de escribir su ruta.
- **Qué Python funciona:** `which python` (en Windows, `where python`). En la ruta tiene que aparecer `field-to-code-statistics`.

## Términos nuevos

| Término | English | Qué es |
|---|---|---|
| reproducibilidad | reproducibility | el mismo cálculo con los mismos datos da el mismo número a cualquier persona |
| entorno | environment | una carpeta aparte con su propio Python y sus paquetes en las versiones necesarias |
| paquete | package | un conjunto de herramientas ya hecho para Python, por ejemplo pandas |
| intérprete | interpreter | el programa Python que ejecuta el script; en VS Code se elige de forma explícita |
| carpeta de trabajo | working directory | la carpeta desde la que se ejecuta el script; desde ella se cuentan las rutas relativas |
| ruta relativa | relative path | una ruta que parte de la carpeta de trabajo, por ejemplo `data/towers.csv` |

## Errores posibles

| Qué vemos | Por qué | Qué hacer |
|---|---|---|
| `cd: no such file or directory` | no hay ninguna carpeta en esa ruta: está en otro sitio | escribir `cd `, arrastrar la carpeta al terminal, Enter; comprobar con `ls` |
| `conda: command not found` (macOS, Linux) o `'conda' is not recognized` (Windows) | conda no está preparado para esta shell | cerrar y volver a abrir el terminal; en Windows, trabajar en Miniforge Prompt |
| `ModuleNotFoundError: No module named 'pandas'`; al principio del comando de ejecución aparece una ruta como `/usr/local/bin/python3` | funciona otro Python, no el del entorno del libro | elegir el intérprete `field-to-code-statistics` (paso 4, punto 3), abrir un terminal nuevo y volver a ejecutar |
| `Found: False` | el script no se ha ejecutado desde la carpeta `statistics-lessons` | hacer `cd` a la carpeta de las lecciones; en VS Code, abrir justo esa carpeta |
| `prefix already exists` al hacer `conda env create` | el entorno ya está creado | no hace falta instalarlo: `conda activate field-to-code-statistics` |

## Compruébalo con tus datos

Pon en la carpeta `data` una tabla CSV tuya, por ejemplo una exportación de QGIS. En el script, cambia `"towers.csv"` por el nombre de tu archivo y ejecútalo. `Found: True` significa que las lecciones siguientes se pueden repetir con ella.

En el proyecto Pajares, la herramienta `canopy-growth` tiene su propio entorno, montado a partir de su propio archivo, y las versiones se anotan junto a cada resultado.

## Tres preguntas

1. ¿Para qué hay que elegir el intérprete en VS Code, si el entorno ya está creado?

:::{dropdown} Respuesta
El entorno es una carpeta con Python y paquetes, pero VS Code no sabe por sí mismo con qué Python ejecutar el script. Si no lo eliges, tomará el primero que encuentre, por ejemplo `/usr/local/bin/python3`, que no tiene pandas. Elegir el intérprete le dice a VS Code: ejecuta el Python del entorno del libro.
:::

2. El script ha escrito `Found: False`, aunque el archivo `towers.csv` está en su sitio. ¿Por qué?

:::{dropdown} Respuesta
La ruta `data/towers.csv` es relativa: Python busca la carpeta `data` dentro de la carpeta desde la que se ejecuta el script. Si se ejecuta desde otra carpeta, allí no está el archivo. Hay que ejecutarlo desde `statistics-lessons`.
:::

3. ¿Por qué la línea `import pandas as pd` es también una comprobación del puesto de trabajo?

:::{dropdown} Respuesta
Pandas no viene con el propio Python: solo está en el entorno del libro. Si la línea pasa sin errores, está funcionando el Python del entorno. Si aparece `ModuleNotFoundError`, está funcionando otro Python.
:::

## Tres ejercicios

Es la primera lección con código y todavía no hay nada que repasar, así que los tres ejercicios son sobre esta lección.

**Ejercicio 1.** Cambia el script para que no compruebe el archivo de apoyos, sino el de vanos, `spans.csv`, y ejecútalo.

:::{dropdown} Solución
Cambia una línea, la del nombre del archivo:

```python
spans_file = Path("data") / "spans.csv"
print("Data file:", spans_file)
print("Found:", spans_file.exists())
```

```text
Data file: data/spans.csv
Found: True
```

El nombre `towers_file` se puede dejar como estaba, a Python le da igual. Pero es mejor cambiar el nombre junto con el sentido: dentro de un mes, un `towers_file` que apunta a los vanos confundirá.
:::

**Ejercicio 2.** En el terminal, ve a tu carpeta personal (`cd ~`, en Windows `cd %USERPROFILE%`) y ejecuta el script desde allí, escribiendo su ruta completa (lo más fácil es arrastrar el archivo al terminal después de la palabra `python `). ¿Qué escribirá la última línea y por qué? Después vuelve a la carpeta de las lecciones.

:::{dropdown} Solución
La última línea será `Found: False`. El script es el mismo y el archivo está en su sitio, pero la carpeta de trabajo es ahora la personal, y Python busca `data/towers.csv` en ella. Así es como se presenta este error en el trabajo real. Para volver: `cd`, un espacio, arrastrar la carpeta `statistics-lessons`, Enter.
:::

**Ejercicio 3.** Ejecuta `which python` con el entorno activado, luego `conda deactivate` y otra vez `which python`. ¿En qué se diferencian las rutas? Vuelve a activar el entorno.

:::{dropdown} Solución
Nosotros obtenemos:

```text
/opt/miniconda3/envs/field-to-code-statistics/bin/python
```

y después de `conda deactivate`:

```text
/opt/miniconda3/bin/python
```

En la segunda ruta no está `envs/field-to-code-statistics`: es el Python base del propio conda, sin los paquetes del libro. También ha desaparecido el `(field-to-code-statistics)` del principio de la línea. Para volver a activarlo: `conda activate field-to-code-statistics`.
:::

## Fuentes

- Miniforge, README: https://github.com/conda-forge/miniforge
- Visual Studio Code, Python environments: https://code.visualstudio.com/docs/python/environments
- conda, Managing environments: https://docs.conda.io/projects/conda/en/stable/user-guide/tasks/manage-environments.html
- Apoyos y vanos: © OpenStreetMap contributors, ODbL 1.0; «PNOA cedido por © Instituto Geográfico Nacional»; «Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es».

---
title: "Cómo trabajar con este libro"
---

## Para quién es

Para el ingeniero que ha trabajado con mapas, levantamientos y datos en el campo y quiere entender los números con la misma seguridad con la que entiende el terreno. No hace falta saber estadística: empezamos por la pregunta «qué es una fila de la tabla» y llegamos hasta un modelo de riesgo y su comprobación.

## Qué hay que saber antes de empezar

Poco, y casi todo lo tiene ya un ingeniero de campo:

- **Leer tablas y mapas.** Entender qué es una capa, qué son las coordenadas y qué es un sistema de coordenadas. Basta con haber trabajado con cualquier SIG.
- **Trabajar con archivos y carpetas** en tu ordenador: crear una carpeta, encontrar un archivo, descomprimir un archivo comprimido.
- **Fundamentos de Python**: recomendable, pero no imprescindible. El lenguaje se aprende desde cero en el libro *PyQGIS from Scratch* de esta serie. Aquí explicamos con palabras cada línea de código, y cada vez de nuevo, así que se puede seguir sin él. Solo que las primeras lecciones con código irán más despacio.

No hacen falta matemáticas superiores. En el libro hay fórmulas, pero cada una aparece después de haber obtenido la misma respuesta con un experimento sobre los datos, y cada letra de la fórmula está explicada.

## Qué hace falta en el ordenador

Un portátil normal con macOS, Windows o Linux y conexión a internet para descargar una sola vez los programas y los datos. El libro se escribe en un MacBook con procesador Intel. Donde en Windows o Linux algo se hace de otra manera, se muestra al lado, en una pestaña aparte.

Los programas son tres, todos gratuitos:

| Programa | Para qué |
|---|---|
| **Miniforge** | instala Python y todos los paquetes necesarios en un entorno aparte, `field-to-code-statistics`, sin tocar el resto del ordenador |
| **Visual Studio Code** | el editor en el que escribimos y ejecutamos el código |
| **navegador** | para leer el libro y la documentación |

Cómo instalar y comprobar todo esto lo cuenta, paso a paso, la primera lección del libro, «El puesto de trabajo». Hasta entonces los programas no hacen falta: el prólogo y esta página se leen sin ordenador.

QGIS no es necesario para el libro. Los mapas los hacemos en Python. Pero si tienes QGIS instalado, puedes abrir en él cualquier archivo de datos del libro y mirarlo con tus propios ojos: siempre es útil.

## Cómo es una lección

Una lección es un tema, tratado por completo. La lección no se apoya en un «como recordamos»: todo lo necesario para entenderla está dicho en ella misma, incluida la explicación del código que ya ha aparecido antes. La repetición es intencionada: así se recuerda.

Al principio de cada lección hay tres líneas: **Qué sabremos hacer**, lo que podrás hacer al terminarla; **En el proyecto**, dónde lo necesita el proyecto Pajares; **En qué nos basamos**, el libro y el capítulo en los que se apoya la lección.

Todas las lecciones tienen los mismos apartados:

| Apartado | Qué contiene |
|---|---|
| **Dónde estamos** | qué tenemos ya y qué pregunta resolvemos ahora |
| **Qué necesitamos** | los archivos de datos, de dónde vienen, y los paquetes |
| **El tema de la lección** | la explicación paso a paso: primero la imagen general, luego por partes; antes de cada cálculo se muestran los datos que entran en él; el código va en bloques pequeños, explicado línea a línea; después de ejecutarlo, la salida real y qué vemos en ella |
| **Dato curioso** | una historia sobre el tema |
| **Trucos de programador** | recursos que ahorran tiempo |
| **Términos nuevos** | una tabla: la palabra, cómo se escribe en inglés en el código y en los documentos, y su sentido en una frase |
| **Errores posibles** | qué puede salir mal, por qué y qué hacer; nuestros propios errores también están aquí |
| **Compruébalo con tus datos** | cómo repetir lo mismo con tu tabla o con tu propia zona |
| **Tres preguntas** | sobre lo más importante de la lección; la respuesta está debajo de cada una y se abre con un botón |
| **Tres ejercicios** | uno sobre el tema de la lección y dos de repaso de temas anteriores; las soluciones, bajo un botón |
| **Fuentes** | todo aquello en lo que nos hemos apoyado, con enlaces |

Cada parte del libro empieza con un esquema: qué habrá en ella y para qué le sirve al proyecto. La parte termina con una prueba: un problema real con otros datos, que resuelves tú solo.

## Cómo estudiar para que se quede en la cabeza

1. **Ejecutar el código tú mismo.** El código leído se olvida; el ejecutado se queda. El código del libro se puede copiar y funciona tal cual. Pero después de ejecutarlo cambia en él una sola cosa, un número o el nombre de una columna, y mira qué cambia.
2. **Comparar la salida.** En la lección se muestra la salida real del programa. Si la tuya es distinta, no es un detalle: párate y busca la causa. Lo más habitual es que esté descrita en «Errores posibles».
3. **Primero responder, después abrir el botón.** Las preguntas y los ejercicios solo funcionan así. Una respuesta leída de inmediato no enseña nada.
4. **No saltarse los ejercicios de repaso.** Parecen de sobra, pero son justo los que convierten el «lo he entendido» en «sé hacerlo».
5. **Decirlo con palabras.** Después de cada gráfico y de cada número, una frase: qué veo y qué significa para el problema. Si la frase no sale, la lección todavía no está entendida.
6. **Hacer lo mismo con tus datos.** Tu propia tabla plantea preguntas que la del libro no plantea.
7. **Una lección cada vez.** Mejor una lección corta hasta el final que tres a medias.

## Qué hay en el repositorio del libro y qué se puede usar

Repositorio: https://github.com/ElviraGD-lab/field-to-code-statistics

| Carpeta o archivo | Qué es |
|---|---|
| `data/` | los datos de las lecciones: apoyos, vanos, tramos de línea, llamadas al 112, concejos; los archivos grandes se añaden junto con el capítulo que los usa por primera vez |
| `data/README.md` | la ficha de los datos: de dónde viene cada archivo, su licencia y cómo citarlo |
| `code/` | el código comprobado: un archivo por lección, que se ejecuta de arriba abajo sin errores; la salida que aparece en la lección es la salida de ese archivo |
| `environment.yml` | la lista de paquetes con la que Miniforge monta el entorno del libro |
| `book/` | el texto fuente de las páginas |

Se puede usar todo, con estas condiciones:

- **Texto y figuras**: licencia CC BY 4.0. Se pueden usar y modificar citando la autoría.
- **Código**: licencia Apache 2.0. Se puede usar en proyectos propios, también en los de trabajo.
- **Datos**: cada conjunto tiene su licencia y su atribución obligatoria, recogidas en `data/README.md`. Por ejemplo, la tabla del 112 se puede usar con la atribución «Fuente: Servicio de Emergencias del Principado de Asturias (SEPA) – 112 Asturias. Extracción de 19/11/2026» y sin cambiar el sentido de los datos: son llamadas, no daños comprobados.

## Si algo no funciona o has encontrado un error

Escríbenos: https://github.com/ElviraGD-lab/field-to-code-statistics/issues/new

Para que podamos ayudarte rápido, indica:

1. la página y el idioma (español o inglés);
2. qué falla exactamente: una frase, un número o una línea de código;
3. cómo debería ser, si lo sabes;
4. si el código no se ejecuta: el comando exacto, el texto completo del error, tu sistema y las versiones de Python y del paquete.

El libro se publica en español y en inglés, y las dos versiones salen de un mismo texto fuente. Por eso las correcciones se reciben como mensaje y no como cambio en una sola página: corregimos la fuente y las dos versiones siguen iguales.

## Y una última cosa

El libro se escribe a medida que nosotros mismos recorremos este camino. Una lección aparece cuando el tema está trabajado, el código ejecutado y los números contrastados. Por eso en él hay dificultades reales y cómo salimos de ellas.

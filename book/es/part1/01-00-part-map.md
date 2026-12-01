---
title: "Parte I. Los datos y cómo mirarlos"
---

## Dónde estamos

Tenemos la pregunta del libro: dónde caerá el bosque sobre las líneas en un temporal y de qué números nos podemos fiar. Tenemos la idea principal: cualquier número medido es señal más ruido. Y tenemos los datos del proyecto Pajares, que todavía no hemos abierto ni una vez.

Por ellos empezamos. En esta parte no hay ni una fórmula de inferencia ni un solo modelo. Aprendemos una única cosa: mirar los datos antes de calcular.

## Por qué no se puede calcular directamente

El ordenador calcula lo que sea. Dale una columna de números y te devolverá la media sin preguntar qué números son. Un error en el cálculo suele verse: el programa se para. Un error en la comprensión de los datos no se ve en absoluto: el programa funciona, el número sale, y está mal.

Por eso, antes de cualquier cálculo hay que responder a tres preguntas:

1. **¿Qué es una fila?** ¿Un árbol, una llamada, un día, una zona?
2. **¿Qué significa cada columna** y en qué unidades está?
3. **¿De dónde vienen estos datos** y qué es lo que no ven?

Mostramos con un ejemplo real lo fácil que es equivocarse ya en la primera pregunta.

## Cuatro filas de una tabla

Estas son las cuatro primeras filas de la tabla del servicio 112 Asturias, tal como están en el archivo `sepa_112_trees_powerlines_2012_2026.csv`:

| Fecha | Concejo | Localidad | Tipo de incidencia | Número de incidencias |
|---|---|---|---|---|
| 15/06/2012 | Villayón | ONETA | Caída de árbol | 1 |
| 15/06/2012 | Villayón | ONETA | Árbol o rama sobre vía o vehículo | 1 |
| 02/07/2012 | Lena | | Caída de árbol | 1 |
| 24/07/2012 | Ribadesella | | Árbol o rama sobre vía o vehículo | 2 |

Las columnas son cinco: la fecha, el municipio (en Asturias se llama *concejo*), la localidad, el tipo de incidencia y el número de incidencias.

Ahora la pregunta: ¿qué es una fila?

**Primera suposición: una fila es una llamada.** Miramos la cuarta fila. En la última columna hay un 2. Una fila, dos incidencias. Así que una fila no es una llamada ni una incidencia. En toda la tabla hay 32 847 filas, y en ellas, 35 461 incidencias. En 30 768 filas hay un uno, en 1757 un dos, y el número más alto en una sola fila es 19.

**Segunda suposición: una fila es todo lo que pasó en un día en un lugar.** Miramos las dos primeras filas. El día es el mismo, el concejo es el mismo, la localidad es la misma, y las filas son dos: tienen distinto tipo de incidencia. Así que esto tampoco es cierto.

**Lo que resulta en realidad.** Una fila es el número de incidencias de **un mismo tipo** en **una localidad** de un concejo en **un día**.

Y enseguida la pregunta siguiente. Las dos primeras filas: el 15 de junio de 2012 cayó un árbol en Oneta, y ese mismo día, allí mismo, un árbol o una rama acabó sobre la vía. ¿Son dos árboles distintos o uno solo, que cayó sobre la vía y está anotado dos veces? Por la tabla no se puede saber. El servicio 112 lo dice así en las notas que acompañan a los datos: una misma incidencia puede figurar bajo varios tipos, de modo que las incidencias distintas de la tabla están en algún punto entre 25 908 y 35 461.

Resulta una escalera de cuatro peldaños, y en cada uno hay un número distinto:

| Peldaño | Cuántos |
|---|---|
| filas de la tabla | 32 847 |
| incidencias (suma de la última columna) | 35 461 |
| incidencias distintas | entre 25 908 y 35 461 |
| árboles caídos | no se sabe |

Quien confunda los peldaños obtendrá un número seguro y falso. Y todavía no hemos calculado nada: solo hemos leído cuatro filas.

## Qué habrá en esta parte

Cinco capítulos. Cada uno responde a una pregunta y termina con un resultado que el proyecto necesita.

| Capítulo | Pregunta | Datos | Resultado del capítulo | Para qué le sirve al proyecto |
|---|---|---|---|---|
| 1. Cómo abrir cualquier dato | ¿qué hay en la tabla? | los 33 apoyos de la línea de 400 kV | la tabla de apoyos con su diccionario: qué significa cada columna | los apoyos son la base de todos los cálculos a lo largo de la línea |
| 2. Las tablas en el trabajo | ¿cómo se le hace una pregunta a una tabla? | apoyos, vanos, llamadas al 112 | las llamadas al 112 por años y concejos | la primera capa del catálogo de temporales y cortes de suministro |
| 3. El gráfico según el tipo de dato y el primer mapa | ¿cómo ver los datos? | vanos, llamadas al 112, concejos | el mapa de llamadas al 112 con la regla de clases anotada | así estará hecho también el mapa de riesgo |
| 4. De dónde vienen los datos | ¿qué es lo que estos datos no ven? | llamadas al 112, incendios de FIRMS, OpenStreetMap | la lista «qué es lo que estos datos no ven» | sin ella no se pueden sacar conclusiones sobre árboles y cortes de suministro |
| 5. Los números: centro y dispersión | ¿cómo describir muchos números con dos o tres? | vanos, diferencia entre dos modelos del terreno, orientación de las laderas | la discrepancia habitual entre dos vuelos, con un solo número robusto | la primera estimación del ruido para el crecimiento del bosque |

En el primer capítulo hay dos lecciones que no tratan de estadística, sino del puesto de trabajo: cómo instalar los programas y cómo preparar, ejecutar y guardar cada lección. Después de ellas, todo lo que hacemos se puede repetir en tu ordenador.

La parte termina con una prueba: un problema con otro conjunto de datos del proyecto, que resuelves tú solo, desde «abrir» hasta «describir con palabras».

## Términos nuevos

| Término | English | Qué es |
|---|---|---|
| fila | row | un registro de la tabla; qué significa lo averiguamos antes de calcular |
| columna | column | una propiedad anotada para cada fila |
| incidencia | incident | lo que cuenta la última columna de la tabla del 112; no es una llamada ni un árbol caído |
| concejo | municipality | el municipio en Asturias; unidad administrativa |

## Tres preguntas

1. En la tabla del 112 hay 32 847 filas en total. ¿Cuántas incidencias hay en ella y por qué es otro número?

:::{dropdown} Respuesta
35 461. Las incidencias las cuenta la última columna, *Número de incidencias*, y en ella no siempre hay un uno: en 1757 filas hay un 2, y llega hasta 19. El número de filas solo dice cuántos registros hay en la tabla.
:::

2. El 15 de junio de 2012 hay registradas dos filas en Oneta: «Caída de árbol» y «Árbol o rama sobre vía o vehículo». ¿Cuántos árboles cayeron?

:::{dropdown} Respuesta
Por la tabla no se puede saber. Pueden ser dos árboles distintos, o puede ser uno solo, que cayó sobre la vía y está anotado bajo dos tipos. El propio servicio 112 advierte de este doble recuento. La respuesta a la pregunta es: «al menos un suceso; cuántos árboles, no se sabe».
:::

3. En la tercera fila (Lena, 2 de julio de 2012) la columna *Localidad* está vacía. ¿Significa eso que el árbol no cayó en ningún sitio?

:::{dropdown} Respuesta
No. Una celda vacía significa que la localidad no está anotada, no que no existiera. De estas filas hay 9533 de 32 847 en la tabla, es decir, el 29 %. Un valor vacío es un «no lo sabemos», y no se puede contar como cero ni como un lugar aparte.
:::

## Fuentes

- Tabla del 112: «Fuente: Servicio de Emergencias del Principado de Asturias (SEPA) – 112 Asturias. Extracción de 19/11/2026». El archivo y sus notas están en la carpeta `data/` del repositorio del libro: https://github.com/ElviraGD-lab/field-to-code-statistics/tree/main/data
- Apoyos, vanos y tramos de línea: © OpenStreetMap contributors, ODbL 1.0; posición comprobada con la ortofoto y el LiDAR del PNOA. «PNOA cedido por © Instituto Geográfico Nacional».

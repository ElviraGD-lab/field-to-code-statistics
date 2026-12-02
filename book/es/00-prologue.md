---
title: "Prólogo. Para qué necesita la estadística un ingeniero"
---

## De dónde sale este libro

La serie *From Field to Code* es el camino de un ingeniero que ha trabajado muchos años en el campo y ahora aprende la geoingeniería actual. No aprendemos por herramientas, sino con un proyecto real: cada libro enseña desde cero una herramienta y hace su parte del trabajo común.

El proyecto se llama Pajares. Es un puerto de montaña entre Asturias y León: bosque, nieve, laderas empinadas y líneas eléctricas en un mismo trozo de terreno. El proyecto tiene tres partes:

1. **El crecimiento del bosque junto a las líneas**, a partir de vuelos LiDAR repetidos desde avión.
2. **El catálogo de temporales, daños al bosque y cortes de suministro**: qué ha pasado antes y dónde.
3. **El modelo de riesgo**: dónde es más probable que los árboles caigan sobre la línea en un temporal.

Cada una de las tres partes produce números: metros al año, número de incidencias, probabilidad. Este libro trata de cuáles de esos números son de fiar y hasta qué punto. Su pregunta es:

**¿Dónde caerá el bosque sobre las líneas en un temporal, y de qué números nos podemos fiar?**

La primera mitad de la pregunta es asunto de todo el proyecto. La segunda es asunto de este libro, y sin ella no se puede responder a la primera. Lo mostramos con un solo día.

## Un día en los datos

A finales de octubre de 2018 cayó la nieve sobre las montañas de Asturias. Los árboles conservaban todavía toda la hoja y, bajo el peso de la nieve, cayeron por centenares. Los troncos caídos estorbaban a las brigadas de reparación y a las quitanieves. Así lo cuenta un periódico local sobre los concejos de Somiedo, Teverga y Quirós. Sobre Lena y sobre Pajares, ese artículo no dice ni una palabra.

De nuestra zona habla otro periódico, al día siguiente. Según sus datos, la compañía Viesgo tenía 679 clientes sin luz: 384 en Pajares, 79 en la parte alta de Casomera y 224 en la parte alta de Tuiza. Sumamos: 384 + 79 + 224 = 687. No 679. Uno de los cuatro números está mal, y por el artículo no se puede saber cuál. Qué dañó exactamente las líneas, el artículo no lo dice.

Así que el suceso existió, pero los números del periódico no se pueden llevar al cálculo. Hacen falta datos.

Tenemos una tabla del servicio 112 Asturias: incidencias con árboles y líneas, por días y concejos, desde el 15 de junio de 2012 hasta el 19 de noviembre de 2026. Tiene 32 847 filas y 35 461 incidencias en 78 concejos. El 28 de octubre de 2018, en el concejo de Lena, donde está el puerto, hay registradas 20 incidencias:

| Tipo de incidencia | Número |
|---|---|
| Árbol o rama sobre vía o vehículo | 9 |
| Caída de árbol | 8 |
| Falta de suministro eléctrico | 2 |
| Caída de tendido eléctrico o poste | 1 |

Veinte, ¿es mucho o poco? El número por sí solo no dice nada. Hay que compararlo con algo. Lo comparamos con el resto de los días de Lena en la misma tabla:

- días en total en la tabla: 5271;
- días en los que en Lena hay registrada al menos una incidencia: 371;
- en 236 de ellos hay una sola incidencia;
- el 28 de octubre de 2018 es el día con más incidencias de todo el periodo; el segundo es el 5 de febrero de 2018, con 15 incidencias.

Ahora el número tiene sentido: un día normal en Lena es cero, uno poco frecuente es una, y aquí son veinte. El temporal se ve en los datos.

Pero no se puede leer como «cayeron 20 árboles». El propio servicio 112 lo advierte: son llamadas, no daños comprobados, y un mismo suceso puede figurar bajo varios tipos. El árbol que cayó en el bosque, donde no había nadie para llamar, ni siquiera entró en la tabla.

## Qué pregunta la norma y qué preguntamos nosotros

La norma española para líneas aéreas, la ITC-LAT 07, habla en su apartado 5.12.1 de los árboles junto a las líneas. Hay que talar los que, al inclinarse o caer, pueden alcanzar los conductores. La norma nombra de qué depende el peligro: la especie y el estado del árbol, la pendiente y el estado del terreno, la posición del árbol respecto a la línea. En el apartado no hay ningún método para valorar si el árbol caerá.

La norma pregunta: ¿alcanzará el árbol el conductor si cae? El proyecto añade una segunda pregunta: ¿caerá en un temporal? A lo largo de una línea de montaña hay muchísimos árboles que pueden alcanzarla, y hace falta un orden: por cuáles empezar. Para tenerlo hay que saber cómo crece el bosque junto a las líneas, qué pasó en los temporales anteriores, y unir una cosa con la otra mediante un modelo. Cada uno de esos tres conocimientos es un número con error.

## Señal y ruido

Tomamos el primero: el crecimiento del bosque. Sobre Asturias se voló con LiDAR en el verano de 2012 y en el verano de 2024. La altura de los árboles en el segundo vuelo menos la altura en el primero es el crecimiento en 12 temporadas.

**Cuánto buscamos.** Según el cuarto inventario forestal nacional, el haya en Asturias, a una altitud de 1201–1400 m, que es donde está el puerto, crece de media 0,104 m al año (777 árboles). En 12 temporadas, unos 1,2 m.

**Cuánto difieren los vuelos por sí mismos.** Tenemos una comprobación en la que la respuesta se conoce de antemano. Sobre el puerto se voló en 2024 y en 2025. Tomamos terreno abierto y llano: en un año no ha cambiado, y la diferencia de alturas debería ser cero. Es lo que mide un cálculo preliminar del proyecto Pajares del 17 de octubre de 2026. El método es este: con los puntos de suelo de cada vuelo se construyó un modelo del terreno con celdas de 1 m, se restó uno del otro y se dejaron solo las celdas con pendiente menor de 10° y sin vegetación en ninguno de los dos vuelos. Son 187 211 celdas. El centro de las diferencias (la mediana) salió −0,025 m, y la desviación habitual respecto a él, 0,089 m. El terreno es el mismo y los números son distintos.

Este es el mejor caso: dos vuelos nuevos y densos, un lugar llano y abierto. El vuelo de 2012 es diez veces menos denso: 0,5 puntos por metro cuadrado frente a cinco. Sus especificaciones técnicas exigen un error total en altura no mayor de 0,20 m y precisan que en bosque cerrado y en laderas empinadas el error puede ser el triple, es decir, hasta 0,60 m.

Lo que hace la ladera lo muestra un segundo cálculo preliminar del proyecto, del 10 de noviembre de 2026, en el vuelo de 2010 del otro lado del puerto, el de León. Se compararon pasadas contiguas de un mismo vuelo: en cada celda de 5 m se tomó el punto más bajo de cada pasada. En terreno llano, con pendiente de hasta 5°, las pasadas difieren en 0,074 m, y en laderas de más de 30°, en 0,55–0,95 m.

El libro repetirá los dos cálculos por su cuenta, en el capítulo sobre el centro y la dispersión de los números, donde aprenderemos a calcular esa «desviación habitual». Si nuestros números salen distintos, los corregiremos también aquí.

Puerto de Pajares es bosque cerrado en laderas empinadas. Buscamos unos 1,2 m allí donde el error de cada uno de los dos vuelos puede ser de decenas de centímetros. Si el crecimiento se ve con ese error, no se puede decir a ojo. Hay que calcularlo.

Lo que queremos saber lo llamamos **señal**: los árboles han crecido tanto. Todo lo demás que ha entrado en el número es **ruido**: el error del instrumento, la ladera, la densidad de puntos, otra estación del año. Un número medido tiene siempre dos partes:

`measurement = signal + noise`

Las mismas dos partes están en cada número de este prólogo:

| Número | Señal | Ruido |
|---|---|---|
| crecimiento de unos 1,2 m en 12 temporadas | cuánto han crecido los árboles | el error de altura en cada uno de los dos vuelos |
| 20 incidencias en Lena | qué hizo el temporal con el bosque y las líneas | el doble recuento; alguien que no llamó; los días normales también dan llamadas |
| 679 clientes sin luz | cuánta gente se quedó sin luz | un error en el propio artículo: las partes suman 687 |

La estadística es el conjunto de maneras de separar la señal del ruido y de decir cuánto ruido ha quedado. Sin ella, el proyecto produce números pero no sabe lo que valen: no se puede decir si el bosque ha crecido o son los dos vuelos los que no coinciden, si las llamadas son muchas o son las que hay también sin temporal, si el modelo es mejor que una regla sencilla o ha tenido suerte.

## Qué da este libro y qué no da

**Da.** Toda la base de la estadística desde cero y la estadística espacial en Python, en la medida que necesitan el proyecto y el trabajo de un ingeniero en una empresa:

- mirar los datos antes de calcular y entender qué es lo que no ven;
- describir la dispersión y la relación entre dos magnitudes;
- entender el azar con experimentos en el ordenador;
- dar a un número su incertidumbre y decidir si es de fiar;
- trabajar con puntos, rásteres y áreas, y tener en cuenta que los lugares cercanos se parecen;
- construir superficies y mapas junto con su mapa de incertidumbre;
- comprobar el modelo en lugares y temporales que no ha visto.

Al final del libro resolvemos con estos medios los problemas del proyecto: el crecimiento del bosque con su incertidumbre, la proporción de cortes debidos a árboles, el modelo de riesgo frente a una regla sencilla.

**No da.** El lenguaje Python en sí: lo enseña el libro *PyQGIS from Scratch*; aquí cada línea de código se explica con palabras, pero lo que aprendemos es estadística. Demostraciones matemáticas. Métodos que no necesitan ni el proyecto ni el trabajo: en el libro no están.

## Cómo vamos a aprender

Una lección es un tema, tratado por completo. Primero el sentido y el experimento con datos, después la fórmula. Los datos son solo reales: los 33 apoyos y los 34 vanos de la línea de 400 kV junto a Puerto de Pajares, la tabla del 112, el LiDAR, el inventario forestal. Cada número del libro sale de un cálculo que se puede repetir o de un documento que se puede abrir. Si el resultado no coincide con lo esperado, lo mostramos: los errores y los callejones sin salida son parte del camino.

En cada lección hay preguntas y ejercicios con respuestas y, al final, un lugar donde puedes comprobar lo mismo con tus datos. Qué hace falta para trabajar y cómo son las lecciones lo cuenta la página siguiente, «Cómo trabajar con este libro».

## Fuentes

- Tabla del 112. «Fuente: Servicio de Emergencias del Principado de Asturias (SEPA) – 112 Asturias. Extracción de 19/11/2026». Todos los números sobre Lena están calculados con esta tabla.
- Octubre de 2018: La Voz del Trubia, 29/10/2018, https://lavozdeltrubia.es/2018/10/29/somiedo-teverga-y-parte-de-quiros-siguen-sin-luz-por-el-temporal/ ; OKDiario, 30/10/2018, https://okdiario.com/espana/temporal-deja-sin-luz-tres-dias-mas-4-500-personas-asturias-3291859 . Aquí la prensa solo cuenta el suceso; sus números no entran en los cálculos.
- ITC-LAT 07, apartado 5.12.1 (Real Decreto 223/2008): https://normatia.com/es/normativa/reglamento-lineas-alta-tension/2025/instruccion-tecnica-complementaria-itc-lat-07-lineas-aereas-con-conductores/
- Crecimiento del haya: Cuarto Inventario Forestal Nacional, Asturias, tabla 926, *Fagus sylvatica*, franja de 1201–1400 m, 777 árboles. Fuente: MITECO.
- Especificaciones técnicas de los vuelos PNOA de 2012 (RMSEZ ≤ 0,20 m; en vegetación cerrada y en laderas empinadas, hasta 3 × RMSE) y de 2010. «PNOA cedido por © Instituto Geográfico Nacional».
- Comparación de los vuelos de 2024 y 2025 (17/10/2026) y de las pasadas de 2010 (10/11/2026): cálculos preliminares del proyecto Pajares con el LiDAR del PNOA; en el libro se recalculan en el capítulo «Los números: centro y dispersión».
- Apoyos y vanos: © OpenStreetMap contributors, ODbL 1.0; posición comprobada con la ortofoto y el LiDAR del PNOA.

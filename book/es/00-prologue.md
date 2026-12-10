---
title: "Prólogo. ¿Podemos fiarnos de un número?"
---

Este libro es el tercero de la serie *From Field to Code*. La serie es el camino de un ingeniero de campo hacia la geoingeniería actual. Cada libro enseña desde cero una herramienta, y la aplicamos enseguida a un proyecto real. El proyecto se llama Pajares. Trata del bosque, los temporales y las líneas eléctricas en el norte de España, y se apoya en tres preguntas: cómo crece el bosque a lo largo de las líneas, qué temporales y cortes de suministro ha habido ya aquí y dónde es más probable que los árboles caigan sobre los conductores.

Los otros libros de la serie obtienen y reúnen los datos: el LiDAR da nubes de puntos; el satélite, imágenes; la base de datos lo junta todo en un mismo sitio. Este libro trata de lo que viene después: cómo sacar de los datos una conclusión de la que podamos fiarnos. Eso es la estadística. Y como cada una de nuestras medidas tiene su lugar en el mapa, es estadística espacial. Sin ella, ninguna de las tres preguntas de Pajares tiene respuesta. Por qué, se ve mejor con la primera.

## ¿Veremos crecer el bosque?

La primera parte del proyecto quiere conocer la velocidad de crecimiento del bosque a lo largo de las líneas. Los datos son los vuelos LiDAR nacionales del PNOA. Sobre Asturias hay un vuelo LiDAR de 2012 y otro más reciente, la cobertura PNOA 2024. Restamos la altura de las copas del vuelo antiguo a la del nuevo y obtenemos el crecimiento. Parece sencillo.

Ahora miramos los números. Según el Inventario Forestal Nacional, el haya en Asturias crece en altura una media de 0,117 m al año. Es la media de 3285 hayas medidas dos veces, en el tercer y en el cuarto inventario. En los doce años entre los dos vuelos, son unos 1,4 m.

Y esta es la precisión del vuelo antiguo. Las especificaciones técnicas del PNOA de 2012 exigen un error en altura no mayor de 0,20 m. Pero en vegetación cerrada y en laderas empinadas admiten errores hasta tres veces mayores, es decir, de hasta 0,60 m. Además, admiten que las pasadas contiguas difieran en altura hasta 0,40 m. El hayedo de Puerto de Pajares es justo eso: bosque cerrado en laderas empinadas.

Así que buscamos un crecimiento de 1,4 m, cada vuelo puede equivocarse en un sitio así en decenas de centímetros, y el vuelo nuevo tiene su propio error. En un punto concreto, el crecimiento y el error son del mismo orden. La pregunta es sencilla y honesta: ¿veremos el crecimiento del bosque, o veremos ruido y lo llamaremos crecimiento?

## Cómo responde a esto la estadística

La respuesta se compone de los mismos pasos que vamos a recorrer en el libro.

Primero **describimos**. Las diferencias de altura son millones, y no se describen con un solo número. Hay que ver cómo se distribuyen: dónde está el centro, cuánta dispersión hay, de dónde salen los valores atípicos. Un valor atípico puede ser un conductor, un árbol talado o un error del vuelo.

Después decidimos **si podemos fiarnos del número**. Si los errores son aleatorios, al promediar muchos puntos se compensan entre sí, y el crecimiento medio de una zona se conoce con mucha más precisión que el de un solo punto. Cuánta más precisión, lo dice la estadística. Y también da la respuesta de forma honesta: «el crecimiento en esta zona está entre tal y tal valor».

Luego viene **el lugar**, y aquí todo cambia. Los errores del vuelo no están repartidos por los puntos de forma independiente: los puntos vecinos suelen equivocarse igual. Una pasada entera puede estar un poco subida o bajada respecto a la de al lado. Un millón de puntos vecinos con un error común no son un millón de pruebas independientes, y un promedio simple dará una seguridad falsa. Lo cercano se parece a lo cercano, tanto en el bosque como en los errores. Sobre esta idea se levanta toda la estadística espacial.

Y por último, **el mapa y su comprobación**. No necesitamos un solo número, sino un mapa del crecimiento a lo largo de la línea y, a su lado, un mapa de dónde podemos equivocarnos. El modelo que construye ese mapa se comprueba de forma honesta: en lugares que no ha visto. Si no, la vecindad le ayudará a «acertar» y ocultará su debilidad.

Las otras dos preguntas de Pajares funcionan igual. ¿Caen más árboles en un concejo porque allí de verdad es más peligroso? ¿O allí simplemente hay más bosque y más gente que llama al 112, mientras que en un concejo pequeño la proporción da saltos con un solo caso? Y si un modelo predice dónde caerá un árbol sobre un conductor, ¿hasta qué punto podemos fiarnos de él lejos de los lugares donde se entrenó?

## Por qué es la base

No es algo propio de nuestro proyecto. Cualquier proyecto de un geoingeniero funciona así: medimos en puntos sueltos y la decisión hace falta para todo el territorio. Entre los puntos y el territorio siempre está la misma pregunta: ¿podemos fiarnos de lo que hemos sacado de los datos?

El código de cualquier cálculo de este tipo ocupa unas pocas líneas y se puede copiar. Entender si la respuesta es correcta no se puede copiar. Por eso este libro trata ante todo de entender, y el código es la herramienta con la que lo comprobamos.

## Qué vamos a recorrer

Empezamos desde cero, sin necesidad de saber estadística de antemano: qué hay escrito en una fila de una tabla y cómo describir muchos números. Después, el azar, la muestra y la pregunta de si podemos fiarnos de un número. Después, el lugar: los vecinos, las superficies entre los puntos, los sucesos en el mapa. Y al final, los modelos sobre el mapa y su comprobación honesta, justo hasta donde lo necesita el proyecto Pajares. Trabajaremos en Python, con datos reales de Asturias: abiertos (el inventario forestal, los focos de incendio detectados por satélite y el modelo digital del terreno) y las llamadas al servicio 112, obtenidas por solicitud.

Cómo son las lecciones y cómo trabajar con ellas, en la página siguiente.

## Fuentes

- MITECO, Cuarto Inventario Forestal Nacional, Asturias, tabla 926 «Media del incremento anual de altura por formación arbolada, especie, clase diamétrica, altitud y exposición»: *Fagus sylvatica*, 341 filas, 3285 árboles; crecimiento medio anual en altura ponderado por el número de árboles: 0,117 m (recalculado el 07/12/2026, archivo `33-926.xls`).
- IGN/CNIG, PNOA, «Especificaciones técnicas — vuelo LiDAR», 2012, apartado 2.2, puntos s, t, v: RMSEz ≤ 0,20 m; en zonas de vegetación cerrada y de laderas empinadas se admiten errores de hasta 3 × RMSE; diferencia de altura entre pasadas ≤ 0,40 m.

---
title: "Parte I. Los datos y cómo mirarlos"
---

(es-p1-map-lesson)=
## Esquema de la parte

### Dónde lo dejamos

El proyecto tiene una pregunta: dónde caerá el bosque sobre las líneas en un temporal, y de qué números podemos fiarnos. Ya hemos visto cómo engaña un solo número: 679 clientes en la noticia y 687 si sumamos las partes.

### Qué queremos saber

Por dónde empieza el trabajo con cualquier conjunto de datos y qué vamos a hacer en esta parte.

**La idea principal: antes de calcular nada, hay que saber qué hay en los datos.** Igual que antes de un levantamiento comprobamos el instrumento y los puntos de partida.

Esta parte tiene cinco capítulos. Cada uno responde a una pregunta sobre los datos. Ahora vamos a hacerle las cinco preguntas a una tabla real, con palabras, sin código.

### Datos de partida

En esta parte trabajamos con dos tablas del proyecto.

| Tabla | Archivo | Qué contiene | De dónde sale |
|---|---|---|---|
| Apoyos | `towers.csv` | 33 apoyos de las líneas de 400 kV junto al Puerto de Pajares; 28 columnas | proyecto Pajares: la posición de los apoyos procede de OpenStreetMap y se ha revisado con la ortofoto y el lidar del PNOA |
| Llamadas al 112 | `sepa_112_trees_powerlines_2012_2026.csv` | 32 847 filas, 5 columnas; del 15/06/2012 al 19/11/2026 | Servicio de Emergencias del Principado de Asturias (SEPA) – 112 Asturias, extracción del 19/11/2026 |

Esta es la primera fila de la tabla de llamadas, tal como está escrita en el archivo:

```text
15/06/2012;Villayón;ONETA;Caída de árbol;1
```

Tiene cinco valores: fecha, municipio, localidad, tipo de incidencia y un número. En la tabla hay cinco tipos de incidencia:

1. «Caída de árbol»;
2. «Árbol o rama sobre vía o vehículo»;
3. «Árbol o rama sobre tendido eléctrico»;
4. «Caída de tendido eléctrico o poste»;
5. «Falta de suministro eléctrico».

### Cinco preguntas a la tabla

**Pregunta 1. ¿Qué es una fila?**

Parece que una fila es una llamada. No lo es. Una fila es un día, un lugar y un tipo de incidencia. Y el último valor dice cuántas incidencias de ese tipo hubo.

Por eso hay 32 847 filas, pero 35 461 incidencias en total. Si contáramos las filas, nos equivocaríamos en 2614.

Este es el primer capítulo: abrir la tabla y entender qué significa cada fila y cada columna.

**Pregunta 2. ¿Cómo sacamos de la tabla lo que necesitamos?**

Casi nunca necesitamos la tabla entera. Necesitamos, por ejemplo, solo las incidencias «Árbol o rama sobre tendido eléctrico» del municipio de Lena, por años. Para eso hay que saber seleccionar filas, agruparlas, contarlas y unir una tabla con otra.

Aquí nos espera también una trampa. El 112 advierte de que una misma incidencia puede aparecer a la vez en varios tipos. Cae un árbol, rompe el cable y se va la luz: son tres filas sobre un mismo suceso. Por eso, las incidencias reales no son 35 461, sino algo entre 25 908 y 35 461.

Este es el segundo capítulo.

**Pregunta 3. ¿Cómo lo miramos?**

Treinta mil filas no se pueden leer a ojo. Un gráfico muestra lo que en la tabla no se ve: en qué años hay muchas incidencias y en cuáles pocas. Un mapa muestra dónde. Pero tanto el gráfico como el mapa se pueden hacer de forma que engañen.

Este es el tercer capítulo.

**Pregunta 4. ¿De dónde salen estos datos y qué no ven?**

En la tabla está el tipo «Falta de suministro eléctrico». Pero solo recoge los casos en los que alguien llamó al 112. Si se fue la luz y nadie llamó al 112, en la tabla no aparece. Así que no es una lista de todos los cortes de suministro.

Y otra cosa: son llamadas, no daños comprobados. Nadie fue a confirmar cada árbol caído.

Este es el cuarto capítulo: cualquier conjunto de datos tiene cosas que no ve.

**Pregunta 5. ¿Con qué número lo describimos?**

¿Cuántas incidencias hay en un día normal? ¿Y en un día de temporal? Para responder, necesitamos dos números: cuál es el valor habitual y cuánto se dispersan los valores. Así podremos distinguir un día normal de uno que no lo es.

Este es el quinto capítulo. En él aparecerá también un número que nos acompañará durante todo el libro: la medida del error al comparar dos levantamientos del relieve.

### Qué ha salido

Todavía no hemos calculado nada, pero ya sabemos cuatro cosas importantes sobre la tabla de llamadas:

1. una fila no es una llamada;
2. la suma de incidencias está inflada, porque un mismo suceso aparece en varios tipos;
3. «Falta de suministro eléctrico» no son todos los cortes;
4. una llamada no es un daño comprobado.

Cada una de ellas habría cambiado el resultado si nos hubiéramos puesto a calcular directamente.

Esto es lo que obtendremos al final de cada capítulo:

| Capítulo | Pregunta a los datos | Resultado para el proyecto |
|---|---|---|
| Cómo abrir cualquier conjunto de datos | qué hay en la tabla | la tabla de apoyos con la descripción de cada columna |
| Las tablas en el trabajo | cómo sacar lo que necesitamos | las llamadas al 112 por años y municipios |
| El gráfico y el primer mapa | cómo mirarlo | el mapa de llamadas al 112 |
| De dónde salen los datos | qué no ven los datos | la lista de limitaciones de nuestros datos |
| Los números: centro y dispersión | con qué número describirlo | el error al comparar dos levantamientos del relieve |

### Tus datos

Las mismas cinco preguntas sirven para cualquier tabla: una libreta de campo, una lista de sondeos, una descarga del catastro. Lo mejor es empezar por la primera: qué es una fila.

### Resumen

- **Fila de una tabla:** un registro. Qué significa exactamente hay que averiguarlo antes de calcular. Ejemplo: en la tabla de llamadas, una fila es un día, un lugar y un tipo de incidencia, no una llamada.
- **Columna:** una propiedad registrada para cada fila. Ejemplo: la fecha, el municipio, el número de incidencias.
- **Lo esencial:** primero, las cinco preguntas a los datos; después, el cálculo.

### Ejercicio

Le hacemos las mismas cinco preguntas a la tabla de apoyos. Tiene 33 filas. Entre sus columnas están el nombre del apoyo, las coordenadas, la altura del apoyo y la pendiente del terreno bajo él. Respondemos con palabras a la primera y a la cuarta pregunta:

1. ¿Qué es una fila?
2. ¿Qué puede no ver esta tabla? Pista: la posición de los apoyos procede de OpenStreetMap, y ese mapa lo dibujan voluntarios.

[Respuesta](#es-p1-map)

### La pregunta que queda abierta

Hemos hablado de las tablas con palabras. ¿Cómo abrimos la tabla de apoyos en el ordenador y vemos sus filas y columnas?

### Notas y fuentes

1. Servicio de Emergencias del Principado de Asturias (SEPA) – 112 Asturias. Incidencias con árboles y líneas eléctricas, 2012–2026. Extracción del 19/11/2026; descripción de los datos en el informe que acompaña a la extracción del SEPA.
2. Proyecto Pajares, tabla de apoyos de las líneas de 400 kV junto al Puerto de Pajares, 17/10/2026. © OpenStreetMap contributors; «PNOA cedido por © Instituto Geográfico Nacional».

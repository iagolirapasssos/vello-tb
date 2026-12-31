# MoS₂, MoSe₂, WS₂ y WSe₂: las bandas y la luz de un artículo de 2016, calculadas de nuevo

> En 2016, J. Á. Silva-Guillén, P. San-Jose y R. Roldán publicaron parámetros tight binding para cuatro semiconductores de una capa y calcularon la luz que absorben [@silva2016]. Aquí las tablas de aquel artículo entran en VelloTB tal como están impresas. Las bandas coinciden, un número de la tabla parece tener una errata, y la altura de la absorción no coincide.

[[downloads]]

**El original:** [J. Á. Silva-Guillén, P. San-Jose y R. Roldán, *Electronic Band Structure of Transition Metal Dichalcogenides from Ab Initio and Slater–Koster Tight-Binding Model*, Appl. Sci. **6**, 284 (2016)](https://doi.org/10.3390/app6100284), publicado con la licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). El modelo, los parámetros y las conclusiones son de los autores, y a ellos corresponde el crédito. **Esta página no es investigación nueva. Existe solo para mostrar la precisión de la herramienta.** Para usar el modelo en un trabajo, cite el artículo de ellos.

Los gráficos, los textos y el código son nuestros. Donde dice “artículo” en una curva, leímos los puntos de la Fig. 5 del original.

## 1. El resultado en una tabla

[[table:summary]]

[[projects]]

## 2. El modelo

Cada capa tiene un plano de metal (Mo o W) entre dos planos de azufre o selenio. Entran los cinco orbitales d del metal y los tres orbitales p de cada uno de los otros dos átomos: once en total.

El espejo en el plano del metal divide los once en dos grupos que no se mezclan. El grupo de seis contiene la valencia y la conducción:

[[eq:basis]]

El artículo escribe la matriz en bloques, con los enlaces entre metal y calcógeno, y entre átomos iguales en celdas vecinas:

[[eq:blocks]]

[[eq:parts]]

Las matrices $t_i$ salen de siete integrales de Slater y Koster [@slater1954]: $V_{pd\sigma}$, $V_{pd\pi}$, $V_{dd\sigma}$, $V_{dd\pi}$, $V_{dd\delta}$, $V_{pp\sigma}$ y $V_{pp\pi}$. VelloTB usa las mismas siete, más las cinco energías de cada material, y arma la matriz de once orbitales entera, vecino por vecino. No usa las fórmulas ya hechas del apéndice, así que sirve de comprobación independiente.

@@ En la IDE: **Modelo > Elegir modelo**, y busque *11 orbitals (Silva-Guillen)*. En un programa se llaman `mos2-sk`, `mose2-sk`, `ws2-sk` y `wse2-sk`.

## 3. Las bandas

[[fig:bands]]

Los cuatro tienen el gap directo en K, como dice el artículo. El espín-órbita entra en cada átomo:

[[eq:soc]]

Separa las dos bandas de valencia en K, mucho más en el tungsteno que en el molibdeno:

[[table:gaps]]

## 4. Qué orbitales forman cada banda

El artículo insiste en un punto: no basta con acertar las energías, hay que acertar también de qué orbitales está hecho cada estado. La parte de cada orbital es

[[eq:share]]

Los valores del modelo en el artículo están entre paréntesis. $d_2$ suma $d_{xy}$ y $d_{x^2-y^2}$, y $d_0$ es $d_{3z^2-r^2}$:

[[table:shares]]

La mayor diferencia es de {{share}}, en WSe₂. En los otros tres, los números son los del artículo.

## 5. Un número cambiado en WS₂

La Tabla 2 del artículo trae $V_{pd\sigma}=7{,}911$ eV para WS₂. En los otros tres materiales el valor está entre 3,7 y 5,8 eV. Con 7,911 el modelo no devuelve ni los resultados del propio artículo:

[[table:misprint]]

[[fig:misprint]]

Con 4,911 todo encaja. La primera cifra debió de cambiarse en la impresión. La versión en arXiv trae el mismo 7,911, y no pudimos preguntar a los autores. El modelo `ws2-sk` de VelloTB usa 4,911.

## 6. La luz

La conductividad dice cuánta luz absorbe la capa en cada energía. Es la fórmula de Kubo, como en el artículo, con la suma hecha sobre los dos espines:

[[eq:light]]

Cerca del gap sube en dos escalones. El primero, A, viene de la banda de valencia de arriba; el segundo, B, de la de abajo, separada por el espín-órbita:

[[fig:steps]]

Aquí cada curva del artículo se multiplicó por un número, escrito junto al título, para poder comparar las formas. Las ondulaciones de nuestras curvas en los escalones vienen de la malla de puntos $\mathbf k$, que es finita. Las posiciones de los escalones coinciden:

[[table:onsets]]

## 7. La altura no coincide

Sin el ajuste de escala, la diferencia es grande:

[[fig:heights]]

Los picos principales aparecen en energías parecidas, porque dependen solo de las bandas. Pero nuestra conductividad es mayor, por un factor que va de cerca de 2, en los picos, a cerca de 15, y cambia de un material a otro.

Comprobamos nuestra altura de dos maneras.

**Con la teoría.** Cerca del gap, los electrones en K se comportan como partículas de Dirac con masa, y la altura del primer escalón no depende del material. Son dos valles, con un espín en cada uno, y en el borde la absorción es el doble de la del grafeno por cono:

[[eq:step]]

Nuestro primer escalón está entre {{low}} y {{high}} $e^2/h$. Es un poco más, como se espera cuando las bandas no son conos perfectos. El del artículo está entre 0,1 y 0,4.

**Con un DFT propio.** Calculamos MoS₂ con DFT, sin usar tight binding. Un poco por encima del gap la conductividad da {{dft}} $e^2/h$, y el modelo da {{sk}}, los dos sin espín-órbita. En el artículo, después del segundo escalón, está cerca de 0,9. Los detalles están en [otra página](../../light/es/).

Nuestra altura queda por encima del DFT, pero en la misma escala que él y que la teoría. Por eso confiamos en ella. No sabemos de dónde viene la del artículo. Puede ser una cuestión de unidades o de la escala del gráfico, y solo los autores pueden responder. Sus conclusiones sobre los escalones no dependen de eso.

## 8. Cómo reproducirlo en la IDE

Abra la [IDE](https://iagolirapasssos.github.io/vello-tb/) y siga la línea del resultado que quiere. Lo que no está en la tabla puede quedar como viene.

| Resultado | Abra | Active | Desactive |
|---|---|---|---|
| Bandas y luz de WS₂ (secciones 3 y 6) | **Nuevo > Luz en WS2** | Ya viene listo: espín-órbita, Bandas y Luz hasta 3,5 eV, con 351 puntos, ancho 0,02 eV, malla 4 veces la principal y solo la polarización en x | El resto ya viene desactivado |
| Otro material | El mismo proyecto. En **Modelo > Elegir modelo**, busque el material y pulse **También su material** | Compruebe que **Modelo > Física a incluir > Acoplamiento espín-órbita** y **Estudio > Luz** siguen activados | El resto |
| Gap sin espín-órbita (sección 3) | El mismo proyecto | Bandas | **Modelo > Física a incluir > Acoplamiento espín-órbita** |
| Parte de cada orbital (sección 4) | El mismo proyecto | **Estudio > Bandas > Opciones > Colores de las bandas: Cada orbital** | Espín-órbita |
| El número impreso, 7,911 (sección 5) | El mismo proyecto. En **Modelo > Hoppings > S-W**, escriba 7.911 en “pd sigma” | Bandas | Espín-órbita |

Después pulse **Correr**. El gráfico de la luz está en **Resultados**, en unidades de $e^2/4\hbar$. Para pasar a $e^2/h$, multiplique por $\pi/2$.

## 9. El código

[[code:short]]

@@ Este programa corre en la pestaña **VelloScript** de la IDE y en el computador.

El programa que hizo todos los números de la página es [papers/tmd.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/tmd.velo): `npx velo run --release papers/tmd.velo bands` y `npx velo run --release papers/tmd.velo light MoS2`.

## 10. Lo que esta comparación muestra y lo que no

- **Muestra** que la matriz armada vecino por vecino da las mismas bandas y los mismos orbitales que las fórmulas del artículo.
- **Muestra** que la posición de los escalones A y B sale bien.
- **No muestra** el espectro medido. En estos materiales el electrón y el hueco se atraen mucho, y la luz se absorbe en picos por debajo del gap, los excitones. Ni el artículo ni esta cuenta los incluyen.
- **El gap es el del DFT**, menor que el verdadero, porque los parámetros se ajustaron a él.

[[references]]

# Gaps de 30 moléculas orgánicas: medidos, DFT y tight binding

> En 2016, J. C. S. Costa y colaboradores midieron con luz el gap de 28 moléculas usadas en OLED, celdas solares y transistores, y las compararon con DFT [@costa2016]. Aquí las mismas moléculas se calculan con el Hückel extendido que ya viene en VelloTB, sin cambiar el programa y sin ajustar nada. El modelo acierta casi todas las tendencias y falla en el valor del gap.

[[downloads]]

**El original:** [J. C. S. Costa, R. J. S. Taveira, C. F. R. A. C. Lima, A. Mendes y L. M. N. B. F. Santos, *Optical band gaps of organic semiconductor materials*, Opt. Mater. **58**, 51 (2016)](https://doi.org/10.1016/j.optmat.2016.03.041). Las medidas, los cálculos DFT y las conclusiones son de los autores, y a ellos corresponde todo el crédito. **Esta página no es investigación nueva. Existe solo para mostrar la precisión de la herramienta, con los errores a la vista.** Para hablar del tema, cite el artículo de ellos.

No se copió ninguna figura del original. Los dibujos y los textos son nuestros. Los valores “medidos” y de DFT se citan de las Tablas 2 a 5 del artículo.

## 1. El resultado en una tabla

[[table:trends]]

**En una frase:** de las diez tendencias de la tabla, ocho aparecen, y el gap sale en promedio {{miss}} eV por debajo del medido.

Es lo esperado de este método. El Hückel extendido se hizo para mostrar formas y tendencias [@hoffmann1963]. El propio programa avisa, en el texto del modelo, que el gap puede fallar en 1 eV o más.

## 2. Lo que mide el artículo

Cada sustancia se disolvió en cloroformo, y el espectro muestra qué luz absorbe. El gap óptico viene de la longitud de onda en que empieza la absorción:

[[eq:edge]]

Son cuatro familias:

- **Oligoacenos:** anillos de benceno fusionados en línea, del naftaleno al pentaceno, y el rubreno.
- **Oligotiofenos:** cadenas de dos a seis anillos con azufre. En las α los anillos se unen al lado del azufre, en las β no.
- **Trifenilaminas:** nitrógenos con tres anillos, usadas para transportar cargas positivas.
- **Quinolinatos:** tres ligandos alrededor de Al, Ga o In. El Alq₃ es la molécula clásica de los OLED.

El pentaceno y el α-6T no se disuelven lo suficiente. Del pentaceno el artículo cita el valor medio de películas, y del α-6T solo el de DFT.

## 3. Las moléculas

El artículo guarda las geometrías en el material suplementario, que no usamos. Las de aquí son nuestras, relajadas con otro programa, GFN2-xTB [@bannwarth2019]. El archivo de cada una está en [papers/molecules](https://github.com/iagolirapasssos/vello-tb/tree/main/papers/molecules), y el programa que las hizo en [papers/organic-shapes.py](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/organic-shapes.py).

La forma importa. Con una geometría más simple, de campo de fuerzas, los gaps de las 21 moléculas sin metal cambian en promedio 0,18 eV, y hasta 0,4 eV en el peor caso. Es menos que el error del modelo, pero no es cero.

[[projects]]

## 4. El modelo

Cada átomo aporta sus orbitales s y p, y los niveles de la molécula salen de la misma ecuación que el resto del programa:

[[eq:secular]]

Los orbitales tienen una forma simple, con un número $\zeta$ y una energía $E_i$ para cada uno. El overlap es una integral, que el programa resuelve:

[[eq:orbital]]

El hopping es proporcional al overlap, por la regla de Wolfsberg y Helmholz [@wolfsberg1952] en la forma de Ammeter y colaboradores [@ammeter1978]:

[[eq:helmholz]]

con $K=1{,}75$, el valor de Hoffmann. Las energías y los $\zeta$ son la tabla general del método, la misma para cualquier molécula. El gap es la distancia entre el último nivel lleno y el primero vacío:

[[eq:gap]]

Como control, ocho de las moléculas se calcularon también con el Hückel extendido de RDKit, otro programa. Los gaps coinciden hasta 0,0004 eV. Así que los errores de abajo son del método, no de un fallo en la cuenta.

## 5. Todos los gaps

[[fig:ladder]]

[[table:all]]

El modelo queda por debajo de lo medido en todas las moléculas. La correlación con los {{known}} valores conocidos es {{like}}. La del DFT del artículo es {{dft_like}}, y falla hacia el otro lado: queda en promedio {{dft_over}} eV por encima del gap óptico.

## 6. El tamaño de la molécula

Cuanto mayor es la molécula, más se reparten los electrones y menor es el gap. El artículo lo muestra en dos familias, y el modelo también:

[[fig:chain]]

- **Tiofenos:** la curva tiene la forma correcta. El orden de las seis medidas, con las α y las β juntas, sale igual.
- **Acenos:** el orden también sale bien, pero la curva queda {{acenes}} eV por debajo, el peor desvío entre las familias.
- **Solo para carbono:** el modelo `graphene-pz-strain`, hecho para el grafeno, tiene un orbital por átomo y hoppings que siguen el largo de cada enlace. En los acenos queda {{stretched}} eV por debajo de lo medido, mejor que el modelo general. No tiene parámetros para el azufre ni los metales, y no está pensado para estas moléculas con nitrógeno.

## 7. La comparación con el pico de la luz

La Fig. 6 del artículo pone el gap de DFT frente a la energía del último pico de absorción. Rehicimos el gráfico con los dos cálculos:

[[fig:peaks]]

Los puntos del DFT caen cerca de la línea. Los nuestros siguen la misma dirección, unos {{peak}} eV por debajo, y se dispersan más: la distancia va de {{peak_least}} a {{peak_most}} eV.

## 8. Dónde falla el modelo

**Los grupos nitro.** En el artículo el nitro casi no cambia el gap. En nuestro cálculo cae de {{al}} a {{alno2}} eV en el aluminio, y a {{inno2}} eV en el indio. El motivo aparece en el primer nivel vacío: el {{nitro}} % está en los grupos nitro. La explicación probable es que la tabla general da al oxígeno y al nitrógeno energías demasiado bajas para ese grupo, y el modelo no deja que la carga se redistribuya para corregirlo.

**El cambio de metal.** El gap medido baja un poco de Al a Ga y a In: 2,79, 2,76 y 2,74 eV. El nuestro sube: {{al}}, {{ga}} y {{in}} eV. El DFT del artículo también sube: 3,07, 3,14 y 3,28 eV. En nuestro cálculo los metales casi no participan en los dos niveles del borde, con un {{metal}} % de cada uno como máximo. Solo actúan al mover los ligandos. Son diferencias de centésimas de eV, menores que el error del método.

**El bromo.** El gap medido del Al(qBr)₃ es 0,04 eV mayor que el del Alq₃. El nuestro es menor. La diferencia medida también es muy pequeña.

**El valor del gap.** El modelo trata cada electrón solo, con hoppings generales. Además, lo que mide la luz no es la distancia entre dos niveles. El electrón y el hueco se atraen, y el gap óptico es menor que la distancia entre los niveles de una teoría que incluya la repulsión entre los electrones [@bredas2014]:

[[eq:exciton]]

Ni el DFT B3LYP [@becke1993] ni el Hückel extendido calculan $E_{\text{bind}}$. Comparar cualquiera de los dos con la luz es una aproximación, y parte del acuerdo puede ser un error que tapa a otro.

## 9. Un número en la IDE

El $K$ de la regla (eq:helmholz) es un campo de la IDE. Con un $K$ mayor crecen todos los hoppings, y el gap también. Esto le pasa al error medio:

[[fig:setting]]

Con $K=1{,}9$ el error medio baja de {{miss}} a {{miss19}} eV, y en los tiofenos a {{thio19}} eV. Eso es un ajuste: elegimos el número mirando las medidas, y no vale como predicción. Tampoco lo resuelve todo. Los acenos siguen {{acenes19}} eV por debajo, y piden un $K$ mayor que el de los tiofenos. Ningún valor sirve para las cuatro familias.

@@ En la IDE: **Modelo > Hoppings > K**. El valor inicial es 1,75.

## 10. El color

El programa también calcula qué luz absorbe la molécula, a partir de los niveles:

[[eq:light]]

[[fig:light]]

El color va hacia el rojo cuando la molécula crece, como en las Figs. 4 y 5 del artículo. Pero no son las curvas medidas. Los picos quedan desplazados hacia energías menores. También faltan las ondulaciones del antraceno y del tetraceno, porque vienen de las vibraciones de la molécula, que no entran en esta cuenta.

## 11. Cómo reproducirlo en la IDE

Abra la [IDE](https://iagolirapasssos.github.io/vello-tb/) y siga la línea del resultado que quiere. Lo que no está en la tabla puede quedar como viene.

| Resultado | Abra | Active | Desactive |
|---|---|---|---|
| Gap y absorción de una molécula (secciones 4 a 6 y 10) | **Nuevo > Antraceno**, **Tertiofeno** o **Alq3** | Ya viene listo: Luz hasta 6 eV con polarización en x, y y z, y Estados en los átomos | Energía total ya viene desactivada |
| Las otras 27 moléculas | **Estructura > Archivos > Abrir XYZ, CIF, POSCAR**, con un archivo de [papers/molecules](https://github.com/iagolirapasssos/vello-tb/tree/main/papers/molecules). En **Modelo > Elegir modelo**, *Any element, from its orbitals (extended Hückel)* | **Estudio > Luz: Sí**, con x, y y z marcados, y **Estados en los átomos: Sí** | **Energía total** |
| Parte del nitro en el primer nivel vacío (sección 8) | Una de las moléculas con nitro, como arriba | **Estados en los átomos**, vistos en Γ | El resto |
| Gap con K = 1,9 (sección 9) | Cualquiera de ellas | **Modelo > Hoppings > K**, con 1,9 | El resto |
| Error medio en función de K (sección 9) | Solo en el computador | `npx velo run --release papers/organic.velo setting` | – |

Después pulse **Correr**. El gap aparece arriba en **Resultados**.

## 12. El código

Un programa corto, con la molécula entera escrita átomo por átomo:

[[code:short]]

@@ En la IDE: **Nuevo > Antraceno**, **Tertiofeno** o **Alq3**, y luego **Correr**. Para otra molécula, abra un archivo XYZ en **Estructura > Archivos** y elija **Any element, from its orbitals (extended Hückel)** en **Modelo**.

El programa que hizo todos los números de la página es [papers/organic.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/organic.velo).

## 13. Lo que esta comparación muestra y lo que no

- **Muestra** que un modelo general, sin ningún ajuste, ordena bien las moléculas de una misma familia.
- **Muestra** que el tamaño de la molécula, la forma α o β y la torsión quedan bien descritos.
- **No muestra** que el modelo dé el gap de una molécula nueva. Un error de 0,6 eV es la diferencia entre absorber luz azul y absorber luz amarilla.
- **No sirve** para comparar metales, ni para grupos que atraen mucha carga, como el nitro.
- **Para un valor fiable**, use DFT dependiente del tiempo o la medida.

[[references]]

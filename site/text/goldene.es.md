# Goldene y sus cintas: un artículo de DFT repetido con tight binding

> El goldene es una lámina de oro de un átomo de espesor. En octubre de 2026, F. M. de Vasconcelos y colaboradores calcularon con DFT las propiedades de las nanocintas que se cortan de ella [@vasconcelos2026]. Aquí todas las figuras y tablas de aquel trabajo se calculan de nuevo con VelloTB.

[[downloads]]

**El original:** [F. M. de Vasconcelos, K. A. L. Lima, P. V. Silva, E. C. Girão, A. C. Dias, D. S. Galvão y L. A. R. Junior, *Electronic, structural and magnetic properties of goldene nanoribbons*, arXiv:2610.30010 (2026)](https://arxiv.org/abs/2610.30010). Las ideas, las estructuras, los cálculos DFT y las conclusiones sobre el material son de los autores, y todo el crédito es suyo. **Esta página no es investigación nueva. Existe solo para mostrar la precisión de la herramienta.** Para hablar del goldene, cite su artículo.

No se copió ninguna figura del original. Los dibujos, las curvas y los textos son nuestros. Los puntos marcados como “DFT” son valores que leímos de los gráficos del artículo, para que usted vea la diferencia.

## 1. El resultado en una tabla

[[table:summary]]

El artículo usa DFT, con el programa SIESTA, y no trae parámetros de tight binding. Por eso hubo un ajuste, y la última columna dice qué entró en él. La prueba de verdad son las filas con “no”: anchos que el modelo nunca vio quedan, en promedio, a {{free}} eV o menos de las curvas del artículo.

## 2. Las estructuras

El goldene es una red triangular: cada átomo tiene seis vecinos, a 2,59 Å. Las cintas tienen dos cortes. En N-A, armchair, N cuenta las líneas de átomos y el borde es recto. En N-Z, zigzag, el borde entra y sale.

[[fig:structures]]

[[projects]]

Este es el código completo de las estructuras, en VelloScript. Con `goldene()`, `armchair(n)` y `zigzag(n)` salen la lámina y las 29 cintas del artículo:

[[code:structures]]

@@ En la IDE, la pestaña **VelloScript** acepta este código, y **Nuevo proyecto** ya trae cuatro de estas estructuras. Las geometrías son ideales: el artículo no trae una tabla con sus posiciones relajadas.

## 3. El modelo

Cada átomo de oro entra con nueve orbitales, 6s, 6p y 5d, y once electrones. Las bandas salen de la ecuación de siempre, con overlap:

[[eq:secular]]

Los hoppings y los overlaps siguen la forma de Mehl y Papaconstantopoulos [@mehl1996], una para cada uno de los diez tipos de enlace $\gamma$ ($ss\sigma$, $pd\pi$, $dd\delta$ y así sucesivamente):

[[eq:pairs]]

La energía de cada orbital depende de cuántos vecinos tiene el átomo, y por eso el borde es distinto del medio:

[[eq:onsite]]

Se usan dos conjuntos de números:

- **`gold-nrl`**, publicado en 1996 para el oro macizo [@mehl1996]. No se cambió nada. Da energías totales y se usa en la sección 4.
- **`goldene`**, hecho aquí. Partimos de los números de 1996 y los cambiamos para que las bandas pasen por los puntos leídos del artículo, en cuatro cintas y en la lámina:

[[eq:fit]]

El segundo término impide que los números se alejen mucho de los originales. Entraron las cintas 3-A, 6-A, 4-Z y 8-Z. Las otras 25 son predicciones.

@@ Los dos están en la lista de modelos de la IDE y en `tb.MODELS`. El segundo solo vale para oro plano: no da energías ni sirve para el oro macizo.

## 4. Energía de cohesión

Es la energía que gana cada átomo al formarse la estructura:

[[eq:cohesive]]

El modelo de 1996 da {{cohesion}} eV por átomo para la lámina, y el artículo da −4,66 eV. El valor absoluto no coincide: los métodos son distintos, y la energía del átomo aislado pesa mucho en él. La comparación útil es cuánto más cuesta cada cinta que la lámina:

[[fig:energy]]

- **Armchair:** la curva de 1996 sigue la del artículo en todos los anchos, de {{a2}} eV en 2-A a {{a12}} eV en 12-A, sin ningún ajuste.
- **Zigzag impar:** también coincide, con {{z19}} eV en 19-Z.
- **Zigzag par:** aquí hay una diferencia. En el artículo, las cintas pares forman una segunda curva, mucho más alta, que casi no baja. En nuestro cálculo, pares e impares siguen una sola curva.

Con el costo repartido entre todos los átomos, una cinta ancha debería acercarse a la lámina, sea par o impar, y por eso esperábamos una sola curva. No sabemos de dónde viene la segunda. Solo los autores pueden responder.

## 5. La lámina

[[fig:sheet]]

La distancia media entre nuestras bandas y los puntos del artículo es {{sheet}} eV. Las bandas 5d quedan casi todas por debajo del nivel de Fermi, que es el cero de los gráficos, y una banda ancha de carácter 6s y 6p lo cruza. El goldene es un metal.

La densidad de estados suma los niveles, y la proyección usa la carga de Mulliken [@mulliken1955] de cada grupo $g$ de orbitales:

[[eq:dos]]

[[fig:surface]]

## 6. Cintas armchair

Todas son metálicas, como en el artículo. Las cintas 3-A y 6-A entraron en el ajuste, y 9-A y 12-A son predicciones.

[[fig:armchair-bands]]

Las densidades de estados de las mismas cuatro, con la parte de los orbitales 5d y 6s:

[[fig:armchair-dos]]

¿Dónde están los estados que conducen? El tamaño del círculo es el peso de cada átomo en los estados a menos de 0,05 eV del nivel de Fermi:

[[fig:armchair-local]]

La densidad 5d de un átomo del borde es más estrecha que la de un átomo del medio, porque tiene menos vecinos:

[[fig:armchair-places]]

La carga en cada orbital 5d viene de la misma cuenta, hasta el nivel de Fermi:

[[eq:mulliken]]

Los valores del artículo están entre paréntesis:

[[table:armchair]]

Los dos cálculos coinciden en lo principal: el borde tiene más electrones 5d que el medio. Nuestros totales son hasta 0,2 electrones mayores. La carga de Mulliken depende de la base usada, así que los números absolutos no tienen por qué coincidir.

## 7. Cintas zigzag

Aquí aparece el único gap claro: {{gap4}} eV en 4-Z, contra 0,77 eV en el artículo. En 8-Z es casi nulo, {{gap8}} eV contra 0,04 eV, y después desaparece.

[[fig:zigzag-bands]]

El gap según el ancho:

[[fig:gap]]

Las densidades de estados:

[[fig:zigzag-dos]]

En las dos cintas con gap, los círculos muestran los estados que lo rodean, a cada lado. En las otras, los del nivel de Fermi:

[[fig:zigzag-local]]

La densidad 5d del borde y del medio:

[[fig:zigzag-places]]

Y los electrones en cada orbital 5d, con los del artículo entre paréntesis:

[[table:zigzag]]

El código de las bandas, del nivel de Fermi y del gap:

[[code:bands]]

## 8. Espín

El artículo encuentra tres cintas magnéticas: 5-Z, 8-Z y 13-Z. Para repetirlo, el modelo necesita una energía de canje. Se añadió a la biblioteca la forma de Stoner [@stoner1938], en la que cada electrón siente el momento $m_i$ de su átomo:

[[eq:stoner]]

Tiene un solo parámetro. Usamos $I=1{,}62$ eV, el valor que da la energía magnética de 5-Z en el artículo:

[[eq:emag]]

[[fig:spin-bands]]

[[fig:spin-atoms]]

- **5-Z:** el momento sale {{m5}} μB por celda, igual al del artículo, con {{e5}} meV. El gap es {{down5}} eV en el espín abajo y {{up5}} eV en el espín arriba, contra 0,09 y 0,73 eV.
- **13-Z:** es magnética en los dos cálculos, pero nuestro momento es menor, {{m13}} μB contra 0,82 μB, y la energía también, {{e13}} meV contra −22,8 meV.
- **8-Z:** nuestro estado magnético existe, pero queda {{e8}} meV por encima del común. En el artículo queda 5,5 meV por debajo.
- **Lo que no coincide:** nuestro modelo también vuelve magnéticas 6-Z ({{e6}} meV), 15-Z ({{e15}} meV) y, por 1 o 2 meV, 10-Z y 20-Z. En el artículo no lo son.

[[table:spin]]

Un valor positivo quiere decir que el estado sin espín tiene menor energía. El asterisco marca las cuentas que no llegaron a converger por completo.

Los valores en juego son de pocos meV por celda, mucho menores que el error de las bandas. **Para el magnetismo, este modelo sirve como primera pista, y la palabra final es del DFT.**

[[code:spin]]

@@ En la IDE: **Modelo > Física a incluir > Hubbard U**, después **Cómo actúa > Canje I en el momento del átomo**. Viene apagado, y sin él nada cambia en los otros estudios.

## 9. Todos los anchos

Estas son las figuras del material suplementario. Primero las cintas armchair, de 2 a 12 líneas:

[[fig:armchair-all]]

Las zigzag, de 3 a 20 líneas, sin espín:

[[fig:zigzag-all]]

Y con espín, con el momento de cada una:

[[fig:spin-all]]

## 10. Cómo reproducirlo en la IDE

Abra la [IDE](https://iagolirapasssos.github.io/vello-tb/) y siga la línea del resultado que quiere. Lo que no está en la tabla puede quedar como viene.

| Resultado | Abra | Active | Desactive |
|---|---|---|---|
| La lámina (sección 5) | **Nuevo > Goldene** | Ya viene listo: Bandas, Densidad de estados y Estados en los átomos, camino `G-M-K-G` | El resto ya viene desactivado |
| Una cinta armchair (sección 6) | **Nuevo > Cinta armchair de goldene**, que es la 8-A | Bandas y Densidad de estados, camino `G-X` | El resto ya viene desactivado |
| Una cinta zigzag (sección 7) | **Nuevo > Cinta zigzag de goldene**, que es la 4-Z | Lo mismo | **Modelo > Física a incluir > Hubbard U**, que ya viene desactivado |
| Otro ancho (sección 9) | Pestaña **VelloScript**, con el código de la sección 2 y `armchair(12)` o `zigzag(20)` | Lo mismo | Lo mismo |
| Espín (sección 8) | **Nuevo > Cinta magnética de goldene**, que es la 5-Z | Ya viene listo: Hubbard U, *Canje I en el momento del átomo*, I = 1,62 eV, inicio ferromagnético, malla 48 × 1 × 1, ensanchamiento 0,01 eV | Para comparar con el estado sin espín, desactive el Hubbard U y corra de nuevo |
| Energía de cohesión (sección 4) | La misma cinta, con **Modelo > Elegir modelo > Gold spd with total energy (NRL)** | **Estudio > Energía total: Sí**, con *Modelo para las energías* en automático | Hubbard U |

Después pulse **Correr**. El momento magnético aparece arriba en **Resultados**. Los códigos completos están en [papers/goldene-structures.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/goldene-structures.velo), [goldene-bands.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/goldene-bands.velo) y [goldene-spin.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/goldene-spin.velo), los mismos que se muestran en las secciones 2, 7 y 8.

## 11. Qué muestra esta comparación y qué no

- **Muestra** que, con un ajuste a una lámina y cuatro cintas, el programa predice las bandas de cintas más anchas con un error medio de {{best}} a {{free}} eV. Cada cuenta lleva segundos en una computadora común.
- **No muestra** que tight binding sustituya a DFT. Aprende de él. Los números del ajuste llevan las elecciones del cálculo original.
- **Un segundo DFT también difiere.** Nuestro cálculo de la lámina con PBE y ondas planas, con el programa GPAW, dio bandas 5d de 0,6 a 0,9 eV más profundas que las leídas del artículo, con la misma forma. Los métodos usan bases y pseudopotenciales distintos. Es más que el error de nuestro ajuste.
- **Los puntos del artículo** se leyeron de imágenes, con un error de unos 0,02 eV en las bandas y 0,02 eV por átomo en la energía de cohesión.

Todo se puede repetir con [papers/goldene.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/goldene.velo), que hizo todos los números de esta página.

[[references]]

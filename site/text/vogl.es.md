# Dieciséis semiconductores con trece números cada uno: el modelo sp³s∗ de 1983

> En 1983, P. Vogl, H. P. Hjalmarson y J. D. Dow publicaron un modelo tight binding pequeño para el silicio y otros quince semiconductores [@vogl1983]. Todavía se usa. Aquí las tablas de aquel artículo entran en VelloTB tal como están impresas, y comprobamos si devuelven los números que el artículo promete.

[[downloads]]

**El original:** [P. Vogl, H. P. Hjalmarson y J. D. Dow, *A semi-empirical tight-binding theory of the electronic structure of semiconductors*, J. Phys. Chem. Solids **44**, 365 (1983)](https://doi.org/10.1016/0022-3697%2883%2990064-1). El modelo, los parámetros y las ideas son de los autores, y a ellos corresponde el crédito. **Esta página no es investigación nueva. Existe solo para mostrar la precisión de la herramienta.** Para usar el modelo en un trabajo, cite el artículo de ellos.

No se copió ninguna figura del original. Los gráficos, los textos y el código son nuestros, y los valores del artículo aparecen citados junto a los calculados.

## 1. El resultado en una tabla

[[table:summary]]

Las tablas del artículo son correctas, con una excepción: un signo cambiado en ZnTe, explicado en la sección 5. Las pocas diferencias vienen del propio modelo y no del programa: aparecen donde el artículo compara con otro cálculo y el modelo no llega hasta allí.

[[projects]]

## 2. El modelo

Cada átomo tiene cinco orbitales: s, tres p, y un s más alto, llamado s∗. Solo cuentan los cuatro vecinos más próximos. Con dos átomos en la celda, la matriz es de 10 por 10:

[[eq:bloch]]

El anión $a$ y el catión $c$ se unen por cuatro sumas de fases, una para cada combinación de signos de los vecinos:

[[eq:factors]]

VelloTB no usa estas fórmulas ya hechas. Suma vecino por vecino, para cualquier estructura, con las integrales de Slater y Koster [@slater1954]. El artículo escribe los hoppings ya sumados en los cuatro vecinos, así que hay que convertirlos:

[[eq:convert]]

Esta conversión es la única cuenta entre la Tabla 1 del artículo y nuestro modelo. Si estuviera mal, nada de lo que sigue coincidiría.

@@ En la IDE: **Modelo > Elegir modelo**, y busque los títulos con *sp3s∗ (Vogl)*. Están los dieciséis: C, Si, Ge, Sn, SiC, AlP, AlAs, AlSb, GaP, GaAs, GaSb, InP, InAs, InSb, ZnSe y ZnTe.

## 3. Por qué existe un s∗

Sin el s∗, el modelo acierta la valencia y falla en la conducción. En GaP el gap verdadero es indirecto: la menor energía vacía está en X. Un modelo sp³ con primeros vecinos la pone en Γ.

[[fig:excited]]

El s∗ queda por encima de todo y empuja hacia abajo los niveles p de la conducción cerca de X y de L. El gap de GaP pasa de {{gap_sp3}} eV, directo, a {{gap_sp3s}} eV, en X. Los propios autores dicen que el s∗ es un artificio, hecho para acertar los bordes de la conducción con pocos números.

## 4. De dónde salen los números

El artículo resuelve las cuentas al revés. Las energías conocidas en Γ y en X dan los hoppings. Dos ejemplos:

[[eq:fits]]

Las diferencias entre los dos átomos vienen de las energías de los átomos libres:

[[eq:levels]]

Por eso el modelo devuelve casi exactamente las energías usadas en el ajuste. La comprobación completa, con las energías medidas desde el tope de la valencia:

[[table:levels]]

- **Γ, los dieciséis:** iguales a la Tabla 2 en todos los casos, con las mismas dos cifras.
- **X, conducción, compuestos:** también iguales. Es lo que ajusta el s∗.
- **X, valencia (X₁ y X₃):** aquí nuestro cálculo con s∗ queda hasta {{valence}} eV por debajo de la Tabla 2. Sin el s∗ la concordancia es exacta. El artículo ajusta estos niveles en el modelo sp³ y después añade el s∗ sin rehacer la cuenta.
- **X, conducción, C, Si, Ge y Sn:** la Tabla 2 trae {{si_table}} eV para el silicio, y el modelo da {{si_x}} eV en X. El número impreso no es la energía en X. Está cerca del mínimo de la conducción, que en el silicio está en el camino entre Γ y X: {{si_low}} eV, al {{si_at}} % del camino.

[[fig:silicon]]

## 5. Un signo cambiado en ZnTe

En la Tabla 1, la energía s del zinc en ZnTe aparece como 0,9350 eV. Con ese valor el modelo no devuelve las energías de la propia Tabla 2. Con −0,9350 sí: Γ₁ en −13,31 y 2,56 eV, como está impreso. Casi con certeza falta un signo menos en la página. El modelo `znte-sp3s` de VelloTB usa el valor negativo.

Con el signo correcto queda una diferencia en ZnTe: X₃ de la conducción da {{znte}} eV, y la tabla trae 6,94 eV. El artículo pone en cero uno de los acoplamientos del s∗ en este caso, y entonces nada puede llevar el nivel hasta allí.

## 6. La densidad de estados de GaP

[[fig:dos]]

Las tres regiones de la valencia aparecen: la banda s del fósforo, de −13 a −10 eV, el pico en −7 eV y la parte p, ancha, hasta el tope. El artículo muestra la misma división y la compara con medidas de fotoemisión.

## 7. La ley del inverso del cuadrado

Los hoppings cambian poco de un material a otro cuando cada uno se multiplica por el cuadrado de la longitud del enlace $d$, regla que viene de Harrison [@harrison1999]:

[[eq:scaling]]

[[fig:scaling]]

Las líneas son las medias que da el artículo. El carbono, el SiC y los compuestos de zinc son los que más se apartan.

## 8. El modelo universal

Si los hoppings solo dependen de $d$, y las energías solo de los átomos, se puede armar un semiconductor sin ajustarle nada. Falta una regla para las sumas:

[[eq:sums]]

[[fig:universal]]

El modelo universal de GaP acierta la forma de la valencia. La conducción sale mal: el gap es de {{gap_universal}} eV en vez de {{gap_sp3s}}. El artículo dice lo mismo: sirve para comparar materiales y no para gaps.

La comparación interesante es el tope de la valencia medido desde el vacío, que en el modelo tiene fórmula cerrada:

[[eq:top]]

[[fig:tops]]

La diferencia entre dos materiales dice cuánto salta la banda en la unión entre ellos:

[[table:offsets]]

Tres de los cinco valores quedan a 0,02 eV o menos de los del artículo, y los otros dos a 0,08 eV. Los nuestros no usan nada más que la ecuación (eq:top) y las Tablas 2 y 3. La causa probable de las diferencias es la lectura: el artículo indica tomar estos valores de un gráfico.

## 9. Cómo reproducirlo en la IDE

Abra la [IDE](https://iagolirapasssos.github.io/vello-tb/) y siga la línea del resultado que quiere. Lo que no está en la tabla puede quedar como viene.

| Resultado | Abra | Active | Desactive |
|---|---|---|---|
| Bandas de GaP (sección 3) | **Nuevo > Fosfuro de galio (Vogl)** | Ya viene listo: Bandas, y Densidad de estados con ancho 0,12 eV | Luz, Energía total y Conductancia ya vienen desactivadas |
| Bandas sin el s∗ | El mismo proyecto. En **Modelo > Hoppings > P-Ga**, escriba 0 en “s∗p sigma” y “ps∗ sigma” | Bandas | El resto |
| GaAs u otro de los dieciséis | **Nuevo > Arseniuro de galio (Vogl)**, o **Modelo > Elegir modelo > También su material** | Bandas; en **Estudio > Puntos k**, camino `L-G-X-K-G` | Espín-órbita, en **Modelo > Física a incluir**: el modelo no la tiene |
| Energías en Γ y X (sección 4) | Cualquiera de los dieciséis | Bandas, con el camino `G-X`, y descargue la tabla del gráfico | El resto |
| Modelo universal (sección 8) | El proyecto de GaP. Cambie las energías en **Modelo > Orbitales de cada elemento** y los hoppings en **Hoppings** por los valores de las ecuaciones | Bandas y Densidad de estados | El resto |

Después pulse **Correr**. El gap y dónde está aparecen arriba en **Resultados**. Para guardar los números de cada curva, use el botón de descarga del gráfico.

## 10. El código

GaAs con los números del artículo escritos a mano. Péguelo en la pestaña **VelloScript** de la IDE, o córralo en su computador:

[[code:short]]

El programa que hizo todos los números de esta página, con los dieciséis materiales, es [papers/vogl.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/vogl.velo). Corre en pocos segundos con `npx velo run --release papers/vogl.velo`.

## 11. Lo que el modelo no hace

- **La valencia y la primera banda de conducción son la parte confiable.** Cuanto más alta la banda, menos significa.
- **No tiene espín-órbita.** El artículo da una tabla para añadirla. En GaSb sube el tope de la valencia cerca de 0,3 eV.
- **No da energías totales ni fuerzas**, así que no sirve para relajar una estructura.
- **La geometría es fija.** Los números valen para la longitud de enlace del cristal. Para un enlace estirado, use la ley del inverso del cuadrado en **Modelo > Hoppings > Con la distancia**.

[[references]]

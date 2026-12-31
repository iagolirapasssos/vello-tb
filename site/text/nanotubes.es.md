# Nanotubos de carbono en campos magnéticos: un artículo calculado de nuevo

> En 1996, Hiroshi Ajiki y Tsuneya Ando calcularon qué hace con los electrones de un nanotubo de carbono un campo magnético que lo atraviesa, primero átomo por átomo y después con una teoría de pocas ondas. Aquí todos los gráficos de aquel artículo se calculan de nuevo con VelloTB. Cada ecuación se explica, con el código en VelloScript que la resuelve y el lugar de la IDE donde usted puede cambiarla.

**El original:** [H. Ajiki y T. Ando, *Energy Bands of Carbon Nanotubes in Magnetic Fields*, J. Phys. Soc. Jpn. **65**, 505–514 (1996), doi:10.1143/JPSJ.65.505](https://doi.org/10.1143/JPSJ.65.505). Las ecuaciones de abajo conservan sus números, para seguir los dos lado a lado. Las palabras, el código y los gráficos son nuestros.

[[projects]]

## Qué resultó

[[table]]

- Todos los gráficos del artículo salieron con las mismas formas y escalas, y sus dos teorías concuerdan entre sí aquí como allí.
- Un número no coincide: la última línea de la tabla. Nuestros resultados de tight binding y de k·p son iguales entre sí y también siguen la recta de la propia Fig. 10 del artículo, así que creemos que el valor impreso en su texto es un descuido. No pudimos preguntar a los autores.

## 1. El tubo

Un tubo es una tira de grafeno enrollada. Dos números enteros dicen qué tira: el vector $\mathbf L = n\,\mathbf a_1 + m\,\mathbf a_2$ da una vuelta al tubo. Con $a = 2{,}46$ Å el parámetro de red, su longitud, la longitud $T$ de la celda a lo largo del eje y el ángulo quiral son

$$L = a\sqrt{n^2 + nm + m^2}, \qquad T = \frac{\sqrt3\,L}{\gcd(2n+m,\,2m+n)}, \qquad \tan\eta = \frac{\sqrt3\,m}{2n+m}$$

El artículo estudia tubos zigzag, $(m,0)$, y armchair, $(m,m)$. Los escribe con vectores a 120° uno del otro, $\mathbf L = n_a\mathbf a + n_b\mathbf b$, así que su $n_a$ es nuestro $n+m$ y su $n_b$ es nuestro $m$. El resto de $n-m$ dividido por 3 decide todo sobre ser metal: $\nu = 0$ es metal, $\nu = \pm1$ es semiconductor.

[[code:tube]]

**En la IDE:** Estructura, Forma, Nanotubo, y después *n* y *m*.

## 2. Un orbital en cada átomo

Los electrones cerca del nivel de Fermi viven en los orbitales $p_z$, que apuntan hacia fuera de la superficie. El artículo escribe cada estado como una suma de Bloch sobre los $2N$ átomos de la celda (ecs. 2.1 y 2.2) y guarda un solo número, el hopping $-\gamma_0$ entre vecinos (ec. 2.8):

$$H_{ij}(k) = -\gamma_0 \sum_{\text{vecinos}} e^{ik\,(y_j - y_i)}, \qquad \gamma_0 = -\int \Phi_0^*(\mathbf r-\mathbf R_i)\,\mathcal H'\,\Phi_0(\mathbf r-\mathbf R_j)\,d\mathbf r$$

Las energías son los autovalores de esa matriz, de $4m$ por $4m$ en un tubo zigzag o armchair. El modelo *Graphene pz, first neighbours* es exactamente esto, con $\gamma_0 = 2{,}7$ eV.

Hay una diferencia. VelloTB sabe que en una superficie curva los orbitales de dos vecinos se inclinan uno respecto al otro, y reduce un poco el hopping. El artículo no lo hace. Para tener su modelo, elija *sin ángulos* en **Modelo, Alcance y base, Ejes de los orbitales**, o escriba

```yaml
model: {use: graphene-pz, frames: scalar}
```

## 3. El campo magnético: la fase de Peierls

El campo magnético entra por el potencial vector $\mathbf A$, con $\mathbf H = \nabla\times\mathbf A$. En el campo, el orbital de un átomo en $\mathbf R$ gana una fase (ec. 2.3) y, cuando dos orbitales se encuentran, las fases se unen en una sola, que queda en el enlace. Si los electrones se quedan cerca de sus átomos, $\mathbf A$ puede tomarse en el medio del enlace (ecs. 2.4 a 2.7, y el apéndice del artículo):

$$H_{ij} = -\gamma_0\, e^{ik(y_j-y_i)}\, \exp\left\{ \frac{ie}{\hbar}\,\frac{\mathbf A(\mathbf R_i)+\mathbf A(\mathbf R_j)}{2}\cdot(\mathbf R_j-\mathbf R_i) \right\}$$

Así, el campo no cambia el tamaño de ningún hopping, solo su fase. En un camino cerrado de átomos las fases suman el flujo que pasa por dentro, en unidades del cuanto de flujo $h/e$, y eso es lo que sienten los electrones.

## 4. Un calibre que mantiene pequeña la celda

Muchos potenciales $\mathbf A$ dan el mismo campo. Para un campo en $z$ y un tubo en $y$, el artículo usa $\mathbf A = (0, Hx, 0)$, que no cambia a lo largo del tubo. Por eso la celda sigue siendo la misma para cualquier campo, y la ec. 2.9 es lo que resuelve la computadora:

$$H_{A_iB_j} = -\gamma_0 \exp\left\{ i\left[k + \frac{x_{A}+x_{B}}{2l^2}\right](y_{B}-y_{A}) \right\}, \qquad l = \sqrt{\frac{\hbar}{eH}}$$

La longitud $l$ es el radio de la menor órbita de un electrón en el campo: 81 Å a 10 T. Un electrón con número de onda $k$ siente $k + x/l^2$, un número de onda distinto a cada lado del tubo.

VelloTB usa el mismo calibre para un campo en cualquier dirección. La parte que atraviesa el tubo tiene un potencial a lo largo del eje, y la parte a lo largo del tubo tiene el potencial circular, $\mathbf B\times\mathbf r/2$:

[[code:peierls]]

**En la IDE:** Modelo, Campos y carga. Antes de esta página el campo solo podía apuntar en $z$, que en un tubo es su propio eje. Ahora *Dirección* tiene *a través del hilo o tubo*, y *Giro en torno al eje* elige entre un átomo o el medio de un enlace arriba.

La misma ecuación puede escribirse a mano en pocas líneas. Este programa está en la pestaña VelloScript, en Ejemplos, con el nombre *Nanotubo en campo magnético, matriz a mano*:

[[script:matrix]]

## 5. ¿Cuánto es un campo fuerte?

Lo que cuenta no son los teslas, sino cuántas órbitas caben en el tubo. El artículo usa dos números: $L/2\pi l$, el radio del tubo dividido por el radio de la órbita, y $HS/\phi_0$, el flujo en un hexágono de área $S = \sqrt3a^2/2$, en cuantos de flujo. Los dos se relacionan por

$$\left(\frac{L}{2\pi l}\right)^2 = \frac{1}{\sqrt3\,\pi}\left(\frac{L}{a}\right)^2 \frac{HS}{\phi_0}$$

Una décima de cuanto en cada hexágono pide 7.900 T, mucho más que cualquier imán. Un tubo más grueso necesita mucho menos, porque $L/2\pi l$ crece con su tamaño: un tubo de 580 Å de contorno llega a 1,15 a 10 T. Por eso el artículo da todo en estas unidades, y por eso los tubos pequeños en campos imposibles dicen lo que ocurre con tubos grandes en campos reales.

**En la IDE:** con un nanotubo de carbono abierto, *Campos y carga* muestra los dos números junto a los teslas. Escriba cualquiera de los tres y los otros lo siguen.

## 6. Tubos zigzag: Figs. 3 a 7

Las bandas del tubo (24,0) mientras crece el campo. En azul, tight binding; en naranja a trazos, la teoría k·p más simple, explicada más adelante. Con el campo, las bandas en el nivel de Fermi se aplanan: se vuelven un nivel de Landau, electrones que dan vueltas en círculo arriba y abajo del tubo, donde el campo atraviesa la superficie. El último panel es el caso extremo de 0,2 cuantos en cada hexágono, donde importa si el campo pasa por un átomo (azul) o entre dos de ellos (verde).

[[fig3]]

Cerca del nivel de Fermi hay una sorpresa. La teoría simple dice que un tubo metálico sigue siendo metal, pero los átomos abren un pequeño gap (Fig. 4). Dibujado en función de $L/2\pi l$ y en unidades de $\gamma_0(a/L)^2$, ese gap es una sola curva para tubos de cualquier tamaño (Fig. 5): tiene su pico de {{peak}} en $L/2\pi l = {{peak_at}}$ y desaparece de nuevo cuando se forma el nivel de Landau.

[[fig4]]

Los niveles en $k=0$ en función del flujo en cada hexágono (Figs. 6 y 7 del artículo, aquí en un solo gráfico) muestran dónde deja de valer la teoría simple: cerca de 0,1 cuantos en el tubo menor, y antes en los mayores, donde niveles de Landau de fuera de la zona se pliegan hacia dentro.

[[fig6]]

**En la IDE:** abra el proyecto *Tubo zigzag en campo magnético* y pulse Correr. Para un tubo suyo, active **Estudio, Niveles en función del campo magnético**.

## 7. Tubos armchair: Figs. 8 a 10

Los tubos armchair conservan su cruce: ningún gap, en ningún campo. Pero el punto donde se cruzan las bandas deja $k = 2\pi/3a$ y se desplaza, en una cantidad que crece con el cuadrado del campo, $(L/2\pi l)^4$.

[[fig8]]

[[fig9]]

## 8. La teoría k·p: electrones como ondas en un cilindro

La segunda mitad del artículo explica todo esto sin átomos. Cerca de las esquinas $K$ y $K'$ de la zona del grafeno, la amplitud en cada subred es una onda rápida por una envolvente lenta, $F^A$ o $F^B$ (ec. 3.1). Póngala en la ecuación de los átomos (ec. 3.2), expanda la envolvente entre vecinos a una distancia $\tau_l$ (ecs. 3.3 y 3.4) y sume los tres vecinos con sus fases (ec. 3.5). Lo que queda, cerca de $K$, es la ec. 3.6:

$$\gamma\left[(\hat k_x - i\hat k_y) + \frac{a}{4\sqrt3}\,e^{3i\eta}\,(\hat k_x + i\hat k_y)^2\right]F^B = \varepsilon F^A, \qquad \gamma = \frac{\sqrt3}{2}\,a\gamma_0$$

y su conjugada, de $F^A$ a $F^B$. La primera parte sola es la ecuación de Dirac para una partícula sin masa: conos rectos. La segunda parte es $a/L$ veces menor. Dobla los conos en triángulos, la deformación trigonal del grafeno, y sabe cómo se cortó el tubo, por el ángulo $\eta$. Cerca de $K'$ (ec. 3.8), los signos de $\hat k_y$ y de la segunda parte son los opuestos. El campo entra por la regla de la ec. 3.7:

$$\hat{\mathbf k} = -i\nabla + \frac{e}{\hbar}\mathbf A(\mathbf r)$$

En una lámina plana esto mantiene un nivel de Landau exactamente en la energía cero, incluso con la segunda parte (ecs. 3.9 y 3.10). Por eso el gap de la sección 6 se cierra de nuevo en campo fuerte.

## 9. Alrededor del tubo la onda debe cerrarse

Después de una vuelta la onda tiene que encontrarse consigo misma (ecs. 3.11 a 3.13). La parte rápida trae una fase $2\pi\nu/3$, y un flujo $\phi$ a lo largo del eje del tubo trae otra, así que la envolvente solo puede tener los números de onda

$$\kappa_n = \frac{2\pi}{L}\left(n + \frac{\phi}{\phi_0} - \frac{\nu}{3}\right), \qquad n = 0, \pm1, \pm2\ldots$$

Cuando $\nu = 0$ uno de ellos es cero, la línea pasa por la punta del cono y el tubo es un metal. Si no, la línea más cercana está a $2\pi/3L$, y hay un gap de $4\pi\gamma/3L$. Sin un campo que atraviese el tubo, la ec. 3.14 da las energías directamente:

$$\varepsilon = \pm\gamma\left\{\kappa^2 + k^2 + \frac{a}{2\sqrt3}\left[(\kappa^2-3k^2)\kappa\cos3\eta + (k^2-3\kappa^2)k\sin3\eta\right] + \frac{a^2}{48}(\kappa^2+k^2)^2\right\}^{1/2}$$

[[code:formula]]

Esta es la Fig. 11. Los puntos son los tubos $(m,0)$, átomo por átomo. El segundo orden explica por qué caen un poco por debajo o por encima de la curva simple, alternadamente.

[[fig11]]

## 10. Una matriz pequeña en lugar de todos los átomos

En un campo que atraviesa el tubo, la parte que cruza la superficie cambia como un coseno alrededor de él, así que el potencial es un seno (ec. 3.15):

$$\mathbf A = \left(0,\; \frac{LH}{2\pi}\operatorname{sen}\frac{2\pi x}{L},\; 0\right)$$

Un seno une cada onda $n$ solo con $n\pm1$, y su cuadrado con $n\pm2$. Escribir la envolvente como una suma de ondas (ec. 3.16) convierte la ecuación en una matriz pequeña (ec. 3.17). Con $\tilde\kappa = n + \phi/\phi_0 - \nu/3$ y $q = Lk/2\pi$, sus elementos (ec. 3.18), en unidades de $2\pi\gamma/L$, son

$$\begin{aligned} H_{n,n} &= \tilde\kappa + iq + \frac{\pi}{2\sqrt3}\frac aL e^{-3i\eta}\left[(\tilde\kappa - iq)^2 - \frac12\left(\frac{L}{2\pi l}\right)^{4}\right] \\ H_{n,n\pm1} &= \left(\frac{L}{2\pi l}\right)^{2}\left\{\mp\frac12 \pm \frac{\pi}{2\sqrt3}\frac aL e^{-3i\eta}\left[\tilde\kappa(n\pm1) - iq \mp \frac12\right]\right\} \\ H_{n,n\pm2} &= \frac{\pi}{8\sqrt3}\frac aL\left(\frac{L}{2\pi l}\right)^{4}e^{-3i\eta} \end{aligned}$$

Mire el último pedazo de $H_{n,n}$. Existe incluso con $\tilde\kappa = q = 0$, donde se tocan los conos, y crece como $(L/2\pi l)^4$. En un tubo zigzag, $\eta = 0$, es real y abre el gap. En uno armchair, $\eta = 30°$, es imaginario, como $iq$, y por eso solo desplaza el cruce en $k$. Un solo término explica las dos sorpresas.

VelloTB construye la matriz con sus dos piezas, $\hat k_x \pm i\hat k_y$ y su cuadrado, para los dos valles, cualquier ángulo quiral y cualquier flujo a lo largo del tubo:

[[code:matrix]]

Átomo por átomo, el tubo (84,0) pide una matriz de 336 por 336. Aquí basta una de 78 por 78, y no crecería con el tubo. Las marcas en los gráficos de abajo son la teoría k·p a segundo orden (Figs. 12 y 13), sobre las líneas de los átomos (Figs. 5 y 10).

[[fig5]]

Este programa dibuja el primero de los dos gráficos. Está en la pestaña VelloScript, en Ejemplos, con el nombre *Gap de tubos zigzag en función del campo*:

[[script:gap]]

**En la IDE:** **Estudio, Teoría k·p del nanotubo**. El primer orden da los conos rectos; el segundo, los triángulos. Las bandas aparecen a trazos sobre las de tight binding.

## 11. El campo a lo largo del tubo

Si el campo apunta en el eje, ningún flujo cruza la superficie, pero el flujo dentro del tubo desplaza todos los $\kappa_n$. El gap de cualquier tubo, metal o no, sube y baja con período de un cuanto de flujo: el efecto Aharonov-Bohm. El artículo lo menciona y da su tamaño, $2\pi\gamma/L$; aquí está el gráfico.

[[along]]

Los átomos están en un polígono y no en un círculo, así que el flujo dentro de ellos es un poco menor, y el período de las líneas un poco mayor, que en la teoría: 0,3% en el tubo (24,0).

**En la IDE:** el proyecto *Flujo magnético a lo largo de un tubo*, o *Dirección: z* en cualquier tubo. *Campos y carga* muestra entonces el flujo en cuantos.

## Qué faltaba, y cómo activarlo

Todo esto es opcional y empieza apagado, así que sus proyectos anteriores dan los mismos números que antes.

| Qué | Dónde está en la IDE | En el archivo del proyecto |
|---|---|---|
| Campo en cualquier dirección | Modelo, Campos y carga, Dirección | `fields: {magnetic: 1000, direction: across, turn: 3.75}` |
| Campo en $L/2\pi l$ o en cuantos por hexágono | las casillas de abajo, con un tubo de carbono abierto | el archivo guarda los teslas |
| Sin desdoblamiento Zeeman, como en el artículo | el mismo grupo, Desdoblamiento Zeeman | `fields: {zeeman: false}` |
| Hoppings sin la curvatura | Modelo, Alcance y base, Ejes de los orbitales: sin ángulos | `model: {use: graphene-pz, frames: scalar}` |
| Teoría k·p sobre las bandas | Estudio, Teoría k·p del nanotubo | `study: {kp: {on: true, order: 2}}` |
| Niveles en un $k$ en función del campo | Estudio, Niveles en función del campo magnético | `study: {fan: {on: true, at: gamma, to: 20000}}` |
| Gap en función del campo o de su giro | Estudio, Barrido del gap, Qué cambia | `study: {sweep: {on: true, what: fields.magnetic, from: 0, to: 2600, step: 100}}` |
| Energías en unidades de $\gamma_0$ | Resultados, Unidad de energía | |

En un programa, las mismas cosas son `tb.tube`, `tb.field_for`, `tb.kp_levels`, `tb.kp_gap`, `tb.kp_edge` y el `direction` de los campos de `tb.assemble`.

## Cómo reproducirlo en la IDE

Abra la [IDE](https://iagolirapasssos.github.io/vello-tb/) y siga la línea del resultado que quiere. Lo que no está en la tabla puede quedar como viene.

| Resultado | Abra | Active | Desactive |
|---|---|---|---|
| Tubos zigzag, Figs. 3, 6 y 7 | **Nuevo > Tubo zigzag en campo magnético** | Ya viene listo: 1.073,5 T a través del tubo, Teoría k·p de segundo orden, y Niveles en función del campo hasta 20.000 T | Zeeman, Luz y Densidad de estados ya vienen desactivados |
| Tubos armchair, Figs. 8 y 9 | **Nuevo > Tubo armchair en campo magnético** | Ya viene listo: 1.643,1 T, giro de 4,29°, Teoría k·p de segundo orden | Zeeman, Luz y Densidad de estados ya vienen desactivados |
| Gap en función del campo, Figs. 5 y 12 | **Nuevo > Gap de un tubo por el campo** | Ya viene listo: Barrido del gap, *Campo magnético (T)*, de 0 a 2.600, paso 100 | Zeeman, Luz y Densidad de estados ya vienen desactivados |
| Campo a lo largo del tubo, sección 11 | **Nuevo > Flujo magnético a lo largo de un tubo** | Ya viene listo: dirección z, k·p de primer orden, Niveles hasta 3.000 T | Zeeman, Luz y Densidad de estados ya vienen desactivados |
| El modelo del artículo en un tubo suyo | **Estructura > Forma > Nanotubo** | **Modelo > Alcance y base > Ejes de los orbitales: sin ángulos** | **Campos y carga > Desdoblamiento Zeeman** |
| Fig. 11 | Solo en el computador | `npx velo run --release papers/ajiki.velo` | – |

Paso a paso, para las primeras figuras:

1. En [la IDE](../../), elija **Nuevo** y después *Tubo zigzag en campo magnético*. Pulse **Correr**.
2. En **Resultados**, cambie la unidad de energía a $\gamma_0$ y la del campo al flujo en un hexágono. Son las Figs. 3(b) y 6(a).
3. En **Modelo, Campos y carga**, escriba 2,5 en $L/2\pi l$ y corra de nuevo: Fig. 3(c).
4. En **Estudio**, pase la teoría k·p al primer orden. El gap en $k=0$ desaparece de las bandas a trazos: es la Fig. 4.
5. En **Estructura**, cambie *n* y *m* al tubo que quiera, también uno quiral.

## Lo que el artículo deja fuera

En un tubo zigzag de verdad, los orbitales inclinados de la sección 2 abren un gap propio. Con ellos, el tubo (24,0) ya tiene un gap de {{curved0}} $\gamma_0$ sin ningún campo, y de {{curved1}} en $L/2\pi l = 1{,}2$, donde el modelo ideal da {{ideal1}}. La teoría k·p usada aquí no tiene este efecto. Deje *Ejes de los orbitales* en automático para incluirlo en las bandas de tight binding.

## Límites de esta comparación

- Los valores con ≈ en la tabla se leyeron de las curvas impresas, a ojo.
- La teoría k·p a segundo orden no puede usar ondas más cortas que unos átomos, así que en tubos pequeños deja de tener sentido en campos fuertes. El programa lo avisa en las notas del resultado y detiene ahí los niveles a trazos.
- El espín queda fuera, como en el artículo. En campos de miles de teslas el desdoblamiento Zeeman no es pequeño: 0,12 eV entre los dos espines a 1.000 T. Actívelo en *Campos y carga*.
- Nada aquí incluye la repulsión entre los electrones.

El programa que hizo todos los números de aquí es [papers/ajiki.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/ajiki.velo), y la teoría está en [src/tb/tb_kp.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/src/tb/tb_kp.velo).

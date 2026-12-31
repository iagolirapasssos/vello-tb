# El método tight binding de VelloTB, ecuación por ecuación

> Este artículo reúne toda la teoría que usa el programa, en el orden en que la usa: de los átomos a la matriz, de la matriz a los niveles y de los niveles a las propiedades. Cada ecuación es la que está en el código, con los trabajos de donde vino.

[[downloads]]

## 1. La idea en una página

El tight binding describe los electrones de un material con pocos orbitales por átomo. La función de onda es una suma de esos orbitales, y todo lo que hay que saber cabe en dos tablas: la energía del electrón en cada orbital y la facilidad con que pasa de un orbital al del átomo vecino, el hopping. La idea nació con Bloch en 1929 [@bloch1929] y se volvió una herramienta de cálculo con Slater y Koster en 1954 [@slater1954]. Hay buenas revisiones del método [@goringe1997,papacon2003].

El programa da cuatro pasos:

1. Armar la estructura: la celda, los átomos y los vecinos de cada uno.
2. Armar las matrices $H(\mathbf k)$ y $S(\mathbf k)$ a partir del modelo.
3. Resolver el problema de autovalores y llenar los niveles con los electrones.
4. Calcular las propiedades a partir de los niveles y de los vectores.

Las energías están en eV y las longitudes en Å, salvo aviso.

## 2. Estructura

Un cristal es una celda que se repite. Sus vectores $\mathbf a_i$, los vectores recíprocos $\mathbf b_j$ y las posiciones de los átomos obedecen a

[[eq:cell]]

con $\boldsymbol\tau_i$ la posición del átomo $i$ en la celda. La estructura puede repetirse en tres direcciones (cristal), dos (lámina), una (cinta, hilo, tubo) o ninguna (molécula). Un nanotubo $(n,m)$ es la lámina enrollada a lo largo del vector $\mathbf C$ [@saito1998]:

[[eq:tube]]

y dos láminas giradas solo tienen celda común en ciertos ángulos [@lopes2007], dados por dos enteros $m$ y $r$:

[[eq:twist]]

En superficies curvas, el orbital π de cada átomo apunta en la dirección que forma el mismo ángulo con los tres enlaces [@haddon1986].

@@ `tb_lattice`, `tb_build`, `tb_defects`. En la IDE: **Estructura**.

## 3. De la ecuación de Schrödinger a las matrices

Cada electrón se mueve en el potencial de todos los átomos:

[[eq:schrodinger]]

La función de onda se escribe con orbitales $\varphi_{i\alpha}$ centrados en los átomos, ya en la forma que pide el teorema de Bloch [@bloch1929]:

[[eq:lcao]]

Poner (eq:lcao) en (eq:schrodinger) y proyectar sobre cada orbital cambia la ecuación diferencial por matrices,

[[eq:blochsum]]

y los niveles salen del problema generalizado

[[eq:secular]]

Cuando los orbitales de átomos vecinos se toman como ortogonales, $S$ es la identidad. Cuando no lo son, el programa factoriza $S$ y vuelve a un problema común:

[[eq:cholesky]]

La misma física en segunda cuantización, con $\varepsilon$ las energías on-site y $t$ los hoppings, es

[[eq:second]]

El grafeno con un orbital π por átomo muestra todo esto en una línea. Con hopping $t$ y overlap $s$ entre primeros vecinos [@castroneto2009],

[[eq:graphene]]

Las bandas se tocan en las esquinas de la zona, donde $f=0$, y la pendiente ahí es la velocidad de Fermi. El overlap $s$ rompe la simetría entre las dos bandas.

@@ `tb_hamiltonian`, funciones `assemble` y `at_k`. **Modelo > Alcance y base** activa el overlap.

## 4. Orbitales y reglas de Slater y Koster

Cada orbital tiene una parte radial y una angular, con armónicos esféricos reales:

[[eq:orbital]]

El elemento de matriz entre dos orbitales tiene términos en que el potencial está en uno de los dos átomos y términos en que está en un tercero. Slater y Koster [@slater1954] guardan solo los de dos centros. Entonces el hopping depende solo de la distancia $r$ y de la dirección del enlace. Con el eje $z$ en el enlace, solo se mezclan orbitales con el mismo momento angular en torno a él, y quedan pocas integrales:

[[eq:twocenter]]

Son los números $V_{ss\sigma}$, $V_{sp\sigma}$, $V_{pp\sigma}$, $V_{pp\pi}$ y así sucesivamente, que un modelo tiene que dar. Para un enlace en cualquier dirección, los dos orbitales se giran:

[[eq:rotation]]

Las matrices $D^\ell$ que giran los armónicos reales vienen de una recurrencia [@ivanic1996], así que los orbitales $f$ siguen la misma regla que los $s$. Con $(l,m,n)$ los cosenos directores del enlace, (eq:rotation) reproduce la tabla de 1954, por ejemplo

[[eq:table]]

El orden de los orbitales cambia el signo cuando la suma de los $\ell$ es impar:

[[eq:swap]]

@@ `tb_orbitals`. Bases listas: `s`, `pz`, `p`, `sp2`, `sp3`, `sp3s*`, `d5`, `sp3d5`, `sp3d5s*`, `sp3d5f7`, o una escrita a mano. **Modelo > Orbitales de cada elemento**.

## 5. De dónde vienen los hoppings

Hay tres caminos, y el programa acepta los tres.

### 5.1 De un artículo

La mayoría de los modelos trae $V$ ajustado a experimentos o a DFT. Una ley dice cómo cambia con la distancia [@harrison1999,goodwin1989,mehl1996]:

[[eq:laws]]

También sirve una tabla de puntos, leída con interpolación cúbica. Las interacciones terminan en un radio $r_c$, de modo suave para que las fuerzas no salten,

[[eq:cutoff]]

o con la forma usada en los modelos del NRL [@mehl1996]:

[[eq:fermicut]]

Si un par de elementos no está en el modelo, vale el promedio de los dos pares puros, y el programa avisa.

### 5.2 De los propios orbitales

El método de Hückel extendido [@hoffmann1963] calcula el hopping en vez de leerlo. Cada orbital tiene la forma de Slater, con uno o dos exponentes $\zeta$:

[[eq:slater]]

El overlap de dos orbitales a una distancia $r$ es una integral en todo el espacio. En coordenadas elípticas con los átomos en los focos [@mulliken1949],

[[eq:prolate]]

se vuelve una integral doble,

[[eq:overlap]]

en que $\Theta_{\ell\mu}$ es la parte del armónico que depende del ángulo con el enlace. El integrando es un polinomio por dos exponenciales. El programa usa 10 puntos de Gauss-Laguerre en $\xi$, que son exactos, y 48 de Gauss-Legendre en $\eta$. El hopping sale del overlap por la regla de Wolfsberg y Helmholz [@wolfsberg1952],

[[eq:helmholz]]

con $E_\alpha$ la energía del orbital en el átomo, cerca del potencial de ionización con el signo cambiado. La constante $K$ es 1,75 en el trabajo de Hoffmann. La forma ponderada de Ammeter y colaboradores evita que orbitales muy distintos se mezclen en el orden equivocado [@ammeter1978]:

[[eq:ammeter]]

La biblioteca tiene formas y energías para 62 elementos, las reunidas por el grupo de Hoffmann. Para el carbono está también el conjunto de Kienle, Cerda y Ghosh, ajustado a DFT, con $K=2{,}8$ [@kienle2006].

[[fig:integrals]]

### 5.3 De otro programa

Los valores ya calculados entran de tres modos: líneas de texto con par, integral, distancia, hopping y overlap; archivos `.skf` de DFTB+ [@elstner1998]; y el hamiltoniano de funciones de Wannier [@marzari1997], de Wannier90 [@pizzi2020], en que no hay integrales de dos centros, solo los elementos listos:

[[eq:wannier]]

Los tres caminos dan bandas π del grafeno muy parecidas cerca del nivel de Fermi y distintas lejos de él:

[[fig:graphene]]

@@ `tb_models`, `tb_huckel`, `tb_values`, `tb_io`. **Modelo > Hoppings**: el interruptor **Calcular los hoppings a partir de los orbitales** y el botón **Pegar valores ya calculados**.

## 6. El entorno de cada átomo

Las integrales de dos centros olvidan a los otros átomos. Tres correcciones opcionales traen de vuelta parte de ellos. Un átomo cerca del enlace lo apantalla [@tang1996]:

[[eq:screening]]

La energía on-site puede seguir el número de vecinos, lo que importa en bordes y defectos,

[[eq:coordination]]

o una densidad de vecinos, como en los modelos del NRL [@mehl1996,bernstein2000]:

[[eq:nrl]]

@@ `local_density` y `screening`, en `tb_hamiltonian`. **Modelo > Entorno local**.

## 7. Espín-órbita y campos externos

El acoplamiento espín-órbita duplica la base, con espín hacia arriba y hacia abajo, y actúa dentro de cada capa de cada átomo:

[[eq:soc]]

Un campo eléctrico cambia las energías on-site. Solo vale en direcciones en que el material termina, con $\mathbf r_0$ el centro de la estructura:

[[eq:electric]]

Un campo magnético entra como fase de los hoppings [@peierls1933]. En hilos, cintas y tubos el potencial vector se elige para que no cambie a lo largo del eje $\hat{\mathbf u}$, así que la celda sigue siendo la misma para cualquier campo:

[[eq:peierls]]

En una lámina que se repite en las dos direcciones eso no es posible, y el flujo en la celda tiene que ser un número entero de cuantos:

[[eq:flux]]

El campo también actúa sobre el espín, si el término de Zeeman está activo:

[[eq:zeeman]]

Para nanotubos está además la teoría k·p de Ajiki y Ando [@ajiki1996], que describe solo la vecindad del nivel de Fermi y sirve de segunda opinión. El segundo término es la curvatura de los conos del grafeno:

[[eq:kp]]

Tiene [su propia página](PAGES/nanotubes/LANG), con todos los gráficos del artículo original rehechos.

@@ `add_soc`, `add_electric` y `add_magnetic`, en `tb_hamiltonian`; `tb_kp`. **Modelo > Física a incluir** y **Campos y carga**.

## 8. Llenar los niveles

Las sumas en la zona de Brillouin usan mallas regulares [@monkhorst1976], y el camino de las bandas sigue los puntos de alta simetría de cada red [@setyawan2010]:

[[eq:mesh]]

Los puntos $\mathbf k$ y $-\mathbf k$ tienen los mismos niveles cuando nada rompe la inversión temporal, y solo se calcula uno de ellos. El nivel de Fermi es el que da el número correcto de electrones, con $g_s$ igual a 2 sin espín y 1 con espín:

[[eq:filling]]

En metales, la ocupación de Methfessel y Paxton converge con menos puntos [@methfessel1989]:

[[eq:mp]]

La cantidad que las fuerzas minimizan es la energía libre:

[[eq:free]]

@@ `tb_kspace`. **Estudio > Puntos k** y **Numérico**.

## 9. Cuando la carga y el espín responden

En un material con átomos distintos, la carga se mueve, y el potencial que crea cambia el hamiltoniano. Las cargas salen del análisis de Mulliken [@mulliken1955]:

[[eq:mulliken]]

En el esquema SCC-DFTB [@elstner1998] vuelven como un potencial en cada átomo:

[[eq:scc]]

La función $\gamma$ es la energía de Coulomb entre dos nubes exponenciales de carga. Lejos es $e^2/r$, y en el mismo átomo es el parámetro de Hubbard $U^{\mathrm H}$:

[[eq:gamma]]

con $s$ de corto alcance. La forma de Ohno es la alternativa [@ohno1964]:

[[eq:ohno]]

En cristales la suma de $1/r$ no converge término a término, y el programa usa la de Ewald [@ewald1921]:

[[eq:ewald]]

El magnetismo entra con el término de Hubbard en campo medio [@hubbard1963], que explica, por ejemplo, los bordes magnéticos de cintas zigzag de grafeno [@fujita1996]:

[[eq:hubbard]]

con $n^0_\alpha$ la ocupación del átomo neutro. La energía electrónica descuenta lo que la suma de los niveles cuenta dos veces:

[[eq:electronic]]

El ciclo se repite hasta que la carga que entra es la que sale. La mezcla de Broyden modificada usa los intentos anteriores para acertar el siguiente [@johnson1988]:

[[eq:broyden]]

en que los vectores $\mathbf u_l$ y los pesos $\gamma_l$ vienen de las últimas ocho iteraciones.

@@ `tb_scf`. **Modelo > Física a incluir**: SCC y Hubbard U.

## 10. Propiedades electrónicas, ópticas y topológicas

Densidades de estados, total y proyectada en cada orbital:

[[eq:dos]]

Las masas efectivas y las velocidades son derivadas de las bandas, calculadas por diferencias finitas de cuarto orden:

[[eq:mass]]

El orden de enlace de Mayer mide cuántos pares de electrones comparten dos átomos [@mayer1983], y la razón de participación dice en cuántos átomos se reparte un estado:

[[eq:bondorder]]

[[eq:ipr]]

La luz se trata en la aproximación de dipolo. El operador velocidad es la derivada de $H$, sin parámetros nuevos [@pedersen2001]:

[[eq:optics]]

En una lámina, la conductividad en unidades de $e^2/4\hbar$ da la fracción de luz absorbida, con $\alpha_{\mathrm f}\simeq1/137$. El grafeno absorbe $\pi\alpha_{\mathrm f}\simeq2{,}3\%$ [@gusynin2006]. En un cristal, da la parte imaginaria de la función dieléctrica:

[[eq:absorption]]

El número de Chern suma las fases alrededor de cada cuadrado de una malla en la zona [@fukui2005], y es entero incluso en mallas pequeñas. El modelo de Haldane sirve de prueba [@haldane1988]:

[[eq:chern]]

@@ `tb_analysis`, `tb_maps`. **Estudio > Electrones**.

## 11. Transporte

Un hilo con cualquier pieza en el medio conduce según Landauer [@landauer1957], con la transmisión escrita con funciones de Green [@fisher1981]:

[[eq:landauer]]

Las autoenergías $\Sigma_L$ y $\Sigma_R$ son el efecto de los dos contactos sin fin, con $g$ la función de Green de la punta de cada uno y $V$ el acoplamiento:

[[eq:selfenergy]]

La punta de un contacto sin fin se halla por decimación: cada vuelta duplica la longitud de la cadena, y pocas vueltas bastan [@sancho1985]. Partiendo de $e_0=e^s_0=(E+i0^+)S_{00}-H_{00}$ y de los dos acoplamientos $\alpha_0$ y $\beta_0$,

[[eq:decimation]]

y al final $g=(e^s)^{-1}$. A una temperatura $T$, las integrales de la transmisión dan la conductancia, el termopoder y el calor que llevan los electrones:

[[eq:thermo]]

@@ `tb_transport`. **Estudio > Conductancia**.

## 12. Energía, fuerzas y mecánica

Un modelo con energía total suma a los niveles ocupados una repulsión entre los átomos, por pares o como función de una suma [@xu1992]:

[[eq:total]]

Las fuerzas son la derivada exacta de esa energía. El término con $S$ aparece porque los orbitales se mueven con los átomos [@feynman1939,pulay1969]:

[[eq:forces]]

Con ellas, el programa relaja los átomos y la celda por el método FIRE [@bitzek2006], que es una dinámica con freno: la velocidad se pone en cero siempre que apunta contra la fuerza. La tensión y las constantes elásticas vienen de pequeñas deformaciones hacia los dos lados, con los átomos relajados en cada una:

[[eq:stress]]

Los módulos de un policristal son los promedios de Hill [@hill1952] entre los límites de Voigt y Reuss, y una lámina tiene sus propias fórmulas:

[[eq:hill]]

[[eq:sheetmoduli]]

La curva de energía por volumen se ajusta con la ecuación de Birch y Murnaghan de tercer orden [@birch1947]:

[[eq:birch]]

Las vibraciones vienen de las fuerzas que aparecen en una supercelda cuando se desplaza un átomo en $h$ [@parlinski1997]:

[[eq:phonons]]

y de ellas salen la energía libre y el calor específico de la red:

[[eq:thermal]]

@@ `tb_mechanics`. **Estudio > Átomos y fuerzas**.

## 13. Sistemas muy grandes

Resolver la matriz cuesta el cubo del número de orbitales. Con miles de átomos, la densidad de estados se obtiene sin los niveles, con una expansión en polinomios de Chebyshev [@weisse2006]. El hamiltoniano se reescala para caber entre $-1$ y $1$, y los momentos vienen de vectores aleatorios:

[[eq:kpm]]

El núcleo de Jackson $g_n$ quita las oscilaciones del corte de la serie. El precio es una anchura en energía que cae con el número de momentos:

[[eq:jackson]]

@@ `tb_kpm`, `tb_linalg`. El programa elige este camino solo en celdas grandes, y **Estudio > Numérico** cambia la elección.

## 14. Cómo se hacen las cuentas

- Matrices densas: reducción de Householder a una matriz tridiagonal e iteraciones QL, en aritmética real cuando la matriz lo permite.
- Cada punto $\mathbf k$, deformación, desplazamiento o energía de transmisión es un trabajo aparte. Se reparten entre los núcleos de la computadora o entre las máquinas de un cluster, y el resultado es el mismo.
- Un cálculo con overlap cuya matriz $S$ no es positiva se rechaza con un aviso, en vez de devolver números sin sentido.

## 15. Cuánto acierta

Todos los valores de esta tabla se rehacen en las pruebas del programa. La lista completa está en [docs/validation.md](https://github.com/iagolirapasssos/vello-tb/blob/main/docs/validation.md).

[[table:checks]]

[[fig:tubes]]

## 16. Cómo reproducirlo en la IDE

Abra la [IDE](https://iagolirapasssos.github.io/vello-tb/) y siga la línea del resultado que quiere. Lo que no está en la tabla puede quedar como viene.

| Resultado | Abra | Active | Desactive |
|---|---|---|---|
| Bandas con espín-órbita (sección 7) | **Nuevo > Silicio** o **Nuevo > MoS2 con espín-órbita** | Bandas, y **Modelo > Física a incluir > Acoplamiento espín-órbita** | Compare corriendo de nuevo sin él |
| Hoppings calculados de los orbitales (sección 5) | **Nuevo > Tubo a partir de los orbitales** | **Modelo > Hoppings > Calcular los hoppings a partir de los orbitales**, que ya viene activado | Energía, luz y transporte ya vienen desactivados |
| Carga autoconsistente (sección 9) | **Nuevo > Grafeno dopado con nitrógeno** | **Cargas autoconsistentes (SCC)**, que ya viene activada | – |
| Magnetismo (sección 9) | **Nuevo > Cinta zigzag magnética** | **Hubbard U (campo medio)**, que ya viene activado | – |
| Número de Chern (sección 10) | **Nuevo > Aislante de Chern** | **Estudio > Topología: Sí** | Luz ya viene desactivada |
| Conductancia (sección 11) | **Nuevo > Nanotubo (6,6)** | **Estudio > Conductancia: Sí** | – |
| Energía, red y fonones (sección 12) | **Nuevo > Diamante** | **Relajación**, **Energía y tamaño**, **Constantes elásticas** y **Fonones**: Sí | – |
| Miles de átomos (sección 13) | **Nuevo > Lámina grande con vacantes** | **Estudio > Numérico > Solver: expansión de Chebyshev** | Bandas |

Después pulse **Correr**. El primer caso, escrito como programa para el computador o para la pestaña **VelloScript**:

[[code:first]]

Todas las cuentas de la tabla de la sección 15 corren con `velo run --release tests/library.velo`.

## 17. Lo que el método no hace

- Vale tanto como sus parámetros. Un conjunto ajustado a las bandas cerca del gap puede fallar lejos de él.
- Las integrales de dos centros dejan fuera los términos de tres centros, salvo por las correcciones de la sección 6.
- El Hückel extendido acierta formas y tendencias. Los gaps pueden errar por 1 eV o más, y no tiene una energía total confiable: aquí no calcula fuerzas.
- Las interacciones entre electrones entran solo en campo medio. Excitones, satélites y aislantes de Mott quedan fuera.
- La óptica no tiene efectos de campo local ni el término de Drude, y el transporte es coherente, sin fonones.

[[references]]

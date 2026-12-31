# Deformación en nanocintas semiconductoras de C₆₀ abierto: una regla de órdenes de enlace comprobada con DFT

> Calculamos cómo la deformación a lo largo del eje cambia las bandas de tres nanocintas semiconductoras hechas con pedazos de C₆₀ abierto (l-AB, l-BB y o-AA), con la 7-AGNR como control. Las mismas estructuras, relajadas con DFT, se estudiaron con DFT-PBE y con un modelo tight binding de un orbital por carbono, sin ningún parámetro ajustado. El cambio de cada nivel junto al gap sale de una suma corta: el orden de enlace del estado en cada enlace, por lo que ese enlace crece. En el DFT, el gap de la l-AB crece 40 meV y el de la l-BB crece 61 meV por cada 1% de estiramiento, y el de la o-AA crece solo 10 meV. La regla acierta el sentido de 15 de los 16 niveles y, con un único factor de 1,13, el tamaño con un error típico de 9 meV por cada 1%. Quienes mandan en el gap de la l-AB y de la l-BB son los enlaces largos que unen las moléculas: son los que más se estiran.

*Manuscrito aún no evaluado por otros investigadores.*

[[downloads]]

## 1. Introducción

Una hoja de grafeno no tiene gap. Cortada en nanocintas gana uno, que depende del ancho y de los bordes [@son2006], y hoy esas cintas se hacen átomo por átomo sobre metales [@cai2010]. Los anillos que no son hexágonos abren más opciones. Ya se hicieron cintas con cuadrados y octógonos [@liu2017] y cintas con pentágonos en los bordes [@xu2021].

En 2017 propusimos otra familia: cintas y hojas montadas con las dos moléculas que quedan cuando un C₆₀ se abre [@lira2017]. Tienen pentágonos y hexágonos y, según el montaje, son semiconductoras con gaps de 0 a 1,5 eV. Después también se estudiaron los nanotubos hechos con las hojas de esta familia, incluso con un campo eléctrico [@silva2019].

Falta saber qué pasa cuando estas cintas se estiran. La pregunta es práctica, porque una cinta sobre un sustrato casi nunca está en su longitud natural. En las cintas de grafeno de tipo armchair la respuesta es conocida: el gap sube y baja en zigzag con la deformación [@sun2008,lu2010,li2010], y la masa efectiva sigue al gap [@tayo2014]. En polímeros conjugados, estirar también abre o cierra el gap, y los nodos de los orbitales de frontera explican el sentido [@bhattacharjee2024].

El trabajo más cercano al nuestro es de 2026 y trata de la cinta 4–5–6–8, que tiene anillos de cuatro, cinco, seis y ocho lados [@gomes2026]. Su gap crece al estirarla, y un tight binding cuyo hopping cae con la distancia acompaña al DFT. Allí se calcula cada punto. Aquí buscamos una regla que dé el sentido y el tamaño del cambio a partir de la cinta sin deformación.

Buscamos en revistas y en arXiv, hasta diciembre de 2026, trabajos sobre la familia del C₆₀ abierto. Encontramos los dos ya citados, y ninguno trata de la deformación de las cintas. Es esa parte la que estudiamos aquí, con dos preguntas:

- ¿Cómo cambian con la deformación el gap, los bordes de las bandas y las masas de estas cintas?
- ¿Se puede prever el cambio solo con los orbitales de la cinta sin deformación, sin repetir el cálculo?

## 2. Métodos

### 2.1 Las cintas

[[fig:cells]]

Las tres cintas de C₆₀ abierto usan unidades de naftaleno unidas por pentágonos y hexágonos. Los nombres son los del artículo de 2017. Los bordes llevan hidrógeno. La 7-AGNR entra como control, porque su respuesta ya es conocida. La deformación $\varepsilon$ cambia el período a lo largo del eje, de −4% a +4% alrededor del período de partida, en cinco puntos. En cada punto los átomos se relajaron con el período fijo. En las dos cintas mayores, l-BB y o-AA, la relajación bajo deformación partió de los átomos ya relajados, estirados.

### 2.2 DFT

Resolvemos las ecuaciones de Kohn-Sham [@hohenberg1964,kohn1965]

[[eq:ks]]

con el funcional PBE [@perdew1996], pseudopotenciales de norma conservada de Goedecker, Teter y Hutter [@goedecker1996,hartwigsen1998,krack2005] y ondas planas hasta 850 eV. El programa es el módulo de DFT de VelloTB, escrito en VelloScript a partir del código abierto **eminus** [@eminus2025], [github.com/wangenau/eminus](https://github.com/wangenau/eminus), con ideas de **DFTK** [@dftk2021], [github.com/JuliaMolSim/DFTK.jl](https://github.com/JuliaMolSim/DFTK.jl). Repite 22 energías de referencia publicadas con eminus. Hay 8 Å de vacío alrededor de cada cinta, y las fuerzas que quedaron son menores que 0,02 eV/Å.

### 2.3 Tight binding

Cada carbono entra con un orbital $p_z$ y solo los primeros vecinos se hablan:

[[eq:tb]]

[[eq:hop]]

La ley de la distancia y el exponente son los de Pereira, Castro Neto y Peres [@pereira2009]. **Ningún número se ajustó a las cintas.**

### 2.4 La misma configuración en los dos métodos

[[table:settings]]

## 3. La regla

Si la cinta se estira un poco, cada enlace cambia de longitud y, con ella, su hopping. En primer orden, la energía del estado $n$ cambia por el valor medio del cambio del hamiltoniano, que es el teorema de Hellmann-Feynman [@feynman1939]. En tight binding eso se vuelve una suma sobre los enlaces:

[[eq:rule]]

con el orden de enlace de ese estado, en el sentido de Coulson [@coulson1939],

[[eq:order]]

La lectura es directa:

- $dt/dd$ es positivo, porque el hopping es negativo y se debilita con la distancia.
- En un enlace **enlazante** del estado ($p>0$), estirar **sube** la energía.
- En un enlace **antienlazante** ($p<0$), estirar **baja** la energía.
- Un enlace que no cambia de longitud no cuenta.

El gap cambia por la diferencia entre los dos estados:

[[eq:gap]]

Los $p_{ij}$ salen de un único cálculo, en la cinta sin deformación. Los $dd_{ij}/d\varepsilon$ son los del DFT, porque los átomos no siguen la celda al pie de la letra (sección 4.5).

## 4. Resultados

### 4.1 En reposo

La energía total en cada punto da la rigidez y el período de reposo de cada cinta. Ajustamos los cinco puntos con

[[eq:energy]]

Aquí $L$ es el período, $\varepsilon_0$ es la deformación de menor energía e $Y_\mathrm{1D}$ es la rigidez: la fuerza, en nanonewtons, que doblaría la longitud si la cinta fuera un resorte perfecto.

[[table:rest]]

[[fig:bands]]

Las bandas junto al gap son todas π: el peso de los orbitales fuera del plano pasa del 95% en los cuatro niveles que seguimos. Sin deformación, los gaps quedan cerca de los que publicamos en 2017 con otro programa [@lira2017]: 1,27 contra 1,30 eV en la l-AB, 0,81 contra 0,89 eV en la l-BB y 0,74 contra 0,74 eV en la o-AA. En la l-AB y en la l-BB el gap es directo, en Γ. En la o-AA es indirecto, de Γ a X. El tight binding da gaps de 0,35 a 0,40 eV mayores en las tres, y 0,12 eV menor en la 7-AGNR.

### 4.2 El gap contra la deformación

[[fig:gap]]

Cada cinta responde a su manera:

- **7-AGNR:** en el DFT el gap sube hasta cerca de 0% y después baja, porque dos pares de niveles se cruzan. Es el zigzag ya conocido [@sun2008,lu2010,li2010]. En el tight binding el cruce queda cerca de −4%, por eso su curva solo baja.
- **l-AB:** el gap crece en todo el intervalo, de 1,02 a 1,43 eV. Comprimida más allá de −3%, la cinta pasa de gap directo a indirecto, porque el tope de la valencia va de Γ a X. El tight binding no muestra ese cambio hasta −4%.
- **l-BB:** el gap crece casi en línea recta, de 0,57 a 1,05 eV, y sigue directo.
- **o-AA:** el gap casi no cambia: va de 0,72 a 0,80 eV y sigue indirecto.

### 4.3 Los cuatro niveles alrededor del gap

El gap mezcla dos niveles y puede cambiar de lugar en la zona de Brillouin. Por eso seguimos los niveles uno a uno: la valencia y la conducción en Γ y en X. En la 7-AGNR seguimos los dos pares en Γ, que se cruzan.

[[fig:levels]]

Todos los niveles del DFT bajan juntos respecto al vacío cuando la cinta se estira: de 42 a 47 meV por cada 1% en la 7-AGNR, la l-AB y la l-BB, y 17 en la o-AA. Esa parte común no cambia el gap, y un modelo con energía de sitio fija no la tiene. En los gráficos se quitó. Las líneas discontinuas son la regla (eq:rule), multiplicada por un solo número, 1,13, igual para los 16 niveles.

En las tres cintas de C₆₀ abierto, dos niveles del DFT se cruzan dentro del intervalo: los de la conducción en X en la l-AB, cerca de 0%, los de la valencia en X en la l-BB, cerca de +3%, y los de la conducción en Γ en la o-AA, cerca de +4%. En esos casos seguimos el estado, y no su lugar en la lista.

El cambio de la l-AB a gap indirecto se lee directamente en la figura: comprimida, la valencia en X sube 55 meV por cada 1%, y la valencia en Γ casi no se mueve.

### 4.4 De dónde viene el sentido

[[fig:orders]]

En la l-AB, seis enlaces miden más de 1,45 Å. Cuatro de ellos unen una molécula con la otra. Son también los que más se estiran: 0,012 Å por cada 1%.

- En la **conducción en Γ** son enlazantes. Solos suman +38 de los +35 meV de la regla.
- En la **valencia en X** son antienlazantes y suman −34 de los −35 meV.
- En la **valencia en Γ** tiran −19 meV, y los enlaces cortos del naftaleno tiran +18. El nivel queda quieto.

El gap de la l-AB crece, entonces, porque la conducción sube y la valencia se queda. En la l-BB la historia es la misma y más fuerte: los enlaces largos suman +41 de los +42 meV de la conducción, y −22 en la valencia. En la o-AA los largos suman +34 en la conducción en X, pero los otros quitan 22. Queda poco, y el gap casi no cambia.

### 4.5 La regla contra el DFT

[[fig:slopes]]

[[table:slopes]]

La regla y el DFT coinciden en el sentido en 15 de los 16 niveles. El que falla es la valencia en Γ de la o-AA, donde los dos números son menores que 5 meV. La correlación es 0,96 y el error típico (media cuadrática), después del factor, es de 9 meV por cada 1%. Los peores casos son la valencia en X de la o-AA y la de la l-AB, con un error de 16 meV.

El factor 1,13 dice que los niveles del DFT se mueven un poco más de lo que prevé el modelo simple. Es lo mismo que usar β = 3,8 en lugar de 3,37. El cálculo completo de tight binding, repetido en cada deformación, da casi lo mismo que la suma: el primer orden basta.

Para el gap, que es la diferencia de dos niveles:

[[table:gaprate]]

La última columna de la tabla de los niveles muestra lo que daría la regla si cada átomo solo siguiera la celda. Las pendientes quedan mayores, y haría falta un factor de 0,71 para corregirlas. Dentro de la cinta los átomos se acomodan y alivian parte de la deformación, como ya se vio en el grafeno [@debeule2025]. Por eso conviene usar las longitudes relajadas.

### 4.6 Masas efectivas

[[eq:mass]]

[[fig:mass]]

En la l-AB y en la l-BB, mientras el gap es directo, la masa sigue al gap: vale de 0,11 a 0,15 masas del electrón por cada eV de gap, en los dos tipos de portador. Ya se sabía que es así en las cintas de grafeno [@tayo2014]. Estirar esas dos cintas abre el gap y deja los portadores un poco más pesados.

En la 7-AGNR la masa salta cerca de 0%, cuando un par de niveles pasa delante del otro: de 0,12 a 0,35 en los huecos. En la o-AA los huecos son pesados, y su masa cae de 1,17 a 0,51 entre −4% y +4%.

## 5. Comprobaciones

- **Ondas planas:** con 680, 850 y 1000 eV, la constante de red del grafeno da 2,490, 2,469 y 2,472 Å. Con 680 eV los enlaces salen 0,9% largos, por eso usamos 850 eV.
- **Otro programa:** repetimos seis casos con GPAW [@gpaw2024], que describe el núcleo de otra forma, en los mismos átomos: la l-AB con −4, 0, 2 y 4%, la o-AA con 0% y la 7-AGNR con 4%. La mayor diferencia de gap es de 0,007 eV. Los niveles junto al gap, medidos desde el vacío, difieren como máximo 0,04 eV.
- **Mismos estados:** con las funciones de GPAW medimos la superposición de cada nivel junto al gap con el estado del tight binding. Es de 0,95 o más. La cuenta también confirma los cambios de orden en la conducción de la l-AB, en X, y de la o-AA, en Γ.
- **Fuerzas:** en nuestros átomos, GPAW todavía ve fuerzas de hasta 0,22 eV/Å. Las dos descripciones del carbono prefieren longitudes un poco distintas.

## 6. Límites

- El PBE da gaps menores que los medidos. Los sentidos y las razones entre pendientes deben cambiar poco con otro funcional, pero eso no se probó.
- Las cintas están libres. Sobre un metal, la transferencia de carga y el apantallamiento del sustrato cambian el gap.
- La deformación llega al 4%. La ruptura no se estudió.
- El factor 1,13 se obtuvo de estas cuatro cintas. Para usarlo en otras, conviene comprobar un caso con DFT.
- Las tres cintas tienen el menor ancho de cada tipo.

## 7. Conclusión

Estirar abre el gap de las cintas l-AB y l-BB, en 40 y 61 meV por cada 1%, y casi no mueve el de la o-AA. Comprimir la l-AB más allá de 3% cambia el gap de directo a indirecto.

La respuesta sale de una cuenta corta, con un solo cálculo de tight binding y las longitudes de los enlaces: el orden de enlace de cada estado, por lo que el enlace crece. Acierta el sentido de 15 de los 16 niveles. También dice dónde mirar: en los enlaces largos que unen las moléculas. Cuando dominan la cuenta y la conducción es enlazante en ellos, estirar abre el gap.

Eso sugiere una prueba barata para cintas nuevas. Antes de correr el DFT en varias deformaciones, basta mirar los órdenes de enlace de la cinta sin deformación.

## 8. Cómo reproducirlo en la IDE

Abra la [IDE](https://iagolirapasssos.github.io/vello-tb/). Los pasos de abajo repiten un punto. Para otro, cambie la cinta y la deformación.

| Paso | Dónde | Qué hacer |
|---|---|---|
| 1 | **Nuevo > Cinta de C60 abierto estirada, dos métodos** | Abre la l-AB con 2%, ya con todo lo de esta tabla activado y desactivado. Para montarla a mano, siga los pasos 2 a 8 |
| 2 | **Estructura > Forma > C60 abierto** | Elija la cinta l-AB, l-BB u o-AA. Para la 7-AGNR: **Cinta**, armchair, ancho 7 |
| 3 | **Estructura > Dopaje, defectos y deformación** | *Deformar*, con xx = 2 (en %) |
| 4 | **Modelo > Elegir modelo** | *Graphene pz, hoppings that follow the distance* |
| 5 | **Estudio > Los dos, comparados** | **Activar**: el DFT corre al lado del tight binding |
| 6 | **Estudio > Opciones del DFT** | PBE, *Corte* 850, *Espacio vacío* 8, **activar** *Relajar los átomos con el DFT antes* |
| 7 | **Estudio > Puntos k** | **Activar** *Elegir la malla Monkhorst-Pack* con 4 × 1 × 1 (2 en la l-BB, 8 en la 7-AGNR) y **activar** *Mover la malla medio paso* |
| 8 | **Estudio** | **Desactivar** densidad de estados, luz, transporte, energía y fonones. **Dejar activados** bandas y masas efectivas |
| 9 | **Correr** | En **Resultados** quedan la tabla *Los dos métodos* y los gráficos lado a lado |

[[open]]

Cada caso tardó de 3 a 40 minutos en 2 núcleos, así que conviene usar el ejecutable o el clúster. El archivo del proyecto, que la IDE abre en **Proyecto > Abrir un proyecto**, es este:

[[code:study]]

## 9. Los códigos

Un programa corto, para la pestaña **VelloScript** o para su computadora:

[[code:short]]

La regla (eq:rule), tal como se usó en las figuras y tablas:

[[code:rule]]

## 10. Datos y créditos

Las 20 entradas están en [papers/strain](https://github.com/iagolirapasssos/vello-tb/tree/main/papers/strain). El programa [strain-read.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/strain-read.velo) junta los resultados en [strain.json](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/data/strain.json), con los átomos relajados, los gaps, los niveles y las masas. [strain-rule.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/strain-rule.velo) aplica la regla.

El DFT usa el método y los valores de referencia de eminus ([github.com/wangenau/eminus](https://github.com/wangenau/eminus), Apache-2.0) e ideas de DFTK ([github.com/JuliaMolSim/DFTK.jl](https://github.com/JuliaMolSim/DFTK.jl), MIT). VelloTB está en [github.com/iagolirapasssos/vello-tb](https://github.com/iagolirapasssos/vello-tb).

[[references]]

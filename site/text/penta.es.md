# Penta-grafeno: los modelos tight binding publicados al lado del nuestro

> Nguyen, Vu y Tran publicaron en 2020 un modelo tight binding para el penta-grafeno [@nguyen2020]. Aquí el mismo material se calcula con VelloTB, y cada pregunta de aquel trabajo se le hace a nuestro modelo: vecinos, energías on-site, overlap, campo eléctrico y coeficiente Seebeck.

[[downloads]]

**El original:** [T.-K.-Q. Nguyen, T.-T. Vu y V.-T. Tran, *Tight-binding description for the electronic band structure of penta-graphene*, Semicond. Sci. Technol. **35**, 095037 (2020)](https://doi.org/10.1088/1361-6641/ab98d9). El modelo ajustado y los resultados de aquel artículo son de sus autores, y a ellos corresponde el crédito. Esta página no es investigación nueva. Existe solo para mostrar la precisión de la herramienta, con cálculos, gráficos y código nuestros.

Del artículo de 2020 leímos solo el resumen, porque el texto completo es de pago. Por eso esta página no repite sus tablas ni compara curva con curva. Los números de los otros trabajos vienen de textos abiertos, y todos los que dicen “VelloTB” se calcularon aquí.

## 1. El material

El penta-grafeno es una lámina de carbono hecha solo de pentágonos, propuesta en 2015 [@zhang2015]. La celda es cuadrada, de 3,64 Å, con seis átomos de dos tipos. Dos de ellos, C1, tienen cuatro vecinos y están en el plano del medio. Los otros cuatro, C2, tienen tres vecinos y forman pares, la mitad 0,6 Å por encima del plano y la mitad 0,6 Å por debajo.

[[fig:structure]]

[[projects]]

La estructura completa, átomo por átomo, en VelloScript. Es la misma lámina que abre el botón de arriba:

[[code:sheet]]

## 2. Qué hizo el trabajo de 2020

Según el resumen, los autores armaron un modelo con parámetros ajustados a cálculos de primeros principios. Lo compararon con modelos anteriores, incluyeron vecinos más lejanos y probaron el efecto de las energías on-site, los hoppings y el overlap en las bandas. Eligieron un conjunto que reproduce las bandas cerca del nivel de Fermi y lo usaron con un campo eléctrico vertical. Dos resultados se destacan: el campo cambia mucho el gap, y el Seebeck intrínseco es unas 67 veces el del grafeno.

## 3. La misma ecuación, con otro origen de los números

Los dos modelos resuelven la misma ecuación:

[[eq:secular]]

La diferencia está en $t$ y $s$. En el modelo ajustado son parámetros, cambiados hasta que las bandas se parecen a las de DFT. En el nuestro salen de los orbitales del carbono:

[[eq:helmholz]]

Las formas y las energías de los orbitales son las que Kienle, Cerda y Ghosh ajustaron al grafeno, con $K=2{,}8$ [@kienle2006]. **Nada se ajustó al penta-grafeno.** Entonces lo que sigue es una predicción, y puede fallar.

## 4. Bandas y gap

[[fig:bands]]

[[table:gaps]]

Nuestro gap es directo, en Γ, y los bordes de las dos bandas están casi por completo en los átomos C2: {{top}} % en la valencia y {{bottom}} % en la conducción. El valor queda cerca de los cálculos DFT comunes y del modelo de Bravo y colaboradores [@bravo2018]. Queda por debajo del funcional híbrido y de G₀W₀, que corrigen el gap que la DFT común subestima. El modelo con un orbital π por átomo C2 [@stauber2016] da un gap bastante mayor, y sus propios autores desplazan las bandas 2,3 eV para compararlas con DFT.

## 5. Un ingrediente a la vez

Estas son las tres preguntas del trabajo de 2020, hechas a nuestro modelo.

[[fig:range]]

- **Vecinos.** Solo con los primeros vecinos el gap es {{near}} eV. Cae a la mitad cuando entra la segunda capa, vuelve a subir con la tercera y deja de cambiar después de unos 4 Å. Cortar demasiado pronto da un número equivocado que parece bueno.
- **Overlap.** Con los mismos hoppings y $S=1$, el gap sube de {{gap}} a {{plain}} eV. El overlap no es un detalle en este material, y un modelo ortogonal solo acierta porque sus hoppings se ajustaron para compensarlo.
- **Energías on-site.** Desplazar los átomos C1 en 1 eV cambia el gap en solo {{shift}} eV, porque los bordes de las bandas viven en los átomos C2.

## 6. Un campo eléctrico a través de la lámina

El campo vertical cambia la energía de cada átomo con la altura:

[[eq:field]]

donde $2h=1{,}2$ Å es la distancia entre las dos capas de C2. A 1 V/Å quedan separadas por 1,2 eV, y el gap cae:

[[fig:field]]

Eso concuerda con lo que dice el resumen de 2020. En nuestro modelo el gap pasa de {{gap}} a {{f1}} eV a 1 V/Å y a {{f2}} eV a 2 V/Å. Son campos altos, y aquí la carga no se redistribuye para apantallarlos. Con ese apantallamiento, el efecto debe ser menor.

## 7. El Seebeck

Sin dispersión, la termopotencia solo depende del número de canales abiertos $M(E)$, que las bandas dan:

[[eq:thermo]]

[[fig:seebeck]]

A 300 K el pico calculado es {{peak}} µV/K en el penta-grafeno y {{graphene}} µV/K en el grafeno, una razón de {{ratio}}. El resumen de 2020 habla de 67. La razón tiene un origen simple. En un semiconductor el pico sigue al gap,

[[eq:peak]]

y el grafeno no tiene un gap que lo haga crecer. Con la misma cuenta, una razón de 67 pide un gap cercano a 3,6 eV. Es una estimación nuestra, ya que no sabemos qué gap tiene aquel modelo. Un Seebeck tan grande tampoco garantiza un buen termoeléctrico, porque en medio del gap casi no hay corriente.

## 8. Qué modelo usar

| | Modelo ajustado (2020) | VelloTB, de los orbitales |
|---|---|---|
| Origen de los números | ajuste a las bandas del penta-grafeno | orbitales del carbono, ajustados al grafeno |
| Cerca del nivel de Fermi | hecho para acertar | {{gap}} eV de gap, sin ajuste |
| Otra geometría o deformación | depende de cómo cambian los parámetros con la distancia | los hoppings se calculan de nuevo para cada distancia |
| Otros materiales | necesita un nuevo ajuste | 62 elementos, con menos precisión |
| Overlap | probado en el artículo | siempre incluido |

Para reproducir las bandas de esta lámina, un modelo ajustado es mejor. Para cintas, tubos, defectos o una lámina deformada, el nuestro ya da una primera respuesta. Los dos caminos se juntan: quien tenga la tabla del artículo puede pegarla en el programa.

## 9. Cómo reproducirlo en la IDE

Abra la [IDE](https://iagolirapasssos.github.io/vello-tb/) y siga la línea del resultado que quiere. Lo que no está en la tabla puede quedar como viene.

| Resultado | Abra | Active | Desactive |
|---|---|---|---|
| Bandas y gap (sección 4) | **Nuevo > Penta-grafeno** | Ya viene listo: Bandas y Densidad de estados, camino `G-X-M-G` | El resto ya viene desactivado |
| Vecinos (sección 5) | El mismo proyecto | **Modelo > Alcance y base > Radio de corte**, con *rc* de 2 a 6 Å, un valor cada vez | El resto |
| Sin overlap (sección 5) | El mismo proyecto | Bandas | **Modelo > Alcance y base > Orbitales con overlap** |
| Campo eléctrico (sección 6) | El mismo proyecto | **Estudio > Barrido del gap: Sí**. En Opciones, *Campo en z (V/Å)*, de 0 a 2, paso 0,5. Para un solo campo, **Modelo > Campos y carga > Ez** | Densidad de estados, para ir más rápido |
| Seebeck (sección 7) | Solo en el computador | `npx velo run --release papers/penta.velo`. En la IDE, la Conductancia es para hilos y cintas, no para láminas | – |

Después pulse **Correr**. Los valores de un artículo entran en **Modelo > Hoppings > Pegar valores ya calculados**.

En VelloScript, el gap en función del campo cabe en pocas líneas:

[[code:field]]

El programa que hizo todos los números de esta página es [papers/penta.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/penta.velo).

[[references]]

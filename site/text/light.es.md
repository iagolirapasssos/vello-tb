# Buenas bandas, luz equivocada: ¿qué modelo tight binding sirve para la óptica?

> En 2025, A. Ghosh, A. M. Schankler y A. M. Rappe mostraron que un modelo tight binding puede acertar las bandas y fallar en la luz [@ghosh2025]. Rehicimos la comparación para una capa de MoS₂, con un DFT propio y siete modelos en VelloTB. La conclusión de ellos se confirma. Para esta página, el programa ganó un cálculo nuevo, opcional: la corriente que la luz crea por sí sola en el material.

[[downloads]]

**El original:** [A. Ghosh, A. M. Schankler y A. M. Rappe, *Choosing tight-binding models for accurate optoelectronic responses*, Phys. Rev. B **111**, 125203 (2025)](https://doi.org/10.1103/PhysRevB.111.125203). La pregunta, el modo de comparar y la conclusión son de los autores, y a ellos corresponde el crédito. **Esta página no es investigación nueva. Existe solo para mostrar la precisión de la herramienta.** Para hablar del tema, cite el artículo de ellos.

No se copió ninguna figura del original ni se leyó ninguna de sus curvas. Todo lo que está en los gráficos se calculó aquí, incluida la referencia de DFT. Del artículo citamos solo los números de la Tabla I.

## 1. El resultado en una tabla

[[table:summary]]

[[projects]]

## 2. La referencia: un DFT propio

El artículo usa Quantum ESPRESSO y no publica las funciones de onda. Entonces hicimos nuestro DFT, con el programa GPAW [@gpaw2024]: funcional PBE, ondas planas de 400 eV, malla de 24 por 24 puntos y 48 bandas. El gap en K sale {{gap}} eV. El espín-órbita quedó fuera, como en el artículo.

Todo lo que sigue se compara con ese cálculo. No es el experimento: el DFT subestima el gap, y ninguna de estas cuentas incluye la atracción entre electrón y hueco.

## 3. Los siete modelos

- **Once orbitales, Wannier.** Los cinco d del molibdeno y los tres p de cada azufre, tomados de nuestro DFT. En dos versiones: con todos los hoppings, y solo hasta los segundos vecinos.
- **Cinco orbitales, Wannier.** Solo los d, también en dos versiones.
- **Tres bandas.** El modelo de Liu y colaboradores, con $d_{z^2}$, $d_{xy}$ y $d_{x^2-y^2}$ y hoppings hasta los terceros vecinos [@liu2013].
- **Cinco bandas.** El de Wu, Qu y MacDonald, que añade $d_{xz}$ y $d_{yz}$ [@wu2015].
- **Once orbitales, Slater-Koster.** El de Silva-Guillén y colaboradores, con siete hoppings y cinco energías [@silva2016]. Tiene [una página propia](../../tmd/es/).

Los modelos de Wannier [@marzari1997] salen de las propias funciones de onda. Proyectamos los estados del DFT en los orbitales atómicos $g_j$, hacemos ortogonal el resultado y sumamos las fases:

[[eq:wannier]]

El artículo da un paso más y busca las funciones de Wannier más compactas. Nosotros paramos en la proyección.

## 4. Las bandas: casi todos aciertan

El error es la distancia media hasta el DFT, en la zona entera:

[[eq:bands]]

[[fig:bands]]

[[table:models]]

Si se eligiera solo por las bandas, los modelos de tres y de cinco bandas parecerían excelentes: {{three}} y {{five}} meV en las dos bandas alrededor del gap.

## 5. La luz: el orden cambia

La absorción depende de cómo cambian los estados con $\mathbf k$, y no solo de las energías:

[[eq:velocity]]

[[fig:sigma]]

El modelo de once orbitales de Wannier sigue la forma del DFT, con el pico cerca de un tercio más alto. El de tres bandas sale demasiado alto en toda la franja y pone un pico cerca de 3,3 eV, donde el DFT tiene un valle. Sus dos bandas son buenas, y sus estados no: falta el azufre, que participa en los estados junto al gap.

El error de la luz se mide en la franja visible:

[[eq:error]]

[[fig:scatter]]

Si las buenas bandas garantizaran buena luz, los puntos subirían juntos, de izquierda a derecha. No suben. El modelo de Slater-Koster con once orbitales tiene las peores bandas del grupo y una de las mejores luces, porque también se ajustó a los orbitales.

## 6. La corriente que crea la luz

En un cristal sin centro de inversión, la luz mueve los electrones hacia un lado, sin ningún voltaje aplicado. Es la corriente de desplazamiento, o *shift current* [@sipe2000]. Su tamaño es

[[eq:shift]]

con la misma convención de Ibañez-Azpiroz y colaboradores [@ibanez2018]. El vector $\mathbf R_{cv}$ dice cuánto se mueve el centro de la carga cuando el electrón salta de la valencia a la conducción:

[[eq:vector]]

Depende de las fases de los estados, así que es la prueba más difícil:

[[fig:shift]]

- **Once orbitales, Wannier:** es el que más se parece al DFT, pero solo en parte. La semejanza entre las curvas es de {{shift11}}, en una escala en que 1 es igual.
- **Cinco orbitales, Wannier:** las curvas no se parecen, y el tamaño sale demasiado grande.
- **Slater-Koster, once orbitales:** acierta la luz, pero la corriente sale con el signo cambiado cerca de 2,6 eV, y demasiado grande.
- **Tres y cinco bandas:** el signo sale cambiado, y el pico es unas {{times}} veces el del DFT.

El artículo encuentra el mismo orden. Allí la corriente del modelo de once orbitales concuerda mejor que la nuestra. Parte de la diferencia debe venir de nuestras funciones de Wannier, menos compactas, y de la posición de los orbitales, que tratamos como puntos. También notamos que el DFT cambia un poco con el número de bandas usado en la cuenta.

Los modelos de tres y de cinco bandas dan exactamente la misma luz. El espejo en el plano del metal separa $d_{xz}$ y $d_{yz}$ de los otros tres orbitales, y la luz en el plano no une los dos grupos.

@@ En VelloTB la corriente viene de `shift_at`, en `tb_analysis`, con la segunda derivada del hamiltoniano, que un modelo con pocas bandas necesita para que la suma cierre. Las pruebas de la biblioteca la comparan con derivadas numéricas y comprueban que desaparece en un cristal con inversión.

## 7. Lo que se añadió al programa

La corriente de desplazamiento es nueva y **viene desactivada**. Sin ella, nada cambia en sus proyectos. Para activarla:

- **En la IDE:** **Estudio > Luz**, elija **Sí**, abra **Opciones** y marque la dirección. La primera letra es la de la corriente, y las otras dos, la de la luz. Aquí es *yyy*.
- **En el archivo del proyecto:** `study: {optics: {on: true, shift: [yyy]}}`.

La luz de modelos de Wannier90 también es nueva. No se activa sola, porque los archivos no dicen la forma de los orbitales, solo el centro. Elija **Sí** en **Estudio > Luz**.

## 8. Cómo reproducirlo en la IDE

Abra la [IDE](https://iagolirapasssos.github.io/vello-tb/) y siga la línea del resultado que quiere. Lo que no está en la tabla puede quedar como viene.

| Resultado | Abra | Active | Desactive |
|---|---|---|---|
| Tres bandas: luz y corriente (secciones 5 y 6) | **Nuevo > Corriente creada por la luz en MoS2** | Ya viene listo: Bandas, Luz hasta 8 eV con 401 puntos, ancho 0,1 eV, malla 24 × 24 × 1 con factor 1, polarización en x, y *yyy* | El resto ya viene desactivado |
| Cinco bandas | El mismo proyecto, con **Modelo > Elegir modelo > MoS2, five bands (Wu)** | Lo mismo | El resto |
| Slater-Koster | El mismo proyecto, con **MoS2, 11 orbitals (Silva-Guillen) > También su material** | Lo mismo | **Modelo > Física a incluir > Acoplamiento espín-órbita**, si está activado |
| Wannier, once orbitales | El mismo proyecto. Después **Modelo > Modelos desde archivos > Wannier90 _hr.dat** y elija juntos `mos2-11-all_hr.dat`, `mos2-11_centres.xyz` y `mos2.win`. En *Electrones en estas bandas*, escriba 14 | **Estudio > Luz: Sí**, con *yyy* | El resto |
| Wannier, cinco orbitales | Lo mismo, con `mos2-5-all_hr.dat` y `mos2-5_centres.xyz`, y 2 electrones | Lo mismo | El resto |
| Solo hasta los segundos vecinos | Los archivos con `nnn` en el nombre | Lo mismo | El resto |

Después pulse **Correr**. Los gráficos **Conductividad óptica** y **Corriente de desplazamiento** están en **Resultados**, con un botón para descargar los números.

[[files]]

## 9. El código

El modelo de tres bandas, con la corriente activada:

[[code:short]]

Lo mismo con un archivo de Wannier90, para correr en el computador:

[[code:files]]

Los siete modelos y las comparaciones están en [papers/light.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/light.velo), el DFT en [papers/light-gpaw.py](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/light-gpaw.py), y los archivos de Wannier en [papers/wannier](https://github.com/iagolirapasssos/vello-tb/tree/main/papers/wannier).

## 10. Lo que esta comparación muestra y lo que no

- **Muestra** que el error de las bandas no sirve para elegir un modelo para la luz, como dice el artículo.
- **Muestra** que tener todos los orbitales del gap pesa más que tener muchos hoppings.
- **No muestra** los números del artículo uno por uno. El DFT, la malla (24 por 24 en vez de 400 por 400) y el ancho (0,1 en vez de 0,02 eV) son otros.
- **No es el espectro medido**, en el que mandan los excitones.

[[references]]

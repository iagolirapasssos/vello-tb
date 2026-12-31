# Fotoemisión del grafeno: un experimento repetido en la computadora

> Cuando la luz arranca electrones del grafeno, cada estado de las bandas aparece con un brillo distinto. En octubre de 2026, C. Schmitt y colaboradores midieron ese brillo con luz lineal y circular y mostraron que sirve de patrón para calibrar otros experimentos [@schmitt2026]. Aquí las figuras del grafeno de aquel trabajo se calculan con VelloTB y se ponen junto a los puntos medidos.

[[downloads]]

**El original:** [C. Schmitt, H. Kirschner, J. Erhardt, L. Gehrig, P. Keßler, K. Strauß, M. Spring, B. Liu, S. Enzner, A. Gottwald, V. Feyer, T. Kim, C. Cacho, C. Jozwiak, A. Bostwick, E. Rotenberg, L. Plucinski, F. S. Tautz, R. Claessen, S. Soubatch y S. Moser, *Turning graphene into an intensity gauge for Angle-Resolved Photoemission Spectroscopy*, Phys. Rev. Research 8, 043081 (2026)](https://doi.org/10.1103/7ddz-xy1y), publicado con la licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Las muestras, las medidas, el método y las conclusiones son de los autores, y a ellos corresponde todo el crédito. **Esta página no es investigación nueva. Existe solo para mostrar la precisión de la herramienta.** Para hablar del tema, cite el artículo de ellos.

No se copió ninguna figura del original. Los dibujos y los textos son nuestros. Los puntos marcados como “medido” son valores que leímos de los gráficos del artículo. Los datos brutos de los autores están en [el repositorio de la Universidad de Würzburg](https://doi.org/10.58160/uaabat31rcvf42nu) y no se usaron aquí.

## 1. El resultado en una tabla

[[table:summary]]

La última columna importa. Las filas con “no” son predicciones: nada del experimento entró en ellas. Las filas con “sí” usan las ondas que los autores midieron, y prueban solo nuestra parte de la cuenta: las bandas, la interferencia entre los átomos y la geometría de la luz.

**En una frase:** con las ondas medidas, el programa repite el experimento; con el átomo de carbono solo, acierta el primer cambio de signo de la luz circular y falla en los otros dos.

## 2. Lo que se mide

Un fotón de energía $h\nu$ entra, y un electrón sale con lo que sobra. La dirección en que sale dice el momento que tenía en el cristal:

[[eq:energy]]

$W$ es la función de trabajo y $\mathbf G$ es un vector de la red recíproca. El detector cuenta electrones, y la cuenta mezcla tres cosas: la respuesta $\chi$ del detector, el flujo de fotones y la sección eficaz del material:

[[eq:measured]]

La sección eficaz es la parte de la física, y es lo que el programa calcula. Las geometrías del artículo:

- **NI:** la luz llega por la normal de la muestra.
- **FWD y BWD:** la luz llega a 45°, y el electrón sale hacia un lado o hacia el otro.
- **Luz circular:** a 65° de la normal, a lo largo de Γ–M.

## 3. La lámina

Es el grafeno de siempre, con un orbital $p_z$ por átomo y $t=2{,}7$ eV:

[[eq:secular]]

$\mathbf n_j$ son los tres primeros vecinos. Las dos componentes $c_A$ y $c_B$ dicen cuánto del estado está en cada átomo de la celda, y con qué signo. Este es el código completo de la estructura:

[[code:sheet]]

[[projects]]

## 4. Cuánto brilla cada estado

La amplitud suma lo que sale de cada orbital. Si las ondas de los dos átomos llegan juntas, el estado brilla; si llegan opuestas, desaparece:

[[eq:intensity]]

$\boldsymbol\epsilon$ es el campo eléctrico de la luz y $\mathbf M_a$ es el dipolo del orbital $a$. Desde un orbital $\ell_0$, la luz solo lleva a ondas con $\ell_0+1$ y $\ell_0-1$ [@goldberg1981]. Del $2p$ salen una onda $s$ y una onda $d$, cada una con su tamaño $R_\ell$ y su fase $\delta_\ell$:

[[eq:dipole]]

[[eq:radial]]

Aquí $u(r)$ es la forma radial del orbital y $w_\ell(r)$ es la onda que sale. El artículo llama a los dos tamaños $|g|$ (onda $s$) y $|f|$ (onda $d$), como en un trabajo anterior del grupo [@kern2023], y $\Delta\sigma$ es la diferencia de fase entre ellas.

## 5. La onda que sale del átomo

El experimento mide $|g|$, $|f|$ y $\Delta\sigma$. ¿Se pueden calcular sin ningún dato? El programa resuelve el átomo de carbono desde cero, con teoría del funcional de la densidad [@vosko1980]:

[[eq:atom]]

La energía total sale {{total}} hartree, igual a la de la tabla del NIST hasta el quinto decimal [@kotochigova1997]. Después resuelve la onda que sale en el potencial del mismo átomo:

[[eq:wave]]

Un electrón rápido siente menos el canje que los electrones quietos. Usamos la forma de Hara [@hara1967], en la que $\eta$ compara su velocidad con la de los otros:

[[eq:exchange]]

El resultado, con un único factor de escala para el par $s$ y $d$:

[[fig:waves]]

**Aquí el átomo solo falla.** En la medida, la onda $s$ casi desaparece cerca de 43 eV, donde la onda $d$ tiene su máximo. Es un mínimo del tipo que describió Cooper [@cooper1962]. En el átomo libre las dos curvas son lisas, y la onda $d$ es siempre la mayor; en la medida, la $s$ manda casi todo el tiempo. Los autores llegan a la misma conclusión: el entorno del átomo en el sólido cambia la onda que sale.

La fase cuenta una historia parecida:

[[fig:phase]]

La nuestra pasa por cero en {{flip}} eV, o en {{flip_ground}} eV si el canje es el del estado fundamental. El artículo encuentra cero en 32 eV. Después, la fase medida sube hasta $2\pi$ en 62 eV, y la del átomo no.

La nube del orbital queda más cerca. El artículo ajusta la densidad del DFT a un orbital de tipo hidrógeno y encuentra una carga nuclear de 2,8:

[[eq:cloud]]

Nuestro átomo, sin ningún dato de ellos, da **{{z}}** cuando se compara la onda $rR(r)$, y {{z_shell}} cuando se compara la carga en cada capa:

[[fig:cloud]]

El número depende de lo que se ajusta. Con la densidad $R^2$ sola, que pesa más cerca del núcleo, sale {{z_bare}}. Nuestra nube es más apretada allí que la de una carga única.

Con una carga única, las ondas que salen son ondas de Coulomb, y el artículo muestra sus cuadrados:

[[fig:coulomb]]

Los puntos del artículo caen sobre la curva de la izquierda, con una diferencia media de {{push}}. Corresponde a un electrón **empujado** por el núcleo, que es el signo de la fórmula tal como está impresa. Con el electrón atraído por el ion, el caso físico, el mínimo de la onda $s$ desaparece, como se ve a la derecha. No logramos repetir la curva de fase de la Fig. 11(a) a partir de las fórmulas impresas. Puede ser una convención que no identificamos, y solo los autores pueden decirlo.

En el programa hay cuatro opciones para esta onda: `atom` (el átomo resuelto aquí, el valor predeterminado), `hydrogen` (una sola carga), `plane` (onda plana) y `measured` (la tabla leída del artículo, solo para el carbono).

## 6. La herradura

Un corte 1,35 eV por debajo del cruce de las bandas es casi un círculo alrededor de K, con radio de {{small}} a {{large}} Å⁻¹. El detector no ve el círculo entero. De un lado, las ondas de los dos átomos se cancelan [@shirley1995], y queda una herradura:

[[fig:horseshoe]]

La línea a trazos es el contorno de la banda. El artículo sigue la intensidad a lo largo de él, por el ángulo $\beta$, para cada energía. Primero la medida:

[[fig:beta-read]]

La cuenta con las ondas medidas:

[[fig:beta-ours]]

Y solo con el átomo libre:

[[fig:beta-atom]]

En el caso BWD la diferencia salta a la vista: la franja oscura cerca de 43 eV viene del mínimo de la onda $s$, y el átomo libre no la tiene. Los números dicen lo mismo. Esta es la distancia media entre la forma calculada y la medida, con cada fila de energía de 0 a 1:

[[table:miss]]

- **BWD:** {{back}} con las ondas medidas, contra {{back_atom}} con el átomo libre.
- **NI:** {{normal}}. Sumar la dispersión en los tres primeros vecinos lo mejora a {{normal_near}}.
- **Una salvedad:** con la luz en la normal, solo cuenta la onda $d$. El $|f|$ de la Fig. 5 da una franja brillante más estrecha en energía que la del mapa medido. Por eso, en NI la onda medida no supera a la del átomo.

## 7. Luz circular

La luz circular suma las dos polarizaciones con un cuarto de vuelta de retraso. El dicroísmo compara las dos manos:

[[eq:light]]

Cerca de K, la señal viene del encuentro de las ondas $s$ y $d$:

[[eq:sine]]

Entonces el dicroísmo mide la fase, que la luz lineal no muestra. Con dos ondas iguales y fase de $\pm\pi/2$, las puntas de la zona quedan azules de un lado y naranjas del otro, y cambian de color con el signo de la fase:

[[fig:geometric]]

[[fig:shift]]

**Con la energía, el color cambia tres veces.** El artículo lo ve en 32, 55 y 62 eV:

[[fig:dichroism]]

- **Con las ondas medidas,** nuestros cambios caen en las tres energías, porque la fase vino de ellas. La prueba aquí es la forma de la curva entre los cambios. El valle estrecho en 43 eV es el mínimo de la onda $s$.
- **Con el átomo libre,** el primero sale en {{flip}} eV y los otros no aparecen.
- **Con la dispersión en toda la lámina,** las veces que haga falta, el cambio va a {{flip_layer}} eV. El valor depende mucho del potencial elegido entre los átomos, así que no lo contamos como predicción.
- **La altura no es comparable.** Los valores del artículo llegan a ±1 y el texto no explica la escala. Nuestro máximo es 0,64, y multiplicamos las curvas para que quepan en el mismo gráfico.

En 47 eV la fase está lejos de cero, y cada punta tiene un color. Cerca de 55 eV la fase es un múltiplo de $\pi$, y los colores cambian de naturaleza:

[[fig:at47]]

Las bandas a lo largo de K–M–K′ muestran el paso:

[[fig:cuts]]

## 8. Cuando aparecen los vecinos

En 60 eV la señal de la fase casi desaparece. Lo que queda viene del electrón que choca con los átomos vecinos antes de salir, el efecto Daimon [@daimon1993,boban2025]. En el programa, la onda que sale $\mathbf D_0$ encuentra a los otros átomos una vez, o las veces que haga falta [@beeby1968]:

[[eq:scatter]]

$G$ lleva la onda de un átomo a otro, y $t_\ell$ dice cómo la desvía cada átomo. El potencial entre los átomos junta las nubes de los vecinos [@mattheiss1964]. Con fase cero y solo los primeros vecinos, cada punta queda con dos mitades de colores opuestos, y se invierten al cruzar el punto K en energía, como en las Figs. 3(c) y 4 del artículo:

[[fig:slices]]

@@ En la IDE: **Estudio > Fotoemisión (ARPES) > Dispersión en los otros átomos**. Viene apagada.

## 9. Con la luz en el plano de K

Si la luz viene a lo largo de Γ–K, dos puntas quedan en su plano. Allí, por simetría, las dos manos dan casi lo mismo, y la punta pierde el color:

[[fig:corner]]

[[fig:nine]]

Es el patrón de la Fig. 9 del artículo, medido en el ALS con 90 eV.

## 10. El grafeno como patrón

Esta es la idea central del artículo. Si la sección eficaz del grafeno es conocida, medir el grafeno y otro material en el mismo aparato elimina el detector y el haz de la cuenta:

[[eq:gauge]]

Calculamos la sección eficaz del grafeno en la geometría de la línea I05 de Diamond, con luz a 50° de la normal, sumada en un disco de 0,2 Å⁻¹ alrededor de K. Después rehicimos la cuenta del artículo con sus intensidades:

[[fig:gauge]]

- **Grafeno:** nuestra curva queda, en promedio, a {{gauge}} de la curva del artículo, en una escala de 0 a 1. Con el átomo libre la diferencia es {{gauge_atom}}.
- **Haz y detector:** el pico en 43,7 eV y la subida después de 60 eV salen en los dos. Los niveles difieren porque el cero de los ejes de las Figs. 12(a) y 12(b) no está impreso.
- **Indeneno:** la sección eficaz sale con el máximo cerca de 52 eV y el mínimo cerca de 62 eV, como en el artículo.
- **Una elección nuestra:** el artículo no dice de qué lado de K llega la luz. Uno de los lados da su curva y el otro no. Usamos el que la da.

Las bandas del grafeno en esa geometría, con luz lineal:

[[fig:six]]

**Lo que no se calculó:** las bandas del indeneno, de la Fig. 6(a). El artículo no da un modelo para ellas, y no quisimos inventar uno.

## 11. Ruido y partes

El artículo limpia los mapas separando cada uno en partes, de la más fuerte a la más débil, con la descomposición en valores singulares:

[[eq:svd]]

Hicimos lo mismo con **nuestro** mapa y ruido generado en la computadora, en 41 giros de la muestra:

[[fig:pieces]]

[[fig:like]]

En nuestro caso, dos partes ya guardan el {{like2}}% de la imagen y ocho guardan el {{like8}}%. En la medida hacen falta ocho para pasar del 90%. Un mapa de verdad tiene más detalle que nuestro ruido.

## 12. El código

Un programa corto, con cada paso de esta página:

[[code:short]]

@@ En la IDE, abra **Estudio**, active **Fotoemisión (ARPES)** y corra. El resultado trae las bandas como las ve el detector y un mapa en una energía. Fotón, luz, ángulos, onda y dispersión están en **Opciones**. Viene apagada, y sin ella nada cambia en los otros estudios. En el archivo del proyecto es `study.arpes`.

El programa que hizo todos los números de la página es [papers/arpes.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/arpes.velo).

## 13. Cómo reproducirlo en la IDE

Abra la [IDE](https://iagolirapasssos.github.io/vello-tb/) y siga la línea del resultado que quiere. Lo que no está en la tabla puede quedar como viene.

| Resultado | Abra | Active | Desactive |
|---|---|---|---|
| La herradura (sección 6) | **Nuevo > Grafeno en la fotoemisión** | Ya viene listo: Fotoemisión (ARPES) con fotones de 34,4 eV, luz lineal p a 45°, onda *medida en el grafeno (2026)*, mapa en −1,35 eV alrededor de K | Bandas en 3D, energía, fonones y Luz ya vienen desactivados |
| Luz circular en toda la zona (sección 7) | **Nuevo > Luz circular en el grafeno** | Ya viene listo: 47 eV, *dicroísmo: izquierda menos derecha*, mapa en −1,2 eV alrededor de Γ | Lo mismo |
| El átomo libre (secciones 6 y 7) | Cualquiera de los dos | **Opciones > Onda del electrón que sale: calculada en cada átomo** | Lo mismo |
| Los vecinos (sección 8) | Cualquiera de los dos | **Opciones > Dispersión en los otros átomos: una vez, en los primeros vecinos** | Vuelva a *ninguna* para comparar |
| Otra energía del fotón o del mapa | Cualquiera de los dos | **Opciones > Energía del fotón** y **Energía del mapa** | Lo mismo |
| Curva de calibración y ruido (secciones 10 y 11) | Solo en el computador | `npx velo run --release papers/arpes.velo gauge` y `npx velo run --release papers/arpes.velo pieces` | – |

Después pulse **Correr**. Las bandas como las ve el detector y el mapa están en **Resultados**.

## 14. Lo que esta comparación muestra y lo que no

- **Muestra** que las bandas y la interferencia entre los átomos, junto con las ondas medidas, repiten los mapas y la curva de calibración del artículo.
- **Muestra** que el átomo resuelto aquí es exacto para un átomo: sus energías son iguales a las del NIST.
- **No muestra** que se pueda prescindir del experimento. El mínimo en 43 eV y los cambios en 55 y 62 eV no salen del átomo libre, y la dispersión en la lámina no los recupera con seguridad.
- **Nuestro grafeno está solo.** El de ellos está sobre carburo de silicio, con hidrógeno o indio debajo.
- **Los puntos medidos** se leyeron de imágenes, con un error de unos pocos por ciento de la altura de cada gráfico.

[[references]]

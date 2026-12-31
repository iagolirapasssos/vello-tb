# MoS₂, MoSe₂, WS₂ e WSe₂: as bandas e a luz de um artigo de 2016, calculadas de novo

> Em 2016, J. Á. Silva-Guillén, P. San-Jose e R. Roldán publicaram parâmetros tight binding para quatro semicondutores de uma camada e calcularam a luz que eles absorvem [@silva2016]. Aqui as tabelas daquele artigo entram no VelloTB como estão impressas. As bandas batem, um número da tabela parece ter um erro de impressão, e a altura da absorção não bate.

[[downloads]]

**O original:** [J. Á. Silva-Guillén, P. San-Jose e R. Roldán, *Electronic Band Structure of Transition Metal Dichalcogenides from Ab Initio and Slater–Koster Tight-Binding Model*, Appl. Sci. **6**, 284 (2016)](https://doi.org/10.3390/app6100284), publicado com a licença [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). O modelo, os parâmetros e as conclusões são dos autores, e a eles cabe o crédito. **Esta página não é pesquisa nova. Ela existe só para mostrar a precisão da ferramenta.** Para usar o modelo em um trabalho, cite o artigo deles.

Os gráficos, os textos e o código são nossos. Onde está escrito “artigo” em uma curva, lemos os pontos da Fig. 5 do original.

## 1. O resultado em uma tabela

[[table:summary]]

[[projects]]

## 2. O modelo

Cada camada tem um plano de metal (Mo ou W) entre dois planos de enxofre ou selênio. Entram os cinco orbitais d do metal e os três orbitais p de cada um dos outros dois átomos: onze ao todo.

O espelho no plano do metal divide os onze em dois grupos que não se misturam. O grupo de seis contém a valência e a condução:

[[eq:basis]]

O artigo escreve a matriz em blocos, com as ligações entre metal e calcogênio, e entre átomos iguais em células vizinhas:

[[eq:blocks]]

[[eq:parts]]

As matrizes $t_i$ saem de sete integrais de Slater e Koster [@slater1954]: $V_{pd\sigma}$, $V_{pd\pi}$, $V_{dd\sigma}$, $V_{dd\pi}$, $V_{dd\delta}$, $V_{pp\sigma}$ e $V_{pp\pi}$. O VelloTB usa as mesmas sete, mais as cinco energias de cada material, e monta a matriz de onze orbitais inteira, vizinho por vizinho. Ele não usa as fórmulas prontas do apêndice. Isso serve de conferência independente.

@@ Na IDE: **Modelo > Escolher modelo**, e procure *11 orbitals (Silva-Guillen)*. No programa eles se chamam `mos2-sk`, `mose2-sk`, `ws2-sk` e `wse2-sk`.

## 3. As bandas

[[fig:bands]]

Os quatro têm o gap direto em K, como o artigo diz. O spin-órbita entra em cada átomo:

[[eq:soc]]

Ele separa as duas bandas de valência em K, muito mais no tungstênio que no molibdênio:

[[table:gaps]]

## 4. Que orbitais fazem cada banda

O artigo insiste em um ponto: não basta acertar as energias, é preciso acertar também de que orbitais cada estado é feito. A parte de cada orbital é

[[eq:share]]

Os valores do modelo no artigo estão entre parênteses. $d_2$ soma $d_{xy}$ e $d_{x^2-y^2}$, e $d_0$ é $d_{3z^2-r^2}$:

[[table:shares]]

A maior diferença é de {{share}}, no WSe₂. Nos outros três, os números são os mesmos do artigo.

## 5. Um número trocado no WS₂

A Tabela 2 do artigo traz $V_{pd\sigma}=7{,}911$ eV para o WS₂. Nos outros três materiais o valor fica entre 3,7 e 5,8 eV. Com 7,911 o modelo não devolve nem os resultados do próprio artigo:

[[table:misprint]]

[[fig:misprint]]

Com 4,911 tudo se encaixa. O primeiro algarismo deve ter sido trocado na impressão. A versão no arXiv traz o mesmo 7,911, e não pudemos perguntar aos autores. O modelo `ws2-sk` do VelloTB usa 4,911.

## 6. A luz

A condutividade diz quanta luz a camada absorve em cada energia. É a fórmula de Kubo, como no artigo, com a soma feita sobre os dois spins:

[[eq:light]]

Perto do gap ela sobe em dois degraus. O primeiro, A, vem da banda de valência de cima; o segundo, B, da de baixo, separada pelo spin-órbita:

[[fig:steps]]

Aqui cada curva do artigo foi multiplicada por um número, escrito ao lado do título, para que as formas possam ser comparadas. As ondulações das nossas curvas nos degraus vêm da malha de pontos $\mathbf k$, que é finita. As posições dos degraus concordam:

[[table:onsets]]

## 7. A altura não bate

Sem o ajuste de escala, a diferença é grande:

[[fig:heights]]

Os picos principais aparecem em energias parecidas, porque dependem só das bandas. Mas a nossa condutividade é maior, por um fator que vai de cerca de 2, nos picos, a cerca de 15, e muda de um material para outro.

Conferimos a nossa altura de duas maneiras:

**Com a teoria.** Perto do gap, os elétrons em K se comportam como partículas de Dirac com massa, e a altura do primeiro degrau não depende do material. São dois vales, um spin em cada um, e na borda a absorção é o dobro da do grafeno por cone:

[[eq:step]]

O nosso primeiro degrau fica entre {{low}} e {{high}} $e^2/h$. É um pouco mais, como se espera quando as bandas não são cones perfeitos. O do artigo fica entre 0,1 e 0,4.

**Com um DFT próprio.** Calculamos o MoS₂ com DFT, sem usar tight binding. Um pouco acima do gap a condutividade dá {{dft}} $e^2/h$, e o modelo dá {{sk}}, os dois sem spin-órbita. No artigo, depois do segundo degrau, ela fica em cerca de 0,9. Os detalhes estão em [outra página](../../light/pt/).

A nossa altura fica acima do DFT, mas na mesma escala dele e da teoria. Por isso confiamos nela. Não sabemos de onde vem a do artigo. Pode ser uma questão de unidades ou de escala do gráfico, e só os autores podem responder. As conclusões deles sobre os degraus não dependem disso.

## 8. Como reproduzir na IDE

Abra a [IDE](https://iagolirapasssos.github.io/vello-tb/) e siga a linha do resultado que você quer. O que não está na tabela pode ficar como vem.

| Resultado | Abra | Ligue | Desligue |
|---|---|---|---|
| Bandas e luz do WS₂ (seções 3 e 6) | **Novo > Luz no WS2** | Já vem pronto: spin-órbita, Bandas e Luz até 3,5 eV, com 351 pontos, largura 0,02 eV, malha 4 vezes a principal e só a polarização em x | O resto já vem desligado |
| Outro material | O mesmo projeto. Em **Modelo > Escolher modelo**, ache o material e aperte **Com o material dele** | Confira que **Modelo > Física a incluir > Acoplamento spin-órbita** e **Estudo > Luz** continuam ligados | O resto |
| Gap sem spin-órbita (seção 3) | O mesmo projeto | Bandas | **Modelo > Física a incluir > Acoplamento spin-órbita** |
| Parte de cada orbital (seção 4) | O mesmo projeto | **Estudo > Bandas > Opções > Cores das bandas: Cada orbital** | Spin-órbita |
| O número impresso, 7,911 (seção 5) | O mesmo projeto. Em **Modelo > Hoppings > S-W**, escreva 7.911 em “pd sigma” | Bandas | Spin-órbita |

Depois aperte **Rodar**. O gráfico da luz fica em **Resultados**, em unidades de $e^2/4\hbar$. Para passar a $e^2/h$, multiplique por $\pi/2$.

## 9. O código

[[code:short]]

@@ Este programa roda na aba **VelloScript** da IDE e no computador.

O programa que fez todos os números da página é [papers/tmd.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/tmd.velo): `npx velo run --release papers/tmd.velo bands` e `npx velo run --release papers/tmd.velo light MoS2`.

## 10. O que esta comparação mostra e o que não mostra

- **Mostra** que a matriz montada vizinho por vizinho dá as mesmas bandas e os mesmos orbitais que as fórmulas do artigo.
- **Mostra** que a posição dos degraus A e B sai certa.
- **Não mostra** o espectro medido. Nestes materiais o elétron e o buraco se atraem muito, e a luz é absorvida em picos abaixo do gap, os éxcitons. Nem o artigo nem esta conta os incluem.
- **O gap é o do DFT**, menor que o verdadeiro, porque os parâmetros foram ajustados a ele.

[[references]]

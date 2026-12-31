# Nanotubos de carbono em campos magnéticos: um artigo calculado de novo

> Em 1996, Hiroshi Ajiki e Tsuneya Ando calcularam o que um campo magnético atravessado em um nanotubo de carbono faz com os elétrons dele, primeiro átomo por átomo e depois com uma teoria de poucas ondas. Aqui, todos os gráficos daquele artigo são calculados de novo com o VelloTB. Cada equação é explicada, com o código em VelloScript que a resolve e o lugar da IDE onde você pode mudá-la.

**O original:** [H. Ajiki e T. Ando, *Energy Bands of Carbon Nanotubes in Magnetic Fields*, J. Phys. Soc. Jpn. **65**, 505–514 (1996), doi:10.1143/JPSJ.65.505](https://doi.org/10.1143/JPSJ.65.505). As equações abaixo mantêm os números dele, para você acompanhar os dois lado a lado. As palavras, o código e os gráficos são nossos.

[[projects]]

## O que saiu

[[table]]

- Todos os gráficos do artigo saíram com as mesmas formas e escalas, e as duas teorias dele concordam entre si aqui como concordam lá.
- Um número não bate: a última linha da tabela. Nossos resultados de tight binding e de k·p são iguais entre si e também seguem a reta da própria Fig. 10 do artigo, então acreditamos que o valor impresso no texto dele seja um engano. Não pudemos perguntar aos autores.

## 1. O tubo

Um tubo é uma tira de grafeno enrolada. Dois números inteiros dizem qual tira: o vetor $\mathbf L = n\,\mathbf a_1 + m\,\mathbf a_2$ dá uma volta no tubo. Com $a = 2{,}46$ Å o parâmetro de rede, o comprimento dele, o comprimento $T$ da célula ao longo do eixo e o ângulo quiral são

$$L = a\sqrt{n^2 + nm + m^2}, \qquad T = \frac{\sqrt3\,L}{\gcd(2n+m,\,2m+n)}, \qquad \tan\eta = \frac{\sqrt3\,m}{2n+m}$$

O artigo estuda tubos zigzag, $(m,0)$, e armchair, $(m,m)$. Ele os escreve com vetores a 120° um do outro, $\mathbf L = n_a\mathbf a + n_b\mathbf b$, então o $n_a$ dele é o nosso $n+m$ e o $n_b$ é o nosso $m$. O resto de $n-m$ dividido por 3 decide tudo sobre ser metal: $\nu = 0$ é metal, $\nu = \pm1$ é semicondutor.

[[code:tube]]

**Na IDE:** Estrutura, Forma, Nanotubo, e depois *n* e *m*.

## 2. Um orbital em cada átomo

Os elétrons perto do nível de Fermi vivem nos orbitais $p_z$, que apontam para fora da superfície. O artigo escreve cada estado como uma soma de Bloch sobre os $2N$ átomos da célula (eqs. 2.1 e 2.2) e guarda um só número, o hopping $-\gamma_0$ entre vizinhos (eq. 2.8):

$$H_{ij}(k) = -\gamma_0 \sum_{\text{vizinhos}} e^{ik\,(y_j - y_i)}, \qquad \gamma_0 = -\int \Phi_0^*(\mathbf r-\mathbf R_i)\,\mathcal H'\,\Phi_0(\mathbf r-\mathbf R_j)\,d\mathbf r$$

As energias são os autovalores dessa matriz, de $4m$ por $4m$ em um tubo zigzag ou armchair. O modelo *Graphene pz, first neighbours* é exatamente isso, com $\gamma_0 = 2{,}7$ eV.

Há uma diferença. O VelloTB sabe que, em uma superfície curva, os orbitais de dois vizinhos se inclinam um em relação ao outro, e diminui um pouco o hopping. O artigo não faz isso. Para ter o modelo dele, escolha *sem ângulos* em **Modelo, Alcance e base, Eixos dos orbitais**, ou escreva

```yaml
model: {use: graphene-pz, frames: scalar}
```

## 3. O campo magnético: a fase de Peierls

O campo magnético entra pelo potencial vetor $\mathbf A$, com $\mathbf H = \nabla\times\mathbf A$. No campo, o orbital de um átomo em $\mathbf R$ ganha uma fase (eq. 2.3) e, quando dois orbitais se encontram, as fases se juntam em uma só, que fica na ligação. Se os elétrons ficam perto dos seus átomos, $\mathbf A$ pode ser tomado no meio da ligação (eqs. 2.4 a 2.7, e o apêndice do artigo):

$$H_{ij} = -\gamma_0\, e^{ik(y_j-y_i)}\, \exp\left\{ \frac{ie}{\hbar}\,\frac{\mathbf A(\mathbf R_i)+\mathbf A(\mathbf R_j)}{2}\cdot(\mathbf R_j-\mathbf R_i) \right\}$$

Então o campo não muda o tamanho de nenhum hopping, só a fase. Em um caminho fechado de átomos, as fases somam o fluxo que passa dentro dele, em unidades do quantum de fluxo $h/e$, e é isso que os elétrons sentem.

## 4. Um calibre que mantém a célula pequena

Muitos potenciais $\mathbf A$ dão o mesmo campo. Para um campo em $z$ e um tubo em $y$, o artigo usa $\mathbf A = (0, Hx, 0)$, que não muda ao longo do tubo. Por isso a célula continua a mesma para qualquer campo, e a eq. 2.9 é o que o computador resolve:

$$H_{A_iB_j} = -\gamma_0 \exp\left\{ i\left[k + \frac{x_{A}+x_{B}}{2l^2}\right](y_{B}-y_{A}) \right\}, \qquad l = \sqrt{\frac{\hbar}{eH}}$$

O comprimento $l$ é o raio da menor órbita de um elétron no campo: 81 Å em 10 T. Um elétron com número de onda $k$ sente $k + x/l^2$, um número de onda diferente em cada lado do tubo.

O VelloTB usa o mesmo calibre para um campo em qualquer direção. A parte atravessada no tubo tem um potencial ao longo do eixo, e a parte ao longo do tubo tem o potencial circular, $\mathbf B\times\mathbf r/2$:

[[code:peierls]]

**Na IDE:** Modelo, Campos e carga. Antes desta página o campo só podia apontar em $z$, que em um tubo é o próprio eixo. Agora *Direção* tem *atravessado no fio ou tubo*, e *Giro em torno do eixo* escolhe entre um átomo ou o meio de uma ligação no topo.

A mesma equação pode ser escrita à mão em poucas linhas. Este programa está na aba VelloScript, em Exemplos, com o nome *Nanotubo em campo magnético, matriz à mão*:

[[script:matrix]]

## 5. Quanto é um campo forte?

O que conta não são os teslas, e sim quantas órbitas cabem no tubo. O artigo usa dois números: $L/2\pi l$, o raio do tubo dividido pelo raio da órbita, e $HS/\phi_0$, o fluxo em um hexágono de área $S = \sqrt3a^2/2$, em quanta de fluxo. Os dois se ligam por

$$\left(\frac{L}{2\pi l}\right)^2 = \frac{1}{\sqrt3\,\pi}\left(\frac{L}{a}\right)^2 \frac{HS}{\phi_0}$$

Um décimo de quantum em cada hexágono pede 7.900 T, muito além de qualquer ímã. Um tubo mais grosso precisa de muito menos, porque $L/2\pi l$ cresce com o tamanho dele: um tubo com 580 Å de volta chega a 1,15 em 10 T. É por isso que o artigo dá tudo nessas unidades, e por isso tubos pequenos em campos impossíveis dizem o que acontece com tubos grandes em campos reais.

**Na IDE:** com um nanotubo de carbono aberto, *Campos e carga* mostra os dois números ao lado dos teslas. Digite qualquer um dos três e os outros acompanham.

## 6. Tubos zigzag: Figs. 3 a 7

As bandas do tubo (24,0) enquanto o campo cresce. Azul é tight binding; laranja tracejado, a teoria k·p mais simples, explicada adiante. Com o campo, as bandas no nível de Fermi se achatam: viram um nível de Landau, elétrons que dão voltas em círculo no topo e na base do tubo, onde o campo atravessa a superfície. O último painel é o caso extremo de 0,2 quanta em cada hexágono, em que faz diferença se o campo passa por um átomo (azul) ou entre dois deles (verde).

[[fig3]]

Perto do nível de Fermi há uma surpresa. A teoria simples diz que um tubo metálico continua metal, mas os átomos abrem um pequeno gap (Fig. 4). Desenhado em função de $L/2\pi l$ e em unidades de $\gamma_0(a/L)^2$, esse gap é uma curva só para tubos de qualquer tamanho (Fig. 5): tem o pico de {{peak}} em $L/2\pi l = {{peak_at}}$ e some de novo quando o nível de Landau se forma.

[[fig4]]

Os níveis em $k=0$ em função do fluxo em cada hexágono (Figs. 6 e 7 do artigo, aqui em um gráfico só) mostram onde a teoria simples deixa de valer: perto de 0,1 quantum no tubo menor, e antes disso nos maiores, em que níveis de Landau de fora da zona se dobram para dentro.

[[fig6]]

**Na IDE:** abra o projeto *Tubo zigzag em campo magnético* e aperte Rodar. Para um tubo seu, ligue **Estudo, Níveis em função do campo magnético**.

## 7. Tubos armchair: Figs. 8 a 10

Os tubos armchair mantêm o cruzamento: nenhum gap, em campo nenhum. Mas o ponto em que as bandas se cruzam sai de $k = 2\pi/3a$ e se desloca, em uma quantidade que cresce com o quadrado do campo, $(L/2\pi l)^4$.

[[fig8]]

[[fig9]]

## 8. A teoria k·p: elétrons como ondas em um cilindro

A segunda metade do artigo explica tudo isso sem átomos. Perto dos cantos $K$ e $K'$ da zona do grafeno, a amplitude em cada sub-rede é uma onda rápida vezes uma envoltória lenta, $F^A$ ou $F^B$ (eq. 3.1). Coloque isso na equação dos átomos (eq. 3.2), expanda a envoltória entre vizinhos à distância $\tau_l$ (eqs. 3.3 e 3.4) e some os três vizinhos com suas fases (eq. 3.5). O que sobra, perto de $K$, é a eq. 3.6:

$$\gamma\left[(\hat k_x - i\hat k_y) + \frac{a}{4\sqrt3}\,e^{3i\eta}\,(\hat k_x + i\hat k_y)^2\right]F^B = \varepsilon F^A, \qquad \gamma = \frac{\sqrt3}{2}\,a\gamma_0$$

e a conjugada dela, de $F^A$ para $F^B$. A primeira parte sozinha é a equação de Dirac para uma partícula sem massa: cones retos. A segunda parte é $a/L$ vezes menor. Ela entorta os cones em triângulos, a deformação trigonal do grafeno, e sabe como o tubo foi cortado, pelo ângulo $\eta$. Perto de $K'$ (eq. 3.8), os sinais de $\hat k_y$ e da segunda parte são os opostos. O campo entra pela regra da eq. 3.7:

$$\hat{\mathbf k} = -i\nabla + \frac{e}{\hbar}\mathbf A(\mathbf r)$$

Em uma folha plana, isso mantém um nível de Landau exatamente na energia zero, mesmo com a segunda parte (eqs. 3.9 e 3.10). É por isso que o gap da seção 6 se fecha de novo em campo forte.

## 9. Em volta do tubo a onda precisa se fechar

Depois de uma volta, a onda tem de encontrar a si mesma (eqs. 3.11 a 3.13). A parte rápida traz uma fase $2\pi\nu/3$, e um fluxo $\phi$ ao longo do eixo do tubo traz outra, então a envoltória só pode ter os números de onda

$$\kappa_n = \frac{2\pi}{L}\left(n + \frac{\phi}{\phi_0} - \frac{\nu}{3}\right), \qquad n = 0, \pm1, \pm2\ldots$$

Quando $\nu = 0$, um deles é zero, a linha passa pela ponta do cone e o tubo é metal. Se não, a linha mais próxima está a $2\pi/3L$, e há um gap de $4\pi\gamma/3L$. Sem campo atravessado no tubo, a eq. 3.14 dá as energias direto:

$$\varepsilon = \pm\gamma\left\{\kappa^2 + k^2 + \frac{a}{2\sqrt3}\left[(\kappa^2-3k^2)\kappa\cos3\eta + (k^2-3\kappa^2)k\sin3\eta\right] + \frac{a^2}{48}(\kappa^2+k^2)^2\right\}^{1/2}$$

[[code:formula]]

Esta é a Fig. 11. Os pontos são os tubos $(m,0)$, átomo por átomo. A segunda ordem explica por que eles caem um pouco abaixo ou acima da curva simples, alternadamente.

[[fig11]]

## 10. Uma matriz pequena no lugar de todos os átomos

Em um campo atravessado, a parte que cruza a superfície muda como um cosseno em volta do tubo, então o potencial é um seno (eq. 3.15):

$$\mathbf A = \left(0,\; \frac{LH}{2\pi}\operatorname{sen}\frac{2\pi x}{L},\; 0\right)$$

Um seno liga cada onda $n$ só com $n\pm1$, e o quadrado dele com $n\pm2$. Escrever a envoltória como uma soma de ondas (eq. 3.16) transforma a equação em uma matriz pequena (eq. 3.17). Com $\tilde\kappa = n + \phi/\phi_0 - \nu/3$ e $q = Lk/2\pi$, os elementos dela (eq. 3.18), em unidades de $2\pi\gamma/L$, são

$$\begin{aligned} H_{n,n} &= \tilde\kappa + iq + \frac{\pi}{2\sqrt3}\frac aL e^{-3i\eta}\left[(\tilde\kappa - iq)^2 - \frac12\left(\frac{L}{2\pi l}\right)^{4}\right] \\ H_{n,n\pm1} &= \left(\frac{L}{2\pi l}\right)^{2}\left\{\mp\frac12 \pm \frac{\pi}{2\sqrt3}\frac aL e^{-3i\eta}\left[\tilde\kappa(n\pm1) - iq \mp \frac12\right]\right\} \\ H_{n,n\pm2} &= \frac{\pi}{8\sqrt3}\frac aL\left(\frac{L}{2\pi l}\right)^{4}e^{-3i\eta} \end{aligned}$$

Veja o último pedaço de $H_{n,n}$. Ele existe mesmo com $\tilde\kappa = q = 0$, onde os cones se tocam, e cresce com $(L/2\pi l)^4$. Em um tubo zigzag, $\eta = 0$, ele é real e abre o gap. Em um armchair, $\eta = 30°$, ele é imaginário, como $iq$, e por isso só desloca o cruzamento em $k$. Um único termo explica as duas surpresas.

O VelloTB monta a matriz com as duas peças dela, $\hat k_x \pm i\hat k_y$ e o quadrado, para os dois vales, qualquer ângulo quiral e qualquer fluxo ao longo do tubo:

[[code:matrix]]

Átomo por átomo, o tubo (84,0) pede uma matriz de 336 por 336. Aqui basta uma de 78 por 78, e ela não cresceria com o tubo. As marcas nos gráficos abaixo são a teoria k·p em segunda ordem (Figs. 12 e 13), sobre as linhas dos átomos (Figs. 5 e 10).

[[fig5]]

Este programa desenha o primeiro dos dois gráficos. Ele está na aba VelloScript, em Exemplos, com o nome *Gap de tubos zigzag em função do campo*:

[[script:gap]]

**Na IDE:** **Estudo, Teoria k·p do nanotubo**. A primeira ordem dá os cones retos; a segunda, os triângulos. As bandas aparecem tracejadas sobre as de tight binding.

## 11. O campo ao longo do tubo

Se o campo aponta no eixo, nenhum fluxo cruza a superfície, mas o fluxo dentro do tubo desloca todos os $\kappa_n$. O gap de qualquer tubo, metal ou não, sobe e desce com período de um quantum de fluxo: o efeito Aharonov-Bohm. O artigo o menciona e dá o tamanho dele, $2\pi\gamma/L$; aqui está o gráfico.

[[along]]

Os átomos ficam em um polígono, e não em um círculo. Então o fluxo dentro deles é um pouco menor, e o período das linhas um pouco maior, que na teoria: 0,3% no tubo (24,0).

**Na IDE:** o projeto *Fluxo magnético ao longo de um tubo*, ou *Direção: z* em qualquer tubo. *Campos e carga* mostra então o fluxo em quanta.

## O que faltava, e como ativar

Tudo isto é opcional e começa desligado, então seus projetos antigos dão os mesmos números de antes.

| O quê | Onde fica na IDE | No arquivo do projeto |
|---|---|---|
| Campo em qualquer direção | Modelo, Campos e carga, Direção | `fields: {magnetic: 1000, direction: across, turn: 3.75}` |
| Campo em $L/2\pi l$ ou em quanta por hexágono | as caixas logo abaixo, com um tubo de carbono aberto | o arquivo guarda os teslas |
| Sem desdobramento Zeeman, como no artigo | o mesmo grupo, Desdobramento Zeeman | `fields: {zeeman: false}` |
| Hoppings sem a curvatura | Modelo, Alcance e base, Eixos dos orbitais: sem ângulos | `model: {use: graphene-pz, frames: scalar}` |
| Teoria k·p sobre as bandas | Estudo, Teoria k·p do nanotubo | `study: {kp: {on: true, order: 2}}` |
| Níveis em um $k$ em função do campo | Estudo, Níveis em função do campo magnético | `study: {fan: {on: true, at: gamma, to: 20000}}` |
| Gap em função do campo ou do giro dele | Estudo, Varredura do gap, O que muda | `study: {sweep: {on: true, what: fields.magnetic, from: 0, to: 2600, step: 100}}` |
| Energias em unidades de $\gamma_0$ | Resultados, Unidade de energia | |

Em um programa, as mesmas coisas são `tb.tube`, `tb.field_for`, `tb.kp_levels`, `tb.kp_gap`, `tb.kp_edge` e o `direction` dos campos de `tb.assemble`.

## Como reproduzir na IDE

Abra a [IDE](https://iagolirapasssos.github.io/vello-tb/) e siga a linha do resultado que você quer. O que não está na tabela pode ficar como vem.

| Resultado | Abra | Ligue | Desligue |
|---|---|---|---|
| Tubos zigzag, Figs. 3, 6 e 7 | **Novo > Tubo zigzag em campo magnético** | Já vem pronto: 1.073,5 T atravessado, Teoria k·p de segunda ordem, e Níveis em função do campo até 20.000 T | Zeeman, Luz e Densidade de estados já vêm desligados |
| Tubos armchair, Figs. 8 e 9 | **Novo > Tubo armchair em campo magnético** | Já vem pronto: 1.643,1 T, giro de 4,29°, Teoria k·p de segunda ordem | Zeeman, Luz e Densidade de estados já vêm desligados |
| Gap em função do campo, Figs. 5 e 12 | **Novo > Gap de um tubo pelo campo** | Já vem pronto: Varredura do gap, *Campo magnético (T)*, de 0 a 2.600, passo 100 | Zeeman, Luz e Densidade de estados já vêm desligados |
| Campo ao longo do tubo, seção 11 | **Novo > Fluxo magnético ao longo de um tubo** | Já vem pronto: direção z, k·p de primeira ordem, Níveis até 3.000 T | Zeeman, Luz e Densidade de estados já vêm desligados |
| O modelo do artigo em um tubo seu | **Estrutura > Forma > Nanotubo** | **Modelo > Alcance e base > Eixos dos orbitais: sem ângulos** | **Campos e carga > Desdobramento Zeeman** |
| Fig. 11 | Só no computador | `npx velo run --release papers/ajiki.velo` | – |

Passo a passo, para as primeiras figuras:

1. Na [IDE](../../), escolha **Novo** e depois *Tubo zigzag em campo magnético*. Aperte **Rodar**.
2. Em **Resultados**, mude a unidade de energia para $\gamma_0$ e a do campo para o fluxo em um hexágono. São as Figs. 3(b) e 6(a).
3. Em **Modelo, Campos e carga**, escreva 2,5 em $L/2\pi l$ e rode de novo: Fig. 3(c).
4. Em **Estudo**, passe a teoria k·p para a primeira ordem. O gap em $k=0$ some das bandas tracejadas: é a Fig. 4.
5. Em **Estrutura**, mude *n* e *m* para o tubo que quiser, inclusive um quiral.

## O que o artigo deixa de fora

Em um tubo zigzag de verdade, os orbitais inclinados da seção 2 abrem um gap próprio. Com eles, o tubo (24,0) já tem um gap de {{curved0}} $\gamma_0$ sem campo nenhum, e de {{curved1}} em $L/2\pi l = 1{,}2$, onde o modelo ideal dá {{ideal1}}. A teoria k·p usada aqui não tem esse efeito. Deixe *Eixos dos orbitais* no automático para incluí-lo nas bandas de tight binding.

## Limites desta comparação

- Os valores com ≈ na tabela foram lidos das curvas impressas, no olho.
- A teoria k·p em segunda ordem não pode usar ondas mais curtas que alguns átomos, então em tubos pequenos ela perde o sentido em campos fortes. O programa avisa nas notas do resultado e para ali os níveis tracejados.
- O spin fica de fora, como no artigo. Em campos de milhares de teslas o desdobramento Zeeman não é pequeno: 0,12 eV entre os dois spins em 1.000 T. Ligue-o em *Campos e carga*.
- Nada aqui inclui a repulsão entre os elétrons.

O programa que fez todos os números daqui é [papers/ajiki.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/ajiki.velo), e a teoria está em [src/tb/tb_kp.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/src/tb/tb_kp.velo).

# Goldene e suas fitas: um artigo de DFT repetido com tight binding

> Goldene é uma folha de ouro com um átomo de espessura. Em outubro de 2026, F. M. de Vasconcelos e colaboradores calcularam com DFT as propriedades das nanofitas que se cortam dela [@vasconcelos2026]. Aqui todas as figuras e tabelas daquele trabalho são calculadas de novo com o VelloTB.

[[downloads]]

**O original:** [F. M. de Vasconcelos, K. A. L. Lima, P. V. Silva, E. C. Girão, A. C. Dias, D. S. Galvão e L. A. R. Junior, *Electronic, structural and magnetic properties of goldene nanoribbons*, arXiv:2610.30010 (2026)](https://arxiv.org/abs/2610.30010). As ideias, as estruturas, os cálculos DFT e as conclusões sobre o material são dos autores, e a eles cabe todo o crédito. **Esta página não é pesquisa nova. Ela existe só para mostrar a precisão da ferramenta.** Para falar do goldene, cite o artigo deles.

Nenhuma figura do original foi copiada. Os desenhos, as curvas e os textos são nossos. Os pontos marcados como “DFT” são valores que lemos dos gráficos do artigo, para que você veja a diferença.

## 1. O resultado em uma tabela

[[table:summary]]

O artigo usa DFT, com o programa SIESTA, e não traz parâmetros de tight binding. Então houve um ajuste, e a última coluna diz o que entrou nele. O teste de verdade são as linhas com “não”: larguras que o modelo nunca viu ficam, em média, a {{free}} eV ou menos das curvas do artigo.

## 2. As estruturas

O goldene é uma rede triangular: cada átomo tem seis vizinhos, a 2,59 Å. As fitas têm dois cortes. Em N-A, armchair, N conta as linhas de átomos e a borda é reta. Em N-Z, zigzag, a borda entra e sai.

[[fig:structures]]

[[projects]]

Este é o código completo das estruturas, em VelloScript. Com `goldene()`, `armchair(n)` e `zigzag(n)` saem a folha e as 29 fitas do artigo:

[[code:structures]]

@@ Na IDE, a aba **VelloScript** aceita este código, e **Novo projeto** já traz quatro destas estruturas. As geometrias são ideais: as posições relaxadas do artigo não estão publicadas em tabela.

## 3. O modelo

Cada átomo de ouro entra com nove orbitais, 6s, 6p e 5d, e onze elétrons. As bandas saem da equação de sempre, com overlap:

[[eq:secular]]

Os hoppings e os overlaps seguem a forma de Mehl e Papaconstantopoulos [@mehl1996], uma para cada um dos dez tipos de ligação $\gamma$ ($ss\sigma$, $pd\pi$, $dd\delta$ e assim por diante):

[[eq:pairs]]

A energia de cada orbital depende de quantos vizinhos o átomo tem, e por isso a borda é diferente do meio:

[[eq:onsite]]

São usados dois conjuntos de números:

- **`gold-nrl`**, publicado em 1996 para o ouro maciço [@mehl1996]. Nada foi mudado. Ele dá energias totais e é usado na seção 4.
- **`goldene`**, feito aqui. Partimos dos números de 1996 e os mudamos para que as bandas passem pelos pontos lidos do artigo, em quatro fitas e na folha:

[[eq:fit]]

O segundo termo impede que os números fujam muito dos originais. As fitas 3-A, 6-A, 4-Z e 8-Z entraram. As outras 25 são previsões.

@@ Os dois estão na lista de modelos da IDE e em `tb.MODELS`. O segundo só vale para ouro plano: ele não dá energias nem serve para o ouro maciço.

## 4. Energia de coesão

É a energia que cada átomo ganha ao formar a estrutura:

[[eq:cohesive]]

O modelo de 1996 dá {{cohesion}} eV por átomo para a folha, e o artigo dá −4,66 eV. O valor absoluto não bate: os métodos são diferentes, e a energia do átomo isolado pesa muito nele. A comparação útil é o quanto cada fita custa a mais que a folha:

[[fig:energy]]

- **Armchair:** a curva de 1996 acompanha a do artigo em todas as larguras, de {{a2}} eV em 2-A até {{a12}} eV em 12-A, sem nenhum ajuste.
- **Zigzag ímpar:** também concorda, com {{z19}} eV em 19-Z.
- **Zigzag par:** aqui há uma diferença. No artigo, as fitas pares formam uma segunda curva, bem mais alta, que quase não desce. No nosso cálculo, pares e ímpares seguem uma curva só.

Com o custo dividido por átomo, uma fita larga deveria se aproximar da folha, seja par ou ímpar, e por isso esperávamos uma curva só. Não sabemos de onde vem a segunda. Só os autores podem responder.

## 5. A folha

[[fig:sheet]]

A distância média entre as nossas bandas e os pontos do artigo é {{sheet}} eV. As bandas 5d ficam quase todas abaixo do nível de Fermi, que é o zero dos gráficos, e uma banda larga de caráter 6s e 6p o cruza. O goldene é um metal.

A densidade de estados soma os níveis, e a projeção usa a carga de Mulliken [@mulliken1955] de cada grupo $g$ de orbitais:

[[eq:dos]]

[[fig:surface]]

## 6. Fitas armchair

Todas são metálicas, como no artigo. As fitas 3-A e 6-A entraram no ajuste, e 9-A e 12-A são previsões.

[[fig:armchair-bands]]

As densidades de estados das mesmas quatro, com a parte dos orbitais 5d e 6s:

[[fig:armchair-dos]]

Onde ficam os estados que conduzem? O tamanho do círculo é o peso de cada átomo nos estados a menos de 0,05 eV do nível de Fermi:

[[fig:armchair-local]]

A densidade 5d de um átomo da borda é mais estreita que a de um átomo do meio, porque ele tem menos vizinhos:

[[fig:armchair-places]]

A carga em cada orbital 5d vem da mesma conta, até o nível de Fermi:

[[eq:mulliken]]

Os valores do artigo estão entre parênteses:

[[table:armchair]]

Os dois cálculos concordam no principal: a borda tem mais elétrons 5d que o meio. Os nossos totais são até 0,2 elétron maiores. A carga de Mulliken depende da base usada, então os números absolutos não precisam coincidir.

## 7. Fitas zigzag

Aqui aparece o único gap claro: {{gap4}} eV em 4-Z, contra 0,77 eV no artigo. Em 8-Z ele é quase nulo, {{gap8}} eV contra 0,04 eV, e depois some.

[[fig:zigzag-bands]]

O gap por largura:

[[fig:gap]]

As densidades de estados:

[[fig:zigzag-dos]]

Nas duas fitas com gap, os círculos mostram os estados que o cercam, de cada lado. Nas outras, os do nível de Fermi:

[[fig:zigzag-local]]

A densidade 5d da borda e do meio:

[[fig:zigzag-places]]

E os elétrons em cada orbital 5d, com os do artigo entre parênteses:

[[table:zigzag]]

O código das bandas, do nível de Fermi e do gap:

[[code:bands]]

## 8. Spin

O artigo encontra três fitas magnéticas: 5-Z, 8-Z e 13-Z. Para repetir isso, o modelo precisa de uma energia de troca. Foi acrescentada à biblioteca a forma de Stoner [@stoner1938], em que cada elétron sente o momento $m_i$ do seu átomo:

[[eq:stoner]]

Ela tem um único parâmetro. Usamos $I=1{,}62$ eV, o valor que dá a energia magnética de 5-Z no artigo:

[[eq:emag]]

[[fig:spin-bands]]

[[fig:spin-atoms]]

- **5-Z:** o momento sai {{m5}} μB por célula, igual ao do artigo, com {{e5}} meV. O gap é {{down5}} eV no spin para baixo e {{up5}} eV no spin para cima, contra 0,09 e 0,73 eV.
- **13-Z:** é magnética nos dois cálculos, mas o nosso momento é menor, {{m13}} μB contra 0,82 μB, e a energia também, {{e13}} meV contra −22,8 meV.
- **8-Z:** o nosso estado magnético existe, mas fica {{e8}} meV acima do comum. No artigo ele fica 5,5 meV abaixo.
- **O que não concorda:** o nosso modelo também torna magnéticas 6-Z ({{e6}} meV), 15-Z ({{e15}} meV) e, por 1 ou 2 meV, 10-Z e 20-Z. No artigo elas não são.

[[table:spin]]

Um valor positivo quer dizer que o estado sem spin tem energia menor. O asterisco marca as contas que não chegaram a convergir por completo.

Os valores em jogo são de poucos meV por célula, muito menores que o erro das bandas. **Para magnetismo, este modelo serve como primeira pista, e a palavra final é do DFT.**

[[code:spin]]

@@ Na IDE: **Modelo > Física a incluir > Hubbard U**, depois **Como age > Troca I no momento do átomo**. Vem desligada, e sem ela nada muda nos outros estudos.

## 9. Todas as larguras

Estas são as figuras do material suplementar. Primeiro as fitas armchair, de 2 a 12 linhas:

[[fig:armchair-all]]

As zigzag, de 3 a 20 linhas, sem spin:

[[fig:zigzag-all]]

E com spin, com o momento de cada uma:

[[fig:spin-all]]

## 10. Como reproduzir na IDE

Abra a [IDE](https://iagolirapasssos.github.io/vello-tb/) e siga a linha do resultado que você quer. O que não está na tabela pode ficar como vem.

| Resultado | Abra | Ligue | Desligue |
|---|---|---|---|
| A folha (seção 5) | **Novo > Goldene** | Já vem pronto: Bandas, Densidade de estados e Estados nos átomos, caminho `G-M-K-G` | O resto já vem desligado |
| Uma fita armchair (seção 6) | **Novo > Fita armchair de goldene**, que é a 8-A | Bandas e Densidade de estados, caminho `G-X` | O resto já vem desligado |
| Uma fita zigzag (seção 7) | **Novo > Fita zigzag de goldene**, que é a 4-Z | O mesmo | **Modelo > Física a incluir > Hubbard U**, que já vem desligado |
| Outra largura (seção 9) | Aba **VelloScript**, com o código da seção 2 e `armchair(12)` ou `zigzag(20)` | O mesmo | O mesmo |
| Spin (seção 8) | **Novo > Fita magnética de goldene**, que é a 5-Z | Já vem pronto: Hubbard U, *Troca I no momento do átomo*, I = 1,62 eV, começo ferromagnético, malha 48 × 1 × 1, alargamento 0,01 eV | Para comparar com o estado sem spin, desligue o Hubbard U e rode de novo |
| Energia de coesão (seção 4) | A mesma fita, com **Modelo > Escolher modelo > Gold spd with total energy (NRL)** | **Estudo > Energia total: Sim**, com *Modelo para as energias* automático | Hubbard U |

Depois aperte **Rodar**. O momento magnético aparece no topo de **Resultados**. Os códigos completos estão em [papers/goldene-structures.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/goldene-structures.velo), [goldene-bands.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/goldene-bands.velo) e [goldene-spin.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/goldene-spin.velo), os mesmos mostrados nas seções 2, 7 e 8.

## 11. O que esta comparação mostra e o que não mostra

- **Mostra** que, com um ajuste a uma folha e quatro fitas, o programa prevê as bandas de fitas mais largas com erro médio de {{best}} a {{free}} eV. Cada conta leva segundos num computador comum.
- **Não mostra** que tight binding substitui DFT. Ele aprende com ele. Os números do ajuste carregam as escolhas do cálculo original.
- **Um segundo DFT também difere.** O nosso cálculo da folha com PBE e ondas planas, no programa GPAW, deu bandas 5d de 0,6 a 0,9 eV mais fundas que as lidas do artigo, com a mesma forma. Os métodos usam bases e pseudopotenciais diferentes. É uma diferença maior que a do nosso ajuste.
- **Os pontos do artigo** foram lidos de imagens, com erro de uns 0,02 eV nas bandas e 0,02 eV por átomo na energia de coesão.

Tudo pode ser repetido com [papers/goldene.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/goldene.velo), que fez todos os números desta página.

[[references]]

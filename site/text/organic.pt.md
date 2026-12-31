# Gaps de 30 moléculas orgânicas: medidos, DFT e tight binding

> Em 2016, J. C. S. Costa e colaboradores mediram com luz o gap de 28 moléculas usadas em OLEDs, células solares e transistores, e as compararam com DFT [@costa2016]. Aqui as mesmas moléculas são calculadas com o Hückel estendido que já vem no VelloTB, sem mudar o programa e sem ajustar nada. O modelo acerta quase todas as tendências e erra o valor do gap.

[[downloads]]

**O original:** [J. C. S. Costa, R. J. S. Taveira, C. F. R. A. C. Lima, A. Mendes e L. M. N. B. F. Santos, *Optical band gaps of organic semiconductor materials*, Opt. Mater. **58**, 51 (2016)](https://doi.org/10.1016/j.optmat.2016.03.041). As medidas, os cálculos DFT e as conclusões são dos autores, e a eles cabe todo o crédito. **Esta página não é pesquisa nova. Ela existe só para mostrar a precisão da ferramenta, com os erros à vista.** Para falar do assunto, cite o artigo deles.

Nenhuma figura do original foi copiada. Os desenhos e os textos são nossos. Os valores “medidos” e de DFT são citados das Tabelas 2 a 5 do artigo.

## 1. O resultado em uma tabela

[[table:trends]]

**Em uma frase:** das dez tendências da tabela, oito aparecem, e o gap sai em média {{miss}} eV abaixo do medido.

Isso é o esperado deste método. O Hückel estendido foi feito para mostrar formas e tendências [@hoffmann1963]. O próprio programa avisa, no texto do modelo, que o gap pode errar 1 eV ou mais.

## 2. O que o artigo mede

Cada substância foi dissolvida em clorofórmio, e o espectro mostra que luz ela absorve. O gap óptico vem do comprimento de onda em que a absorção começa:

[[eq:edge]]

São quatro famílias:

- **Oligoacenos:** anéis de benzeno fundidos em linha, do naftaleno ao pentaceno, e o rubreno.
- **Oligotiofenos:** correntes de dois a seis anéis com enxofre. Nas α os anéis se ligam ao lado do enxofre, nas β não.
- **Trifenilaminas:** nitrogênios com três anéis, usadas para transportar cargas positivas.
- **Quinolinatos:** três ligantes em volta de Al, Ga ou In. O Alq₃ é a molécula clássica dos OLEDs.

O pentaceno e o α-6T não se dissolvem o bastante. Do pentaceno o artigo cita o valor médio de filmes, e do α-6T só o de DFT.

## 3. As moléculas

O artigo guarda as geometrias no material suplementar, que não usamos. As daqui são nossas, relaxadas com outro programa, o GFN2-xTB [@bannwarth2019]. O arquivo de cada uma está em [papers/molecules](https://github.com/iagolirapasssos/vello-tb/tree/main/papers/molecules), e o programa que as fez em [papers/organic-shapes.py](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/organic-shapes.py).

A forma importa. Com uma geometria mais simples, de campo de forças, os gaps das 21 moléculas sem metal mudam em média 0,18 eV, e até 0,4 eV no pior caso. É menos que o erro do modelo, mas não é zero.

[[projects]]

## 4. O modelo

Cada átomo entra com seus orbitais s e p, e os níveis da molécula saem da mesma equação do resto do programa:

[[eq:secular]]

Os orbitais têm uma forma simples, com um número $\zeta$ e uma energia $E_i$ para cada um. O overlap é uma integral, que o programa resolve:

[[eq:orbital]]

O hopping é proporcional ao overlap, pela regra de Wolfsberg e Helmholz [@wolfsberg1952] na forma de Ammeter e colaboradores [@ammeter1978]:

[[eq:helmholz]]

com $K=1{,}75$, o valor de Hoffmann. As energias e os $\zeta$ são a tabela geral do método, a mesma para qualquer molécula. O gap é a distância entre o último nível cheio e o primeiro vazio:

[[eq:gap]]

Para conferir, oito das moléculas foram calculadas também com o Hückel estendido do RDKit, outro programa. Os gaps coincidem até 0,0004 eV. Então os erros abaixo são do método, não de um defeito na conta.

## 5. Todos os gaps

[[fig:ladder]]

[[table:all]]

O modelo fica abaixo do medido em todas as moléculas. A correlação com os {{known}} valores conhecidos é {{like}}. A do DFT do artigo é {{dft_like}}, e ele erra para o outro lado: fica em média {{dft_over}} eV acima do gap óptico.

## 6. O tamanho da molécula

Quanto maior a molécula, mais os elétrons se espalham e menor é o gap. O artigo mostra isso nas duas famílias, e o modelo também:

[[fig:chain]]

- **Tiofenos:** a curva tem a forma certa. A ordem das seis medidas, com as α e as β juntas, sai igual.
- **Acenos:** a ordem também sai certa, mas a curva fica {{acenes}} eV abaixo, o pior desvio entre as famílias.
- **Só para carbono:** o modelo `graphene-pz-strain`, feito para o grafeno, tem um orbital por átomo e hoppings que seguem o comprimento de cada ligação. Nos acenos ele fica {{stretched}} eV abaixo do medido, melhor que o modelo geral. Ele não tem parâmetros para enxofre nem metais, e não foi pensado para estas moléculas com nitrogênio.

## 7. A comparação com o pico da luz

A Fig. 6 do artigo põe o gap de DFT contra a energia do último pico de absorção. Refizemos o gráfico com os dois cálculos:

[[fig:peaks]]

Os pontos do DFT caem perto da linha. Os nossos seguem a mesma direção, uns {{peak}} eV abaixo, e se espalham mais: a distância vai de {{peak_least}} a {{peak_most}} eV.

## 8. Onde o modelo falha

**Os grupos nitro.** No artigo o nitro quase não muda o gap. No nosso cálculo ele cai de {{al}} para {{alno2}} eV no alumínio, e a {{inno2}} eV no índio. O motivo aparece no primeiro nível vazio: {{nitro}} % dele está nos grupos nitro. A explicação provável é que a tabela geral dá ao oxigênio e ao nitrogênio energias baixas demais para esse grupo, e o modelo não deixa a carga se redistribuir para corrigir isso.

**A troca do metal.** O gap medido cai um pouco de Al para Ga e para In: 2,79, 2,76 e 2,74 eV. O nosso sobe: {{al}}, {{ga}} e {{in}} eV. O DFT do artigo também sobe: 3,07, 3,14 e 3,28 eV. No nosso cálculo os metais quase não participam dos dois níveis da borda, com no máximo {{metal}} % de cada um. Eles só agem ao mudar a posição dos ligantes. São diferenças de centésimos de eV, menores que o erro do método.

**O bromo.** O gap medido do Al(qBr)₃ é 0,04 eV maior que o do Alq₃. O nosso é menor. A diferença medida também é muito pequena.

**O valor do gap.** O modelo trata cada elétron sozinho, com hoppings gerais. Além disso, o que a luz mede não é a distância entre dois níveis. O elétron e o buraco se atraem, e o gap óptico é menor que a distância entre os níveis de uma teoria que inclua a repulsão entre os elétrons [@bredas2014]:

[[eq:exciton]]

O DFT B3LYP [@becke1993] e o Hückel estendido não calculam $E_{\text{bind}}$. Comparar qualquer um dos dois com a luz é uma aproximação, e parte do acerto pode ser troca de um erro por outro.

## 9. Um número na IDE

O $K$ da regra (eq:helmholz) é um campo da IDE. Com um $K$ maior todos os hoppings crescem, e o gap também. O que acontece com o erro médio:

[[fig:setting]]

Com $K=1{,}9$ o erro médio cai de {{miss}} para {{miss19}} eV, e nos tiofenos para {{thio19}} eV. Isso é um ajuste: escolhemos o número olhando as medidas, e ele não vale como previsão. Também não resolve tudo. Os acenos continuam {{acenes19}} eV abaixo, e pedem um $K$ maior que o dos tiofenos. Nenhum valor serve para as quatro famílias.

@@ Na IDE: **Modelo > Hoppings > K**. O valor inicial é 1,75.

## 10. A cor

O programa também calcula que luz a molécula absorve, a partir dos níveis:

[[eq:light]]

[[fig:light]]

A cor vai para o vermelho quando a molécula cresce, como nas Figs. 4 e 5 do artigo. Mas as curvas não são as medidas. Os picos ficam deslocados para energias menores. As ondulações do antraceno e do tetraceno também faltam, porque vêm das vibrações da molécula, que não entram nesta conta.

## 11. Como reproduzir na IDE

Abra a [IDE](https://iagolirapasssos.github.io/vello-tb/) e siga a linha do resultado que você quer. O que não está na tabela pode ficar como vem.

| Resultado | Abra | Ligue | Desligue |
|---|---|---|---|
| Gap e absorção de uma molécula (seções 4 a 6 e 10) | **Novo > Antraceno**, **Tertiofeno** ou **Alq3** | Já vem pronto: Luz até 6 eV com polarização em x, y e z, e Estados nos átomos | Energia total já vem desligada |
| As outras 27 moléculas | **Estrutura > Arquivos > Abrir XYZ, CIF, POSCAR**, com um arquivo de [papers/molecules](https://github.com/iagolirapasssos/vello-tb/tree/main/papers/molecules). Em **Modelo > Escolher modelo**, *Any element, from its orbitals (extended Hückel)* | **Estudo > Luz: Sim**, com x, y e z marcados, e **Estados nos átomos: Sim** | **Energia total** |
| Parte do nitro no primeiro nível vazio (seção 8) | Uma das moléculas com nitro, como acima | **Estados nos átomos**, vistos em Γ | O resto |
| Gap com K = 1,9 (seção 9) | Qualquer uma delas | **Modelo > Hoppings > K**, com 1,9 | O resto |
| Erro médio em função de K (seção 9) | Só no computador | `npx velo run --release papers/organic.velo setting` | – |

Depois aperte **Rodar**. O gap aparece no topo de **Resultados**.

## 12. O código

Um programa curto, com a molécula inteira escrita átomo por átomo:

[[code:short]]

@@ Na IDE: **Novo > Antraceno**, **Tertiofeno** ou **Alq3**, depois **Rodar**. Para outra molécula, abra um arquivo XYZ em **Estrutura > Arquivos** e escolha **Any element, from its orbitals (extended Hückel)** em **Modelo**.

O programa que fez todos os números da página é [papers/organic.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/organic.velo).

## 13. O que esta comparação mostra e o que não mostra

- **Mostra** que um modelo geral, sem nenhum ajuste, ordena bem moléculas da mesma família.
- **Mostra** que o tamanho da molécula, a forma α ou β e a torção são bem descritos.
- **Não mostra** que o modelo dá o gap de uma molécula nova. Um erro de 0,6 eV é a diferença entre absorver luz azul e absorver luz amarela.
- **Não serve** para comparar metais, nem para grupos que puxam muita carga, como o nitro.
- **Para um valor confiável**, use DFT dependente do tempo ou a medida.

[[references]]

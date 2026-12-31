# Dezesseis semicondutores com treze números cada: o modelo sp³s∗ de 1983

> Em 1983, P. Vogl, H. P. Hjalmarson e J. D. Dow publicaram um modelo tight binding pequeno para o silício e outros quinze semicondutores [@vogl1983]. Ele ainda é usado. Aqui as tabelas daquele artigo entram no VelloTB como estão impressas, e conferimos se elas devolvem os números que o artigo promete.

[[downloads]]

**O original:** [P. Vogl, H. P. Hjalmarson e J. D. Dow, *A semi-empirical tight-binding theory of the electronic structure of semiconductors*, J. Phys. Chem. Solids **44**, 365 (1983)](https://doi.org/10.1016/0022-3697%2883%2990064-1). O modelo, os parâmetros e as ideias são dos autores, e a eles cabe o crédito. **Esta página não é pesquisa nova. Ela existe só para mostrar a precisão da ferramenta.** Para usar o modelo em um trabalho, cite o artigo deles.

Nenhuma figura do original foi copiada. Os gráficos, os textos e o código são nossos, e os valores do artigo aparecem citados ao lado dos calculados.

## 1. O resultado em uma tabela

[[table:summary]]

As tabelas do artigo estão certas, com uma exceção: um sinal trocado no ZnTe, explicado na seção 5. As poucas diferenças vêm do próprio modelo, e não do programa: aparecem onde o artigo compara com outro cálculo e o modelo não chega lá.

[[projects]]

## 2. O modelo

Cada átomo tem cinco orbitais: s, três p, e um s mais alto, chamado s∗. Só os quatro vizinhos mais próximos contam. Com dois átomos na célula, a matriz é de 10 por 10:

[[eq:bloch]]

O ânion $a$ e o cátion $c$ se ligam por quatro somas de fases, uma para cada combinação de sinais dos vizinhos:

[[eq:factors]]

O VelloTB não usa estas fórmulas prontas. Ele soma vizinho por vizinho, para qualquer estrutura, com as integrais de Slater e Koster [@slater1954]. O artigo escreve os hoppings já somados nos quatro vizinhos, então é preciso converter:

[[eq:convert]]

Esta conversão é a única conta entre a Tabela 1 do artigo e o nosso modelo. Se ela estivesse errada, nada do que segue bateria.

@@ Na IDE: **Modelo > Escolher modelo**, e procure os títulos com *sp3s∗ (Vogl)*. São os dezesseis: C, Si, Ge, Sn, SiC, AlP, AlAs, AlSb, GaP, GaAs, GaSb, InP, InAs, InSb, ZnSe e ZnTe.

## 3. Por que existe um s∗

Sem o s∗, o modelo acerta a valência e erra a condução. No GaP o gap verdadeiro é indireto: a menor energia vazia fica em X. Um modelo sp³ com primeiros vizinhos a põe em Γ.

[[fig:excited]]

O s∗ fica acima de tudo e empurra para baixo os níveis p da condução perto de X e de L. O gap do GaP passa de {{gap_sp3}} eV, direto, para {{gap_sp3s}} eV, em X. Os próprios autores dizem que o s∗ é um artifício, feito para acertar as bordas da condução com poucos números.

## 4. De onde saem os números

O artigo resolve as contas ao contrário. As energias conhecidas em Γ e em X dão os hoppings. Dois exemplos:

[[eq:fits]]

As diferenças entre os dois átomos vêm das energias dos átomos livres:

[[eq:levels]]

Por isso o modelo devolve quase exatamente as energias usadas no ajuste. A conferência completa, com as energias medidas a partir do topo da valência:

[[table:levels]]

- **Γ, os dezesseis:** iguais à Tabela 2 em todos os casos, com as mesmas duas casas.
- **X, condução, compostos:** também iguais. É o que o s∗ ajusta.
- **X, valência (X₁ e X₃):** aqui o nosso cálculo com s∗ fica até {{valence}} eV abaixo da Tabela 2. Sem o s∗ a concordância é exata. O artigo ajusta estes níveis no modelo sp³ e depois acrescenta o s∗ sem refazer a conta.
- **X, condução, C, Si, Ge e Sn:** a Tabela 2 traz {{si_table}} eV para o silício, e o modelo dá {{si_x}} eV em X. O número impresso não é a energia em X. Ele fica perto do mínimo da condução, que no silício está no caminho entre Γ e X: {{si_low}} eV, a {{si_at}} % do caminho.

[[fig:silicon]]

## 5. Um sinal trocado no ZnTe

Na Tabela 1, a energia s do zinco no ZnTe aparece como 0,9350 eV. Com esse valor o modelo não devolve as energias da própria Tabela 2. Com −0,9350 ele devolve: Γ₁ em −13,31 e 2,56 eV, como impresso. É quase certo que falta um sinal de menos na página. O modelo `znte-sp3s` do VelloTB usa o valor negativo.

Com o sinal certo sobra uma diferença no ZnTe: X₃ da condução dá {{znte}} eV, e a tabela traz 6,94 eV. O artigo põe um dos acoplamentos do s∗ em zero nesse caso, e então nada pode levar o nível até lá.

## 6. A densidade de estados do GaP

[[fig:dos]]

As três regiões da valência aparecem: a banda s do fósforo, de −13 a −10 eV, o pico em −7 eV e a parte p, larga, até o topo. O artigo mostra a mesma divisão e a compara com medidas de fotoemissão.

## 7. A lei do inverso do quadrado

Os hoppings mudam pouco de um material para outro quando se multiplica cada um pelo quadrado do comprimento da ligação $d$, regra que vem de Harrison [@harrison1999]:

[[eq:scaling]]

[[fig:scaling]]

As linhas são as médias que o artigo dá. O carbono, o SiC e os compostos de zinco são os que mais fogem.

## 8. O modelo universal

Se os hoppings só dependem de $d$, e as energias só dependem dos átomos, dá para montar um semicondutor sem ajustar nada a ele. Falta uma regra para as somas:

[[eq:sums]]

[[fig:universal]]

O modelo universal do GaP acerta a forma da valência. A condução sai errada: o gap é de {{gap_universal}} eV em vez de {{gap_sp3s}}. O artigo diz o mesmo: ele serve para comparar materiais, e não para gaps.

A comparação interessante é o topo da valência medido a partir do vácuo, que no modelo tem fórmula fechada:

[[eq:top]]

[[fig:tops]]

A diferença entre dois materiais diz quanto a banda salta na junção entre eles:

[[table:offsets]]

Três dos cinco valores ficam a 0,02 eV ou menos dos do artigo, e os outros dois a 0,08 eV. O nosso não usa nada além da equação (eq:top) e das Tabelas 2 e 3. A causa provável das diferenças é a leitura: o artigo manda tirar esses valores de um gráfico.

## 9. Como reproduzir na IDE

Abra a [IDE](https://iagolirapasssos.github.io/vello-tb/) e siga a linha do resultado que você quer. O que não está na tabela pode ficar como vem.

| Resultado | Abra | Ligue | Desligue |
|---|---|---|---|
| Bandas do GaP (seção 3) | **Novo > Fosfeto de gálio (Vogl)** | Já vem pronto: Bandas, e Densidade de estados com largura 0,12 eV | Luz, Energia total e Condutância já vêm desligadas |
| Bandas sem o s∗ | O mesmo projeto. Em **Modelo > Hoppings > P-Ga**, escreva 0 em “s∗p sigma” e “ps∗ sigma” | Bandas | O resto |
| GaAs ou outro dos dezesseis | **Novo > Arseneto de gálio (Vogl)**, ou **Modelo > Escolher modelo > Com o material dele** | Bandas; em **Estudo > Pontos k**, caminho `L-G-X-K-G` | Spin-órbita, em **Modelo > Física a incluir**: o modelo não a tem |
| Energias em Γ e X (seção 4) | Qualquer um dos dezesseis | Bandas, com o caminho `G-X`, e baixe a tabela do gráfico | O resto |
| Modelo universal (seção 8) | O projeto do GaP. Troque as energias em **Modelo > Orbitais de cada elemento** e os hoppings em **Hoppings** pelos valores das equações | Bandas e Densidade de estados | O resto |

Depois aperte **Rodar**. O gap e onde ele fica aparecem no topo de **Resultados**. Para salvar os números de cada curva, use o botão de baixar do gráfico.

## 10. O código

O GaAs com os números do artigo escritos à mão. Cole na aba **VelloScript** da IDE, ou rode no computador:

[[code:short]]

O programa que fez todos os números desta página, com os dezesseis materiais, é [papers/vogl.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/vogl.velo). Ele roda em poucos segundos com `npx velo run --release papers/vogl.velo`.

## 11. O que o modelo não faz

- **A valência e a primeira banda de condução são a parte confiável.** Quanto mais alta a banda, menos ela significa.
- **Não tem spin-órbita.** O artigo dá uma tabela para acrescentá-la. No GaSb ela sobe o topo da valência em cerca de 0,3 eV.
- **Não dá energias totais nem forças**, então não serve para relaxar uma estrutura.
- **A geometria é fixa.** Os números valem para o comprimento de ligação do cristal. Para uma ligação esticada, use a lei do inverso do quadrado em **Modelo > Hoppings > Com a distância**.

[[references]]

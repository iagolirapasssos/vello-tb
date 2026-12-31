# Deformação em nanofitas semicondutoras de C₆₀ aberto: uma regra de ordens de ligação conferida com DFT

> Calculamos como a deformação ao longo do eixo muda as bandas de três nanofitas semicondutoras montadas com pedaços de C₆₀ aberto (l-AB, l-BB e o-AA), com a 7-AGNR como controle. As mesmas estruturas, relaxadas com DFT, foram estudadas com DFT-PBE e com um modelo tight binding de um orbital por carbono, sem nenhum parâmetro ajustado. A mudança de cada nível junto ao gap sai de uma conta curta: a ordem de ligação do estado em cada ligação, vezes o quanto aquela ligação cresce. No DFT, o gap da l-AB cresce 40 meV e o da l-BB cresce 61 meV a cada 1% de estiramento, e o da o-AA cresce só 10 meV. A regra acerta o sentido de 15 dos 16 níveis e, com um único fator de 1,13, o tamanho com erro típico de 9 meV a cada 1%. Quem comanda o gap da l-AB e da l-BB são as ligações longas que juntam as moléculas: elas são as que mais esticam.

*Manuscrito ainda não avaliado por outros pesquisadores.*

[[downloads]]

## 1. Introdução

Uma folha de grafeno não tem gap. Cortada em nanofitas ela ganha um, que depende da largura e das bordas [@son2006], e hoje essas fitas são feitas átomo por átomo sobre metais [@cai2010]. Os anéis que não são hexágonos abrem mais opções. Já foram feitas fitas com quadrados e octógonos [@liu2017] e fitas com pentágonos nas bordas [@xu2021].

Em 2017 propusemos outra família: fitas e folhas montadas com as duas moléculas que sobram quando um C₆₀ se abre [@lira2017]. Elas têm pentágonos e hexágonos e, dependendo da montagem, são semicondutoras com gaps de 0 a 1,5 eV. Depois disso, os nanotubos feitos com as folhas dessa família também foram estudados, inclusive com um campo elétrico [@silva2019].

Falta saber o que acontece quando essas fitas são esticadas. A pergunta é prática, porque uma fita sobre um substrato quase nunca está no seu comprimento natural. Nas fitas de grafeno do tipo armchair a resposta é conhecida: o gap sobe e desce em zigue-zague com a deformação [@sun2008,lu2010,li2010], e a massa efetiva acompanha o gap [@tayo2014]. Em polímeros conjugados, esticar também abre ou fecha o gap, e os nós dos orbitais de fronteira explicam o sentido [@bhattacharjee2024].

O trabalho mais próximo do nosso é de 2026 e trata da fita 4–5–6–8, que tem anéis de quatro, cinco, seis e oito lados [@gomes2026]. O gap dela cresce com o estiramento, e um tight binding cujo hopping cai com a distância acompanha o DFT. Lá, cada ponto é calculado. Aqui procuramos uma regra que dê o sentido e o tamanho da mudança a partir da fita sem deformação.

Procuramos em revistas e no arXiv, até dezembro de 2026, por trabalhos sobre a família do C₆₀ aberto. Encontramos os dois já citados, e nenhum trata da deformação das fitas. É essa parte que estudamos aqui, com duas perguntas:

- Como o gap, as bordas das bandas e as massas dessas fitas mudam com a deformação?
- Dá para prever a mudança só com os orbitais da fita sem deformação, sem refazer a conta?

## 2. Métodos

### 2.1 As fitas

[[fig:cells]]

As três fitas de C₆₀ aberto usam unidades de naftaleno ligadas por pentágonos e hexágonos. Os nomes são os do artigo de 2017. As bordas têm hidrogênio. A 7-AGNR entra como controle, porque a resposta dela já é conhecida. A deformação $\varepsilon$ muda o período ao longo do eixo, de −4% a +4% em torno do período de partida, em cinco pontos. Em cada ponto os átomos foram relaxados com o período fixo. Nas duas fitas maiores, l-BB e o-AA, a relaxação sob deformação partiu dos átomos já relaxados, esticados.

### 2.2 DFT

Resolvemos as equações de Kohn-Sham [@hohenberg1964,kohn1965]

[[eq:ks]]

com o funcional PBE [@perdew1996], pseudopotenciais de norma conservada de Goedecker, Teter e Hutter [@goedecker1996,hartwigsen1998,krack2005] e ondas planas até 850 eV. O programa é o módulo de DFT do VelloTB, escrito em VelloScript a partir do código aberto **eminus** [@eminus2025], [github.com/wangenau/eminus](https://github.com/wangenau/eminus), com ideias do **DFTK** [@dftk2021], [github.com/JuliaMolSim/DFTK.jl](https://github.com/JuliaMolSim/DFTK.jl). Ele repete 22 energias de referência publicadas com o eminus. Há 8 Å de vácuo em volta de cada fita, e as forças que sobraram são menores que 0,02 eV/Å.

### 2.3 Tight binding

Cada carbono entra com um orbital $p_z$ e só os primeiros vizinhos se falam:

[[eq:tb]]

[[eq:hop]]

A lei da distância e o expoente são os de Pereira, Castro Neto e Peres [@pereira2009]. **Nenhum número foi ajustado às fitas.**

### 2.4 A mesma configuração nos dois métodos

[[table:settings]]

## 3. A regra

Se a fita estica um pouco, cada ligação muda de comprimento e, com ela, o hopping. Em primeira ordem, a energia do estado $n$ muda pelo valor médio da mudança do hamiltoniano, que é o teorema de Hellmann-Feynman [@feynman1939]. No tight binding isso vira uma soma sobre as ligações:

[[eq:rule]]

com a ordem de ligação daquele estado, no sentido de Coulson [@coulson1939],

[[eq:order]]

A leitura é direta:

- $dt/dd$ é positivo, porque o hopping é negativo e enfraquece com a distância.
- Numa ligação **ligante** do estado ($p>0$), esticar **sobe** a energia.
- Numa ligação **antiligante** ($p<0$), esticar **desce** a energia.
- Uma ligação que não muda de comprimento não conta.

O gap muda pela diferença entre os dois estados:

[[eq:gap]]

Os $p_{ij}$ saem de um único cálculo, na fita sem deformação. Os $dd_{ij}/d\varepsilon$ são os do DFT, porque os átomos não seguem a célula ao pé da letra (seção 4.5).

## 4. Resultados

### 4.1 Em repouso

A energia total em cada ponto dá a rigidez e o período de repouso de cada fita. Ajustamos os cinco pontos com

[[eq:energy]]

Aqui $L$ é o período, $\varepsilon_0$ é a deformação de menor energia e $Y_\mathrm{1D}$ é a rigidez: a força, em nanonewtons, para dobrar o comprimento se a fita fosse uma mola perfeita.

[[table:rest]]

[[fig:bands]]

As bandas junto ao gap são todas π: o peso dos orbitais fora do plano passa de 95% nos quatro níveis que seguimos. Os gaps sem deformação ficam perto dos que publicamos em 2017 com outro programa [@lira2017]: 1,27 contra 1,30 eV na l-AB, 0,81 contra 0,89 eV na l-BB e 0,74 contra 0,74 eV na o-AA. Na l-AB e na l-BB o gap é direto, em Γ. Na o-AA ele é indireto, de Γ para X. O tight binding dá gaps de 0,35 a 0,40 eV maiores nas três, e 0,12 eV menor na 7-AGNR.

### 4.2 O gap contra a deformação

[[fig:gap]]

Cada fita responde de um jeito:

- **7-AGNR:** no DFT o gap sobe até perto de 0% e depois desce, porque dois pares de níveis se cruzam. É o zigue-zague já conhecido [@sun2008,lu2010,li2010]. No tight binding o cruzamento fica perto de −4%, por isso a curva dele só desce.
- **l-AB:** o gap cresce em toda a faixa, de 1,02 a 1,43 eV. Comprimida além de −3%, a fita passa de gap direto a indireto, porque o topo da valência vai de Γ para X. O tight binding não mostra essa troca até −4%.
- **l-BB:** o gap cresce quase em linha reta, de 0,57 a 1,05 eV, e continua direto.
- **o-AA:** o gap quase não muda: vai de 0,72 a 0,80 eV e continua indireto.

### 4.3 Os quatro níveis em volta do gap

O gap mistura dois níveis e pode trocar de lugar na zona de Brillouin. Por isso seguimos os níveis um a um: a valência e a condução em Γ e em X. Na 7-AGNR seguimos os dois pares em Γ, que se cruzam.

[[fig:levels]]

Todos os níveis do DFT descem juntos em relação ao vácuo quando a fita estica: de 42 a 47 meV a cada 1% na 7-AGNR, na l-AB e na l-BB, e 17 na o-AA. Essa parte comum não muda o gap e um modelo com energia de sítio fixa não a tem. Nos gráficos ela foi retirada. As linhas tracejadas são a regra (eq:rule), multiplicada por um só número, 1,13, igual para todos os 16 níveis.

Nas três fitas de C₆₀ aberto, dois níveis do DFT se cruzam dentro da faixa: os da condução em X na l-AB, perto de 0%, os da valência em X na l-BB, perto de +3%, e os da condução em Γ na o-AA, perto de +4%. Nesses casos seguimos o estado, e não a posição na lista.

A troca da l-AB para gap indireto se lê direto na figura: comprimida, a valência em X sobe 55 meV a cada 1%, e a valência em Γ quase não se mexe.

### 4.4 De onde vem o sentido

[[fig:orders]]

Na l-AB, seis ligações têm mais de 1,45 Å. Quatro delas juntam uma molécula à outra. São também as que mais esticam: 0,012 Å a cada 1%.

- Na **condução em Γ** elas são ligantes. Sozinhas somam +38 dos +35 meV da regra.
- Na **valência em X** elas são antiligantes e somam −34 dos −35 meV.
- Na **valência em Γ** elas puxam −19 meV, e as ligações curtas do naftaleno puxam +18. O nível fica parado.

O gap da l-AB cresce, então, porque a condução sobe e a valência fica. Na l-BB a história é a mesma e mais forte: as ligações longas somam +41 dos +42 meV da condução, e −22 na valência. Na o-AA as longas somam +34 na condução em X, mas as outras tiram 22. O que sobra é pouco, e o gap quase não muda.

### 4.5 A regra contra o DFT

[[fig:slopes]]

[[table:slopes]]

A regra e o DFT concordam no sentido em 15 dos 16 níveis. O que falha é a valência em Γ da o-AA, em que os dois números são menores que 5 meV. A correlação é 0,96 e o erro típico (média quadrática), depois do fator, é de 9 meV a cada 1%. Os piores casos são a valência em X da o-AA e a da l-AB, com erro de 16 meV.

O fator 1,13 diz que os níveis do DFT andam um pouco mais do que o modelo simples prevê. É o mesmo que usar β = 3,8 no lugar de 3,37. O cálculo completo do tight binding, refeito em cada deformação, dá quase o mesmo que a soma: a primeira ordem basta.

Para o gap, que é a diferença de dois níveis:

[[table:gaprate]]

A última coluna da tabela dos níveis mostra o que a regra daria se cada átomo só seguisse a célula. As inclinações ficam maiores, e seria preciso um fator de 0,71 para corrigi-las. Dentro da fita os átomos se ajeitam e aliviam parte da deformação, como já se viu no grafeno [@debeule2025]. Por isso vale usar os comprimentos relaxados.

### 4.6 Massas efetivas

[[eq:mass]]

[[fig:mass]]

Na l-AB e na l-BB, enquanto o gap é direto, a massa acompanha o gap: ela vale de 0,11 a 0,15 massas do elétron para cada eV de gap, nos dois tipos de portador. Já se sabia que é assim nas fitas de grafeno [@tayo2014]. Esticar essas duas fitas abre o gap e deixa os portadores um pouco mais pesados.

Na 7-AGNR a massa pula perto de 0%, quando um par de níveis passa à frente do outro: de 0,12 para 0,35 nos buracos. Na o-AA os buracos são pesados, e a massa deles cai de 1,17 a 0,51 de −4% a +4%.

## 5. Conferências

- **Ondas planas:** com 680, 850 e 1000 eV, a constante de rede do grafeno dá 2,490, 2,469 e 2,472 Å. Com 680 eV as ligações saem 0,9% longas, por isso usamos 850 eV.
- **Outro programa:** repetimos seis casos com o GPAW [@gpaw2024], que descreve o núcleo de outra forma, nos mesmos átomos: a l-AB com −4, 0, 2 e 4%, a o-AA com 0% e a 7-AGNR com 4%. A maior diferença de gap é de 0,007 eV. Os níveis junto ao gap, medidos do vácuo, diferem no máximo 0,04 eV.
- **Mesmos estados:** com as funções do GPAW, medimos a sobreposição de cada nível junto ao gap com o estado do tight binding. Ela é de 0,95 ou mais. A conta também confirma as trocas de ordem na condução da l-AB, em X, e da o-AA, em Γ.
- **Forças:** nos nossos átomos, o GPAW ainda vê forças de até 0,22 eV/Å. As duas descrições do carbono preferem comprimentos um pouco diferentes.

## 6. Limites

- O PBE dá gaps menores que os medidos. Os sentidos e as razões entre inclinações devem mudar pouco com outro funcional, mas isso não foi testado.
- As fitas estão livres. Sobre um metal, a troca de carga e a tela do substrato mudam o gap.
- A deformação vai até 4%. A ruptura não foi estudada.
- O fator 1,13 foi obtido destas quatro fitas. Para usá-lo em outras, é bom conferir um caso com DFT.
- As três fitas têm a menor largura de cada tipo.

## 7. Conclusão

Esticar abre o gap das fitas l-AB e l-BB, em 40 e 61 meV a cada 1%, e quase não mexe no da o-AA. Comprimir a l-AB além de 3% troca o gap de direto para indireto.

A resposta sai de uma conta curta, com um só cálculo de tight binding e os comprimentos das ligações: a ordem de ligação de cada estado, vezes o quanto a ligação cresce. Ela acerta o sentido de 15 dos 16 níveis. Também diz onde olhar: nas ligações longas que juntam as moléculas. Quando elas dominam a conta e a condução é ligante nelas, esticar abre o gap.

Isso sugere um teste barato para fitas novas. Antes de rodar o DFT em várias deformações, basta olhar as ordens de ligação da fita sem deformação.

## 8. Como reproduzir na IDE

Abra a [IDE](https://iagolirapasssos.github.io/vello-tb/). Os passos abaixo refazem um ponto. Para outro, troque a fita e a deformação.

| Passo | Onde | O que fazer |
|---|---|---|
| 1 | **Novo > Fita de C60 aberto esticada, dois métodos** | Abre a l-AB com 2%, já com tudo desta tabela ligado e desligado. Para montar à mão, siga os passos 2 a 8 |
| 2 | **Estrutura > Forma > C60 aberto** | Escolha a fita l-AB, l-BB ou o-AA. Para a 7-AGNR: **Fita**, armchair, largura 7 |
| 3 | **Estrutura > Dopagem, defeitos e deformação** | *Deformar*, com xx = 2 (em %) |
| 4 | **Modelo > Escolher modelo** | *Graphene pz, hoppings that follow the distance* |
| 5 | **Estudo > Os dois, comparados** | **Ligar**: o DFT roda ao lado do tight binding |
| 6 | **Estudo > Opções do DFT** | PBE, *Corte* 850, *Espaço vazio* 8, **ligar** *Relaxar os átomos com o DFT antes* |
| 7 | **Estudo > Pontos k** | **Ligar** *Escolher a malha Monkhorst-Pack* com 4 × 1 × 1 (2 na l-BB, 8 na 7-AGNR) e **ligar** *Deslocar a malha em meio passo* |
| 8 | **Estudo** | **Desligar** densidade de estados, luz, transporte, energia e fônons. **Deixar ligados** bandas e massas efetivas |
| 9 | **Rodar** | Em **Resultados** ficam a tabela *Os dois métodos* e os gráficos lado a lado |

[[open]]

Cada caso levou de 3 a 40 minutos em 2 núcleos, então vale usar o executável ou o cluster. O arquivo do projeto, que a IDE abre em **Projeto > Abrir um projeto**, é este:

[[code:study]]

## 9. Os códigos

Um programa curto, para a aba **VelloScript** ou para o computador:

[[code:short]]

A regra (eq:rule), do jeito que foi usada nas figuras e tabelas:

[[code:rule]]

## 10. Dados e créditos

As 20 entradas estão em [papers/strain](https://github.com/iagolirapasssos/vello-tb/tree/main/papers/strain). O programa [strain-read.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/strain-read.velo) junta os resultados em [strain.json](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/data/strain.json), com os átomos relaxados, os gaps, os níveis e as massas. O [strain-rule.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/strain-rule.velo) aplica a regra.

O DFT usa o método e os valores de referência do eminus ([github.com/wangenau/eminus](https://github.com/wangenau/eminus), Apache-2.0) e ideias do DFTK ([github.com/JuliaMolSim/DFTK.jl](https://github.com/JuliaMolSim/DFTK.jl), MIT). O VelloTB está em [github.com/iagolirapasssos/vello-tb](https://github.com/iagolirapasssos/vello-tb).

[[references]]

# Penta-grafeno: os modelos tight binding publicados ao lado do nosso

> Nguyen, Vu e Tran publicaram em 2020 um modelo tight binding para o penta-grafeno [@nguyen2020]. Aqui o mesmo material é calculado com o VelloTB, e cada pergunta daquele trabalho é feita ao nosso modelo: vizinhos, energias on-site, overlap, campo elétrico e coeficiente Seebeck.

[[downloads]]

**O original:** [T.-K.-Q. Nguyen, T.-T. Vu e V.-T. Tran, *Tight-binding description for the electronic band structure of penta-graphene*, Semicond. Sci. Technol. **35**, 095037 (2020)](https://doi.org/10.1088/1361-6641/ab98d9). O modelo ajustado e os resultados daquele artigo são dos autores, e a eles cabe o crédito. Esta página não é pesquisa nova. Ela existe só para mostrar a precisão da ferramenta, com cálculos, gráficos e código nossos.

Do artigo de 2020 lemos só o resumo, porque o texto completo é pago. Por isso esta página não repete as tabelas dele nem compara curva com curva. Os números dos outros trabalhos vêm de textos abertos, e todos os que têm “VelloTB” ao lado foram calculados aqui.

## 1. O material

O penta-grafeno é uma folha de carbono feita só de pentágonos, proposta em 2015 [@zhang2015]. A célula é quadrada, com 3,64 Å e seis átomos de dois tipos. Dois deles, C1, têm quatro vizinhos e ficam no plano do meio. Os outros quatro, C2, têm três vizinhos e formam pares, metade 0,6 Å acima do plano e metade 0,6 Å abaixo.

[[fig:structure]]

[[projects]]

A estrutura inteira, átomo por átomo, em VelloScript. É a mesma folha que o botão acima abre:

[[code:sheet]]

## 2. O que o trabalho de 2020 fez

Segundo o resumo, os autores montaram um modelo com parâmetros ajustados a cálculos de primeiros princípios. Eles compararam com modelos anteriores, incluíram vizinhos mais distantes e testaram o efeito das energias on-site, dos hoppings e do overlap nas bandas. Escolheram um conjunto que reproduz as bandas perto do nível de Fermi e o usaram com um campo elétrico vertical. Dois resultados se destacam: o campo muda muito o gap, e o Seebeck intrínseco é cerca de 67 vezes o do grafeno.

## 3. A mesma equação, com outra origem dos números

Os dois modelos resolvem a mesma equação:

[[eq:secular]]

A diferença está em $t$ e $s$. No modelo ajustado eles são parâmetros, mudados até as bandas ficarem parecidas com as de DFT. No nosso eles saem dos orbitais do carbono:

[[eq:helmholz]]

As formas e as energias dos orbitais são as que Kienle, Cerda e Ghosh ajustaram ao grafeno, com $K=2{,}8$ [@kienle2006]. **Nada foi ajustado ao penta-grafeno.** Então o que segue é uma previsão, e errar é possível.

## 4. Bandas e gap

[[fig:bands]]

[[table:gaps]]

O nosso gap é direto, em Γ, e as bordas das duas bandas ficam quase todas nos átomos C2: {{top}} % na valência e {{bottom}} % na condução. O valor fica perto dos cálculos DFT comuns e do modelo de Bravo e colaboradores [@bravo2018]. Fica abaixo do funcional híbrido e do G₀W₀, que corrigem o gap que a DFT comum subestima. O modelo com um orbital π por átomo C2 [@stauber2016] dá um gap bem maior, e os próprios autores deslocam as bandas em 2,3 eV para comparar com DFT.

## 5. Um ingrediente de cada vez

Estas são as três perguntas do trabalho de 2020, feitas ao nosso modelo.

[[fig:range]]

- **Vizinhos.** Só com os primeiros vizinhos o gap é {{near}} eV. Ele cai pela metade quando a segunda camada entra, volta a subir com a terceira e para de mudar depois de uns 4 Å. Cortar cedo demais dá um número errado que parece bom.
- **Overlap.** Com os mesmos hoppings e $S=1$, o gap sobe de {{gap}} para {{plain}} eV. O overlap não é um detalhe neste material, e um modelo ortogonal só acerta porque os seus hoppings foram ajustados para compensar.
- **Energias on-site.** Deslocar os átomos C1 em 1 eV muda o gap em só {{shift}} eV, porque as bordas das bandas moram nos átomos C2.

## 6. Um campo elétrico através da folha

O campo vertical muda a energia de cada átomo com a altura:

[[eq:field]]

com $2h=1{,}2$ Å a distância entre as duas camadas de C2. A 1 V/Å as duas ficam separadas por 1,2 eV, e o gap cai:

[[fig:field]]

Isso concorda com o que o resumo de 2020 diz. No nosso modelo, o gap passa de {{gap}} para {{f1}} eV a 1 V/Å e para {{f2}} eV a 2 V/Å. São campos altos, e aqui a carga não se redistribui para blindá-los. Com essa blindagem, o efeito deve ser menor.

## 7. O Seebeck

Sem espalhamento, a termopotência só depende do número de canais abertos $M(E)$, que as bandas dão:

[[eq:thermo]]

[[fig:seebeck]]

A 300 K o pico calculado é {{peak}} µV/K no penta-grafeno e {{graphene}} µV/K no grafeno, uma razão de {{ratio}}. O resumo de 2020 fala em 67. A razão tem uma origem simples. Num semicondutor, o pico segue o gap,

[[eq:peak]]

e no grafeno ele não tem gap para crescer. Pela mesma conta, uma razão de 67 pede um gap perto de 3,6 eV. Isso é uma estimativa nossa, já que não sabemos que gap aquele modelo tem. Um Seebeck grande assim também não garante um bom termoelétrico, porque no meio do gap quase não há corrente.

## 8. Qual modelo usar

| | Modelo ajustado (2020) | VelloTB, pelos orbitais |
|---|---|---|
| Origem dos números | ajuste às bandas do penta-grafeno | orbitais do carbono, ajustados ao grafeno |
| Perto do nível de Fermi | feito para acertar | {{gap}} eV de gap, sem ajuste |
| Outra geometria ou deformação | depende de como os parâmetros mudam com a distância | os hoppings são refeitos para cada distância |
| Outros materiais | precisa de um novo ajuste | 62 elementos, com menos precisão |
| Overlap | testado no artigo | sempre incluído |

Para reproduzir as bandas desta folha, um modelo ajustado é melhor. Para fitas, tubos, defeitos ou uma folha deformada, o nosso já dá uma primeira resposta. Os dois caminhos se juntam: quem tiver a tabela do artigo pode colá-la no programa.

## 9. Como reproduzir na IDE

Abra a [IDE](https://iagolirapasssos.github.io/vello-tb/) e siga a linha do resultado que você quer. O que não está na tabela pode ficar como vem.

| Resultado | Abra | Ligue | Desligue |
|---|---|---|---|
| Bandas e gap (seção 4) | **Novo > Penta-grafeno** | Já vem pronto: Bandas e Densidade de estados, caminho `G-X-M-G` | O resto já vem desligado |
| Vizinhos (seção 5) | O mesmo projeto | **Modelo > Alcance e base > Raio de corte**, com *rc* de 2 a 6 Å, um valor de cada vez | O resto |
| Sem overlap (seção 5) | O mesmo projeto | Bandas | **Modelo > Alcance e base > Orbitais com overlap** |
| Campo elétrico (seção 6) | O mesmo projeto | **Estudo > Varredura do gap: Sim**. Em Opções, *Campo em z (V/Å)*, de 0 a 2, passo 0,5. Para um campo só, **Modelo > Campos e carga > Ez** | Densidade de estados, para ir mais rápido |
| Seebeck (seção 7) | Só no computador | `npx velo run --release papers/penta.velo`. Na IDE, a Condutância é para fios e fitas, e não para folhas | – |

Depois aperte **Rodar**. Os valores de um artigo entram em **Modelo > Hoppings > Colar valores já calculados**.

Em VelloScript, o gap em função do campo cabe em poucas linhas:

[[code:field]]

O programa que fez todos os números desta página é [papers/penta.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/penta.velo).

[[references]]

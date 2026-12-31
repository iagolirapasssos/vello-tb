# Boas bandas, luz errada: qual modelo tight binding serve para a óptica?

> Em 2025, A. Ghosh, A. M. Schankler e A. M. Rappe mostraram que um modelo tight binding pode acertar as bandas e errar a luz [@ghosh2025]. Refizemos a comparação para uma camada de MoS₂, com o nosso próprio DFT e sete modelos no VelloTB. A conclusão deles se confirma. Para esta página, o programa ganhou um cálculo novo, opcional: a corrente que a luz cria sozinha no material.

[[downloads]]

**O original:** [A. Ghosh, A. M. Schankler e A. M. Rappe, *Choosing tight-binding models for accurate optoelectronic responses*, Phys. Rev. B **111**, 125203 (2025)](https://doi.org/10.1103/PhysRevB.111.125203). A pergunta, o método de comparação e a conclusão são dos autores, e a eles cabe o crédito. **Esta página não é pesquisa nova. Ela existe só para mostrar a precisão da ferramenta.** Para falar do assunto, cite o artigo deles.

Nenhuma figura do original foi copiada, e nenhuma curva dele foi lida. Tudo o que está nos gráficos foi calculado aqui, inclusive a referência de DFT. Do artigo citamos só os números da Tabela I.

## 1. O resultado em uma tabela

[[table:summary]]

[[projects]]

## 2. A referência: um DFT próprio

O artigo usa o Quantum ESPRESSO e não publica as funções de onda. Então fizemos o nosso DFT, com o programa GPAW [@gpaw2024]: funcional PBE, ondas planas de 400 eV, malha de 24 por 24 pontos e 48 bandas. O gap em K sai {{gap}} eV. O spin-órbita ficou de fora, como no artigo.

Tudo o que segue é comparado com esse cálculo. Ele não é o experimento: o DFT subestima o gap, e nenhuma destas contas inclui a atração entre elétron e buraco.

## 3. Os sete modelos

- **Onze orbitais, Wannier.** Os cinco d do molibdênio e os três p de cada enxofre, tirados do nosso DFT. Em duas versões: com todos os hoppings, e só até os segundos vizinhos.
- **Cinco orbitais, Wannier.** Só os d, também em duas versões.
- **Três bandas.** O modelo de Liu e colaboradores, com $d_{z^2}$, $d_{xy}$ e $d_{x^2-y^2}$ e hoppings até os terceiros vizinhos [@liu2013].
- **Cinco bandas.** O de Wu, Qu e MacDonald, que acrescenta $d_{xz}$ e $d_{yz}$ [@wu2015].
- **Onze orbitais, Slater-Koster.** O de Silva-Guillén e colaboradores, com sete hoppings e cinco energias [@silva2016]. Ele tem [uma página própria](../../tmd/pt/).

Os modelos de Wannier [@marzari1997] saem das próprias funções de onda. Projetamos os estados do DFT nos orbitais atômicos $g_j$, tornamos o resultado ortogonal e somamos as fases:

[[eq:wannier]]

O artigo vai um passo além e procura as funções de Wannier mais compactas. Nós paramos na projeção.

## 4. As bandas: quase todos acertam

O erro é a distância média até o DFT, na zona inteira:

[[eq:bands]]

[[fig:bands]]

[[table:models]]

Se a escolha fosse só pelas bandas, os modelos de três e de cinco bandas pareceriam ótimos: {{three}} e {{five}} meV nas duas bandas em volta do gap.

## 5. A luz: a ordem muda

A absorção depende de como os estados mudam com $\mathbf k$, e não só das energias:

[[eq:velocity]]

[[fig:sigma]]

O modelo de onze orbitais de Wannier segue a forma do DFT, com o pico cerca de um terço mais alto. O de três bandas sai alto demais em toda a faixa e põe um pico perto de 3,3 eV, onde o DFT tem um vale. As duas bandas dele são boas, e os estados não: falta o enxofre, que participa dos estados junto ao gap.

O erro da luz é medido na faixa visível:

[[eq:error]]

[[fig:scatter]]

Se boas bandas garantissem boa luz, os pontos subiriam juntos, da esquerda para a direita. Não sobem. O modelo de Slater-Koster com onze orbitais tem as piores bandas do grupo e uma das melhores luzes, porque foi ajustado também aos orbitais.

## 6. A corrente que a luz cria

Em um cristal sem centro de inversão, a luz move os elétrons para um lado, sem nenhuma tensão aplicada. É a corrente de deslocamento, ou *shift current* [@sipe2000]. O tamanho dela é

[[eq:shift]]

com a mesma convenção de Ibañez-Azpiroz e colaboradores [@ibanez2018]. O vetor $\mathbf R_{cv}$ diz quanto o centro da carga anda quando o elétron salta da valência para a condução:

[[eq:vector]]

Ele depende das fases dos estados, então é o teste mais difícil:

[[fig:shift]]

- **Onze orbitais, Wannier:** é o que mais se parece com o DFT, mas só em parte. A semelhança entre as curvas é de {{shift11}}, em uma escala em que 1 é igual.
- **Cinco orbitais, Wannier:** as curvas não se parecem, e o tamanho sai grande demais.
- **Slater-Koster, onze orbitais:** acerta a luz, mas a corrente sai com o sinal trocado perto de 2,6 eV, e grande demais.
- **Três e cinco bandas:** o sinal sai trocado, e o pico é umas {{times}} vezes o do DFT.

O artigo encontra a mesma ordem. Lá a corrente do modelo de onze orbitais concorda melhor que a nossa. Parte da diferença deve vir das nossas funções de Wannier, menos compactas, e da posição dos orbitais, que tratamos como pontos. Também notamos que o DFT muda um pouco com o número de bandas usado na conta.

Os modelos de três e de cinco bandas dão exatamente a mesma luz. O espelho no plano do metal separa $d_{xz}$ e $d_{yz}$ dos outros três orbitais, e a luz no plano não liga os dois grupos.

@@ No VelloTB a corrente vem de `shift_at`, em `tb_analysis`, com a derivada segunda do hamiltoniano, que um modelo com poucas bandas precisa para que a soma feche. Os testes da biblioteca a comparam com derivadas numéricas e conferem que ela some em um cristal com inversão.

## 7. O que foi acrescentado ao programa

A corrente de deslocamento é nova e **vem desligada**. Sem ela, nada muda nos seus projetos. Para ligar:

- **Na IDE:** **Estudo > Luz**, escolha **Sim**, abra **Opções** e marque a direção. A primeira letra é a da corrente, e as outras duas, a da luz. Aqui é *yyy*.
- **No arquivo do projeto:** `study: {optics: {on: true, shift: [yyy]}}`.

A luz de modelos do Wannier90 também é nova. Ela não liga sozinha, porque os arquivos não dizem a forma dos orbitais, só o centro. Escolha **Sim** em **Estudo > Luz**.

## 8. Como reproduzir na IDE

Abra a [IDE](https://iagolirapasssos.github.io/vello-tb/) e siga a linha do resultado que você quer. O que não está na tabela pode ficar como vem.

| Resultado | Abra | Ligue | Desligue |
|---|---|---|---|
| Três bandas: luz e corrente (seções 5 e 6) | **Novo > Corrente criada pela luz no MoS2** | Já vem pronto: Bandas, Luz até 8 eV com 401 pontos, largura 0,1 eV, malha 24 × 24 × 1 com fator 1, polarização em x, e *yyy* | O resto já vem desligado |
| Cinco bandas | O mesmo projeto, com **Modelo > Escolher modelo > MoS2, five bands (Wu)** | O mesmo | O resto |
| Slater-Koster | O mesmo projeto, com **MoS2, 11 orbitals (Silva-Guillen) > Com o material dele** | O mesmo | **Modelo > Física a incluir > Acoplamento spin-órbita**, se estiver ligado |
| Wannier, onze orbitais | O mesmo projeto. Depois **Modelo > Modelos de arquivos > Wannier90 _hr.dat** e escolha juntos `mos2-11-all_hr.dat`, `mos2-11_centres.xyz` e `mos2.win`. Em *Elétrons nestas bandas*, escreva 14 | **Estudo > Luz: Sim**, com *yyy* | O resto |
| Wannier, cinco orbitais | O mesmo, com `mos2-5-all_hr.dat` e `mos2-5_centres.xyz`, e 2 elétrons | O mesmo | O resto |
| Só até os segundos vizinhos | Os arquivos com `nnn` no nome | O mesmo | O resto |

Depois aperte **Rodar**. Os gráficos **Condutividade óptica** e **Corrente de deslocamento** ficam em **Resultados**, com botão para baixar os números.

[[files]]

## 9. O código

O modelo de três bandas, com a corrente ligada:

[[code:short]]

O mesmo com um arquivo do Wannier90, para rodar no computador:

[[code:files]]

Os sete modelos e as comparações estão em [papers/light.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/light.velo), o DFT em [papers/light-gpaw.py](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/light-gpaw.py), e os arquivos de Wannier em [papers/wannier](https://github.com/iagolirapasssos/vello-tb/tree/main/papers/wannier).

## 10. O que esta comparação mostra e o que não mostra

- **Mostra** que o erro das bandas não serve para escolher um modelo para a luz, como o artigo diz.
- **Mostra** que ter todos os orbitais do gap pesa mais que ter muitos hoppings.
- **Não mostra** os números do artigo um a um. O DFT, a malha (24 por 24 em vez de 400 por 400) e a largura (0,1 em vez de 0,02 eV) são outros.
- **Não é o espectro medido**, em que os éxcitons dominam.

[[references]]

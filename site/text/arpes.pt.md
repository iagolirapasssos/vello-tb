# Fotoemissão do grafeno: um experimento repetido no computador

> Quando a luz arranca elétrons do grafeno, cada estado das bandas aparece com um brilho diferente. Em outubro de 2026, C. Schmitt e colaboradores mediram esse brilho com luz linear e circular e mostraram que ele serve de padrão para calibrar outros experimentos [@schmitt2026]. Aqui as figuras do grafeno daquele trabalho são calculadas com o VelloTB e postas ao lado dos pontos medidos.

[[downloads]]

**O original:** [C. Schmitt, H. Kirschner, J. Erhardt, L. Gehrig, P. Keßler, K. Strauß, M. Spring, B. Liu, S. Enzner, A. Gottwald, V. Feyer, T. Kim, C. Cacho, C. Jozwiak, A. Bostwick, E. Rotenberg, L. Plucinski, F. S. Tautz, R. Claessen, S. Soubatch e S. Moser, *Turning graphene into an intensity gauge for Angle-Resolved Photoemission Spectroscopy*, Phys. Rev. Research 8, 043081 (2026)](https://doi.org/10.1103/7ddz-xy1y), publicado com a licença [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). As amostras, as medidas, o método e as conclusões são dos autores, e a eles cabe todo o crédito. **Esta página não é pesquisa nova. Ela existe só para mostrar a precisão da ferramenta.** Para falar do assunto, cite o artigo deles.

Nenhuma figura do original foi copiada. Os desenhos e os textos são nossos. Os pontos marcados como “medido” são valores que lemos dos gráficos do artigo. Os dados brutos dos autores estão [no repositório da Universidade de Würzburg](https://doi.org/10.58160/uaabat31rcvf42nu) e não foram usados aqui.

## 1. O resultado em uma tabela

[[table:summary]]

A última coluna importa. As linhas com “não” são previsões: nada do experimento entrou nelas. As linhas com “sim” usam as ondas que os autores mediram, e testam só a nossa parte da conta: as bandas, a interferência entre os átomos e a geometria da luz.

**Em uma frase:** com as ondas medidas, o programa repete o experimento; com o átomo de carbono sozinho, ele acerta a primeira troca de sinal da luz circular e erra as outras duas.

## 2. O que se mede

Um fóton de energia $h\nu$ entra, e um elétron sai com o que sobra. A direção em que ele sai conta o momento que ele tinha no cristal:

[[eq:energy]]

$W$ é a função trabalho e $\mathbf G$ é um vetor da rede recíproca. O detector conta elétrons, e a contagem mistura três coisas: a resposta do detector $\chi$, o fluxo de fótons e a seção de choque do material:

[[eq:measured]]

A seção de choque é a parte da física, e é ela que o programa calcula. As geometrias do artigo:

- **NI:** a luz chega pela normal da amostra.
- **FWD e BWD:** a luz chega a 45°, e o elétron sai para um lado ou para o outro.
- **Luz circular:** a 65° da normal, ao longo de Γ–M.

## 3. A folha

É o grafeno de sempre, com um orbital $p_z$ por átomo e $t=2{,}7$ eV:

[[eq:secular]]

$\mathbf n_j$ são os três primeiros vizinhos. As duas componentes $c_A$ e $c_B$ dizem quanto do estado está em cada átomo da célula, e com que sinal. Este é o código completo da estrutura:

[[code:sheet]]

[[projects]]

## 4. Quanto brilha cada estado

A amplitude soma o que sai de cada orbital. Se as ondas dos dois átomos chegam juntas, o estado brilha; se chegam opostas, ele some:

[[eq:intensity]]

$\boldsymbol\epsilon$ é o campo elétrico da luz e $\mathbf M_a$ é o dipolo do orbital $a$. De um orbital $\ell_0$, a luz só leva a ondas com $\ell_0+1$ e $\ell_0-1$ [@goldberg1981]. Do $2p$ saem uma onda $s$ e uma onda $d$, cada uma com seu tamanho $R_\ell$ e sua fase $\delta_\ell$:

[[eq:dipole]]

[[eq:radial]]

Aqui $u(r)$ é a forma radial do orbital e $w_\ell(r)$ é a onda que sai. O artigo chama os dois tamanhos de $|g|$ (onda $s$) e $|f|$ (onda $d$), como em um trabalho anterior do grupo [@kern2023], e $\Delta\sigma$ é a diferença de fase entre elas.

## 5. A onda que sai do átomo

O experimento mede $|g|$, $|f|$ e $\Delta\sigma$. Dá para calculá-los sem nenhum dado? O programa resolve o átomo de carbono do zero, com teoria do funcional da densidade [@vosko1980]:

[[eq:atom]]

A energia total sai {{total}} hartree, igual à da tabela do NIST até a quinta casa [@kotochigova1997]. Depois ele resolve a onda que sai no potencial do mesmo átomo:

[[eq:wave]]

Um elétron rápido sente menos a troca que os elétrons parados. Usamos a forma de Hara [@hara1967], em que $\eta$ compara a velocidade dele com a dos outros:

[[eq:exchange]]

O resultado, com um único fator de escala para o par $s$ e $d$:

[[fig:waves]]

**Aqui o átomo sozinho falha.** Na medida, a onda $s$ quase some perto de 43 eV, e a onda $d$ tem ali o seu máximo. É um mínimo do tipo que Cooper descreveu [@cooper1962]. No átomo livre as duas curvas são lisas, e a onda $d$ é sempre a maior; na medida, a $s$ manda quase o tempo todo. Os autores chegam à mesma conclusão: a vizinhança do átomo no sólido muda a onda que sai.

A fase conta uma história parecida:

[[fig:phase]]

A nossa passa por zero em {{flip}} eV, ou em {{flip_ground}} eV se a troca for a do estado fundamental. O artigo encontra zero em 32 eV. Depois, a fase medida sobe até $2\pi$ em 62 eV, e a do átomo não.

A nuvem do orbital fica mais perto. O artigo ajusta a densidade do DFT a um orbital do tipo hidrogênio e acha uma carga nuclear de 2,8:

[[eq:cloud]]

O nosso átomo, sem nenhum dado deles, dá **{{z}}** quando se compara a onda $rR(r)$, e {{z_shell}} quando se compara a carga em cada camada:

[[fig:cloud]]

O número depende do que se ajusta. Se for só a densidade $R^2$, que pesa mais perto do núcleo, sai {{z_bare}}. A nossa nuvem é mais apertada ali que a de uma carga única.

Com uma carga única, as ondas que saem são ondas de Coulomb, e o artigo mostra os quadrados delas:

[[fig:coulomb]]

Os pontos do artigo caem sobre a curva da esquerda, com diferença média de {{push}}. Ela corresponde a um elétron **empurrado** pelo núcleo, que é o sinal da fórmula como está impressa. Com o elétron puxado pelo íon, o caso físico, o mínimo da onda $s$ desaparece, como se vê à direita. Não conseguimos repetir a curva de fase da Fig. 11(a) a partir das fórmulas impressas. Pode ser uma convenção que não identificamos, e só os autores podem dizer.

No programa há quatro escolhas para essa onda: `atom` (o átomo resolvido aqui, o padrão), `hydrogen` (uma carga só), `plane` (onda plana) e `measured` (a tabela lida do artigo, só para o carbono).

## 6. A ferradura

Um corte 1,35 eV abaixo do cruzamento das bandas é quase um círculo em volta de K, com raio de {{small}} a {{large}} Å⁻¹. O detector não vê o círculo inteiro. De um lado, as ondas dos dois átomos se cancelam [@shirley1995], e sobra uma ferradura:

[[fig:horseshoe]]

A linha tracejada é o contorno da banda. O artigo segue a intensidade ao longo dele, pelo ângulo $\beta$, para cada energia. Primeiro a medida:

[[fig:beta-read]]

A conta com as ondas medidas:

[[fig:beta-ours]]

E só com o átomo livre:

[[fig:beta-atom]]

No caso BWD a diferença salta aos olhos: a faixa escura perto de 43 eV vem do mínimo da onda $s$, e o átomo livre não a tem. Os números dizem o mesmo. Esta é a distância média entre a forma calculada e a medida, com cada linha de energia de 0 a 1:

[[table:miss]]

- **BWD:** {{back}} com as ondas medidas, contra {{back_atom}} com o átomo livre.
- **NI:** {{normal}}. Somar o espalhamento nos três primeiros vizinhos melhora para {{normal_near}}.
- **Uma ressalva:** com a luz na normal, só a onda $d$ conta. O $|f|$ da Fig. 5 dá uma faixa brilhante mais estreita em energia que a do mapa medido. Por isso, em NI a onda medida não ganha da onda do átomo.

## 7. Luz circular

A luz circular soma as duas polarizações com um quarto de volta de atraso. O dicroísmo compara as duas mãos:

[[eq:light]]

Perto de K, o sinal vem do encontro das ondas $s$ e $d$:

[[eq:sine]]

Então o dicroísmo mede a fase, que a luz linear não mostra. Com duas ondas iguais e fase de $\pm\pi/2$, as pontas da zona ficam de um lado azuis e do outro laranja, e trocam de cor com o sinal da fase:

[[fig:geometric]]

[[fig:shift]]

**Com a energia, a cor troca três vezes.** O artigo vê isso em 32, 55 e 62 eV:

[[fig:dichroism]]

- **Com as ondas medidas,** as nossas trocas caem nas três energias, porque a fase veio delas. O teste aqui é a forma da curva entre as trocas. O vale estreito em 43 eV é o mínimo da onda $s$.
- **Com o átomo livre,** a primeira sai em {{flip}} eV e as outras não aparecem.
- **Com o espalhamento na folha inteira,** todas as vezes que for preciso, a troca vai para {{flip_layer}} eV. O valor depende muito do potencial escolhido entre os átomos, então não o contamos como previsão.
- **A altura não é comparável.** Os valores do artigo chegam a ±1 e o texto não explica a escala. O nosso máximo é 0,64, e multiplicamos as curvas para que caibam no mesmo gráfico.

Em 47 eV a fase está longe de zero, e cada ponta tem uma cor. Perto de 55 eV a fase é um múltiplo de $\pi$, e as cores mudam de natureza:

[[fig:at47]]

As bandas ao longo de K–M–K′ mostram a passagem:

[[fig:cuts]]

## 8. Quando os vizinhos aparecem

Em 60 eV o sinal da fase quase some. O que resta vem do elétron que bate nos átomos vizinhos antes de sair, o efeito Daimon [@daimon1993,boban2025]. No programa, a onda que sai $\mathbf D_0$ encontra os outros átomos uma vez, ou quantas vezes for preciso [@beeby1968]:

[[eq:scatter]]

$G$ leva a onda de um átomo a outro, e $t_\ell$ diz como cada átomo a desvia. O potencial entre os átomos junta as nuvens dos vizinhos [@mattheiss1964]. Com fase zero e só os primeiros vizinhos, cada ponta fica com duas metades de cores opostas, e elas se invertem quando se cruza o ponto K em energia, como nas Figs. 3(c) e 4 do artigo:

[[fig:slices]]

@@ Na IDE: **Estudo > Fotoemissão (ARPES) > Espalhamento nos outros átomos**. Vem desligado.

## 9. Com a luz no plano de K

Se a luz vem ao longo de Γ–K, duas pontas ficam no plano dela. Ali, por simetria, as duas mãos dão quase o mesmo, e a ponta perde a cor:

[[fig:corner]]

[[fig:nine]]

É o padrão da Fig. 9 do artigo, medido no ALS com 90 eV.

## 10. O grafeno como padrão

Esta é a ideia central do artigo. Se a seção de choque do grafeno é conhecida, medir o grafeno e outro material no mesmo aparelho elimina o detector e o feixe da conta:

[[eq:gauge]]

Calculamos a seção de choque do grafeno na geometria da linha I05 do Diamond, com luz a 50° da normal, somada em um disco de 0,2 Å⁻¹ em volta de K. Depois refizemos a conta do artigo com as intensidades deles:

[[fig:gauge]]

- **Grafeno:** a nossa curva fica, em média, a {{gauge}} da curva do artigo, em uma escala de 0 a 1. Com o átomo livre a diferença é {{gauge_atom}}.
- **Feixe e detector:** o pico em 43,7 eV e a subida depois de 60 eV saem nos dois. Os níveis diferem porque o zero dos eixos das Figs. 12(a) e 12(b) não está impresso.
- **Indeneno:** a seção de choque sai com o máximo perto de 52 eV e o mínimo perto de 62 eV, como no artigo.
- **Uma escolha nossa:** o artigo não diz de que lado de K a luz chega. Um dos lados dá a curva deles e o outro não. Usamos o que dá.

As bandas do grafeno nessa geometria, com luz linear:

[[fig:six]]

**O que não foi calculado:** as bandas do indeneno, da Fig. 6(a). O artigo não dá um modelo para elas, e nós não quisemos inventar um.

## 11. Ruído e partes

O artigo limpa os mapas separando cada um em partes, da mais forte para a mais fraca, pela decomposição em valores singulares:

[[eq:svd]]

Fizemos o mesmo com o **nosso** mapa e ruído gerado no computador, em 41 giros da amostra:

[[fig:pieces]]

[[fig:like]]

No nosso caso, duas partes já guardam {{like2}}% da imagem e oito guardam {{like8}}%. Na medida são precisas oito para passar de 90%. Um mapa de verdade tem mais detalhe que o nosso ruído.

## 12. O código

Um programa curto, com cada passo desta página:

[[code:short]]

@@ Na IDE, abra **Estudo**, ligue **Fotoemissão (ARPES)** e rode. O resultado traz as bandas como o detector as vê e um mapa em uma energia. Fóton, luz, ângulos, onda e espalhamento ficam em **Opções**. Vem desligada, e sem ela nada muda nos outros estudos. No arquivo do projeto, é `study.arpes`.

O programa que fez todos os números da página está em [papers/arpes.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/arpes.velo).

## 13. Como reproduzir na IDE

Abra a [IDE](https://iagolirapasssos.github.io/vello-tb/) e siga a linha do resultado que você quer. O que não está na tabela pode ficar como vem.

| Resultado | Abra | Ligue | Desligue |
|---|---|---|---|
| A ferradura (seção 6) | **Novo > Grafeno na fotoemissão** | Já vem pronto: Fotoemissão (ARPES) com fóton de 34,4 eV, luz linear p a 45°, onda *medida no grafeno (2026)*, mapa em −1,35 eV em volta de K | Bandas em 3D, energia, fônons e Luz já vêm desligados |
| Luz circular na zona inteira (seção 7) | **Novo > Luz circular no grafeno** | Já vem pronto: 47 eV, *dicroísmo: esquerda menos direita*, mapa em −1,2 eV em volta de Γ | O mesmo |
| O átomo livre (seções 6 e 7) | Qualquer um dos dois | **Opções > Onda do elétron que sai: calculada em cada átomo** | O mesmo |
| Os vizinhos (seção 8) | Qualquer um dos dois | **Opções > Espalhamento nos outros átomos: uma vez, nos primeiros vizinhos** | Volte a *nenhum* para comparar |
| Outra energia de fóton ou de mapa | Qualquer um dos dois | **Opções > Energia do fóton** e **Energia do mapa** | O mesmo |
| Curva de calibração e ruído (seções 10 e 11) | Só no computador | `npx velo run --release papers/arpes.velo gauge` e `npx velo run --release papers/arpes.velo pieces` | – |

Depois aperte **Rodar**. As bandas como o detector as vê e o mapa ficam em **Resultados**.

## 14. O que esta comparação mostra e o que não mostra

- **Mostra** que as bandas e a interferência entre os átomos, junto com as ondas medidas, repetem os mapas e a curva de calibração do artigo.
- **Mostra** que o átomo resolvido aqui é exato para um átomo: as energias são iguais às do NIST.
- **Não mostra** que dá para dispensar o experimento. O mínimo em 43 eV e as trocas em 55 e 62 eV não saem do átomo livre, e o espalhamento na folha não os recupera com segurança.
- **O nosso grafeno está sozinho.** O deles está sobre carbeto de silício, com hidrogênio ou índio embaixo.
- **Os pontos medidos** foram lidos de imagens, com erro de alguns por cento da altura de cada gráfico.

[[references]]

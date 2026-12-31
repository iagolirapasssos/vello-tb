# O método tight binding do VelloTB, equação por equação

> Este artigo reúne toda a teoria que o programa usa, na ordem em que ele a usa: dos átomos à matriz, da matriz aos níveis e dos níveis às propriedades. Cada equação é a que está no código, com os trabalhos de onde ela veio.

[[downloads]]

## 1. A ideia em uma página

O tight binding descreve os elétrons de um material com poucos orbitais por átomo. A função de onda é uma soma desses orbitais, e tudo o que se precisa saber cabe em duas tabelas: a energia do elétron em cada orbital e a facilidade com que ele passa de um orbital para o do átomo vizinho, o hopping. A ideia nasceu com Bloch, em 1929 [@bloch1929], e virou ferramenta de cálculo com Slater e Koster, em 1954 [@slater1954]. Há boas revisões do método [@goringe1997,papacon2003].

O caminho do programa tem quatro passos:

1. Montar a estrutura: a célula, os átomos e os vizinhos de cada um.
2. Montar as matrizes $H(\mathbf k)$ e $S(\mathbf k)$ a partir do modelo.
3. Resolver o problema de autovalores e preencher os níveis com os elétrons.
4. Calcular as propriedades a partir dos níveis e dos vetores.

Energias estão em eV e comprimentos em Å, salvo aviso.

## 2. Estrutura

Um cristal é uma célula que se repete. Seus vetores $\mathbf a_i$, os vetores recíprocos $\mathbf b_j$ e as posições dos átomos obedecem a

[[eq:cell]]

com $\boldsymbol\tau_i$ a posição do átomo $i$ na célula. A estrutura pode se repetir em três direções (cristal), duas (folha), uma (fita, fio, tubo) ou nenhuma (molécula). Um nanotubo $(n,m)$ é a folha enrolada ao longo do vetor $\mathbf C$ [@saito1998]:

[[eq:tube]]

e duas folhas giradas só têm célula comum em certos ângulos [@lopes2007], dados por dois inteiros $m$ e $r$:

[[eq:twist]]

Em superfícies curvas, o orbital π de cada átomo aponta na direção que faz o mesmo ângulo com as três ligações [@haddon1986].

@@ `tb_lattice`, `tb_build`, `tb_defects`. Na IDE: **Estrutura**.

## 3. Da equação de Schrödinger às matrizes

Cada elétron se move no potencial de todos os átomos:

[[eq:schrodinger]]

A função de onda é escrita com orbitais $\varphi_{i\alpha}$ centrados nos átomos, já na forma que o teorema de Bloch pede [@bloch1929]:

[[eq:lcao]]

Pôr (eq:lcao) em (eq:schrodinger) e projetar em cada orbital troca a equação diferencial por matrizes,

[[eq:blochsum]]

e os níveis saem do problema generalizado

[[eq:secular]]

Quando os orbitais de átomos vizinhos são tratados como ortogonais, $S$ é a identidade. Quando não são, o programa fatora $S$ e volta a um problema comum:

[[eq:cholesky]]

A mesma física em segunda quantização, com $\varepsilon$ as energias on-site e $t$ os hoppings, é

[[eq:second]]

O grafeno com um orbital π por átomo mostra tudo isso em uma linha. Com hopping $t$ e overlap $s$ entre primeiros vizinhos [@castroneto2009],

[[eq:graphene]]

As bandas se tocam nos cantos da zona, onde $f=0$, e a inclinação ali é a velocidade de Fermi. O overlap $s$ quebra a simetria entre as duas bandas.

@@ `tb_hamiltonian`, funções `assemble` e `at_k`. **Modelo > Alcance e base** liga o overlap.

## 4. Orbitais e regras de Slater e Koster

Cada orbital tem uma parte radial e uma angular, com harmônicos esféricos reais:

[[eq:orbital]]

O elemento de matriz entre dois orbitais tem termos em que o potencial está em um dos dois átomos e termos em que ele está em um terceiro. Slater e Koster [@slater1954] guardam só os de dois centros. Então o hopping só depende da distância $r$ e da direção da ligação. Com o eixo $z$ na ligação, só se misturam orbitais com o mesmo momento angular em torno dela, e restam poucas integrais:

[[eq:twocenter]]

São os números $V_{ss\sigma}$, $V_{sp\sigma}$, $V_{pp\sigma}$, $V_{pp\pi}$ e assim por diante, que um modelo precisa dar. Para uma ligação em qualquer direção, os dois orbitais são girados:

[[eq:rotation]]

As matrizes $D^\ell$ que giram os harmônicos reais vêm de uma recorrência [@ivanic1996], então orbitais $f$ seguem a mesma regra que orbitais $s$. Com $(l,m,n)$ os cossenos diretores da ligação, (eq:rotation) reproduz a tabela de 1954, por exemplo

[[eq:table]]

A ordem dos orbitais troca o sinal quando a soma dos $\ell$ é ímpar:

[[eq:swap]]

@@ `tb_orbitals`. Bases prontas: `s`, `pz`, `p`, `sp2`, `sp3`, `sp3s*`, `d5`, `sp3d5`, `sp3d5s*`, `sp3d5f7`, ou uma escrita à mão. **Modelo > Orbitais de cada elemento**.

## 5. De onde vêm os hoppings

Há três caminhos, e o programa aceita os três.

### 5.1 De um artigo

A maior parte dos modelos traz $V$ ajustado a experimentos ou a DFT. Uma lei diz como ele muda com a distância [@harrison1999,goodwin1989,mehl1996]:

[[eq:laws]]

Também vale uma tabela de pontos, lida com interpolação cúbica. As interações terminam em um raio $r_c$, de modo suave para que as forças não saltem,

[[eq:cutoff]]

ou com a forma usada nos modelos do NRL [@mehl1996]:

[[eq:fermicut]]

Se um par de elementos não está no modelo, vale a média dos dois pares puros, e o programa avisa.

### 5.2 Dos próprios orbitais

O método de Hückel estendido [@hoffmann1963] calcula o hopping em vez de lê-lo. Cada orbital tem a forma de Slater, com um ou dois expoentes $\zeta$:

[[eq:slater]]

O overlap de dois orbitais a uma distância $r$ é uma integral no espaço todo. Em coordenadas elípticas com os átomos nos focos [@mulliken1949],

[[eq:prolate]]

ela vira uma integral dupla,

[[eq:overlap]]

em que $\Theta_{\ell\mu}$ é a parte do harmônico que depende do ângulo com a ligação. O integrando é um polinômio vezes duas exponenciais. O programa usa 10 pontos de Gauss-Laguerre em $\xi$, que são exatos, e 48 de Gauss-Legendre em $\eta$. O hopping segue do overlap pela regra de Wolfsberg e Helmholz [@wolfsberg1952],

[[eq:helmholz]]

com $E_\alpha$ a energia do orbital no átomo, perto do potencial de ionização com sinal trocado. A constante $K$ é 1,75 no trabalho de Hoffmann. A forma ponderada de Ammeter e colaboradores evita que orbitais muito diferentes se misturem na ordem errada [@ammeter1978]:

[[eq:ammeter]]

A biblioteca tem formas e energias para 62 elementos, as reunidas pelo grupo de Hoffmann. Para o carbono há também o conjunto de Kienle, Cerda e Ghosh, ajustado a DFT, com $K=2{,}8$ [@kienle2006].

[[fig:integrals]]

### 5.3 De outro programa

Valores já calculados entram de três modos: linhas de texto com par, integral, distância, hopping e overlap; arquivos `.skf` do DFTB+ [@elstner1998]; e o hamiltoniano de funções de Wannier [@marzari1997], do Wannier90 [@pizzi2020], em que não há integrais de dois centros, só os elementos prontos:

[[eq:wannier]]

Os três caminhos dão as bandas π do grafeno muito parecidas perto do nível de Fermi e diferentes longe dele:

[[fig:graphene]]

@@ `tb_models`, `tb_huckel`, `tb_values`, `tb_io`. **Modelo > Hoppings**: a chave **Calcular os hoppings a partir dos orbitais** e o botão **Colar valores já calculados**.

## 6. O ambiente de cada átomo

As integrais de dois centros esquecem os outros átomos. Três correções opcionais trazem parte deles de volta. Um átomo perto da ligação a blinda [@tang1996]:

[[eq:screening]]

A energia on-site pode seguir o número de vizinhos, o que importa em bordas e defeitos,

[[eq:coordination]]

ou uma densidade de vizinhos, como nos modelos do NRL [@mehl1996,bernstein2000]:

[[eq:nrl]]

@@ `local_density` e `screening`, em `tb_hamiltonian`. **Modelo > Ambiente local**.

## 7. Spin-órbita e campos externos

O acoplamento spin-órbita dobra a base, com spin para cima e para baixo, e age dentro de cada camada de cada átomo:

[[eq:soc]]

Um campo elétrico muda as energias on-site. Só vale em direções nas quais o material termina, com $\mathbf r_0$ o centro da estrutura:

[[eq:electric]]

Um campo magnético entra como fase dos hoppings [@peierls1933]. Em fios, fitas e tubos o potencial vetor é escolhido para não mudar ao longo do eixo $\hat{\mathbf u}$, então a célula continua a mesma para qualquer campo:

[[eq:peierls]]

Em uma folha que se repete nas duas direções isso não é possível, e o fluxo na célula tem de ser um número inteiro de quanta:

[[eq:flux]]

O campo também age no spin, se o termo de Zeeman estiver ligado:

[[eq:zeeman]]

Para nanotubos há ainda a teoria k·p de Ajiki e Ando [@ajiki1996], que descreve só a vizinhança do nível de Fermi e serve de segunda opinião. O segundo termo é a curvatura dos cones do grafeno:

[[eq:kp]]

Ela tem uma [página própria](PAGES/nanotubes/LANG), com todos os gráficos do artigo original refeitos.

@@ `add_soc`, `add_electric` e `add_magnetic`, em `tb_hamiltonian`; `tb_kp`. **Modelo > Física a incluir** e **Campos e carga**.

## 8. Preenchendo os níveis

As somas na zona de Brillouin usam malhas regulares [@monkhorst1976], e o caminho das bandas segue os pontos de alta simetria de cada rede [@setyawan2010]:

[[eq:mesh]]

Pontos $\mathbf k$ e $-\mathbf k$ têm os mesmos níveis quando nada quebra a reversão temporal, e só um deles é calculado. O nível de Fermi é o que dá o número certo de elétrons, com $g_s$ igual a 2 sem spin e 1 com spin:

[[eq:filling]]

Em metais, a ocupação de Methfessel e Paxton converge com menos pontos [@methfessel1989]:

[[eq:mp]]

A quantidade que as forças minimizam é a energia livre:

[[eq:free]]

@@ `tb_kspace`. **Estudo > Pontos k** e **Numérico**.

## 9. Quando a carga e o spin respondem

Em um material com átomos diferentes, a carga se move, e o potencial que ela cria muda o hamiltoniano. As cargas saem da análise de Mulliken [@mulliken1955]:

[[eq:mulliken]]

No esquema SCC-DFTB [@elstner1998] elas voltam como um potencial em cada átomo:

[[eq:scc]]

A função $\gamma$ é a energia de Coulomb entre duas distribuições exponenciais de carga. Longe ela é $e^2/r$, e no mesmo átomo é o parâmetro de Hubbard $U^{\mathrm H}$:

[[eq:gamma]]

com $s$ de curto alcance. A forma de Ohno é a alternativa [@ohno1964]:

[[eq:ohno]]

Em cristais a soma de $1/r$ não converge termo a termo, e o programa usa a de Ewald [@ewald1921]:

[[eq:ewald]]

O magnetismo entra com o termo de Hubbard em campo médio [@hubbard1963], que explica, por exemplo, as bordas magnéticas de fitas zigzag de grafeno [@fujita1996]:

[[eq:hubbard]]

com $n^0_\alpha$ a ocupação do átomo neutro. A energia eletrônica desconta o que a soma dos níveis conta duas vezes:

[[eq:electronic]]

O ciclo se repete até a carga que entra ser a que sai. A mistura de Broyden modificada usa as tentativas anteriores para acertar a próxima [@johnson1988]:

[[eq:broyden]]

em que os vetores $\mathbf u_l$ e os pesos $\gamma_l$ vêm das últimas oito iterações.

@@ `tb_scf`. **Modelo > Física a incluir**: SCC e Hubbard U.

## 10. Propriedades eletrônicas, ópticas e topológicas

Densidades de estados, total e projetada em cada orbital:

[[eq:dos]]

Massas efetivas e velocidades vêm das derivadas das bandas, calculadas por diferenças finitas de quarta ordem:

[[eq:mass]]

A ordem de ligação de Mayer mede quantos pares de elétrons dois átomos dividem [@mayer1983], e a razão de participação diz em quantos átomos um estado se espalha:

[[eq:bondorder]]

[[eq:ipr]]

A luz é tratada na aproximação de dipolo. O operador velocidade é a derivada de $H$, sem parâmetros novos [@pedersen2001]:

[[eq:optics]]

Em uma folha, a condutividade em unidades de $e^2/4\hbar$ dá a fração de luz absorvida, com $\alpha_{\mathrm f}\simeq1/137$. O grafeno absorve $\pi\alpha_{\mathrm f}\simeq2{,}3\%$ [@gusynin2006]. Em um cristal, ela dá a parte imaginária da função dielétrica:

[[eq:absorption]]

O número de Chern soma as fases em volta de cada quadrado de uma malha na zona [@fukui2005], e é inteiro mesmo em malhas pequenas. O modelo de Haldane serve de teste [@haldane1988]:

[[eq:chern]]

@@ `tb_analysis`, `tb_maps`. **Estudo > Elétrons**.

## 11. Transporte

Um fio com um pedaço qualquer no meio conduz segundo Landauer [@landauer1957], com a transmissão escrita em funções de Green [@fisher1981]:

[[eq:landauer]]

As autoenergias $\Sigma_L$ e $\Sigma_R$ são o efeito dos dois contatos sem fim, com $g$ a função de Green da ponta de cada um e $V$ o acoplamento:

[[eq:selfenergy]]

A ponta de um contato sem fim é achada por decimação: cada volta dobra o comprimento da cadeia, e poucas voltas bastam [@sancho1985]. Partindo de $e_0=e^s_0=(E+i0^+)S_{00}-H_{00}$ e dos dois acoplamentos $\alpha_0$ e $\beta_0$,

[[eq:decimation]]

e no fim $g=(e^s)^{-1}$. A uma temperatura $T$, as integrais da transmissão dão a condutância, a termopotência e a condução de calor pelos elétrons:

[[eq:thermo]]

@@ `tb_transport`. **Estudo > Condutância**.

## 12. Energia, forças e mecânica

Um modelo com energia total soma aos níveis ocupados uma repulsão entre os átomos, por pares ou como função de uma soma [@xu1992]:

[[eq:total]]

As forças são a derivada exata dessa energia. O termo com $S$ aparece porque os orbitais andam com os átomos [@feynman1939,pulay1969]:

[[eq:forces]]

Com elas, o programa relaxa átomos e célula pelo método FIRE [@bitzek2006], que é uma dinâmica com freio: a velocidade é zerada sempre que aponta contra a força. A tensão e as constantes elásticas vêm de pequenas deformações para os dois lados, com os átomos relaxados em cada uma:

[[eq:stress]]

Os módulos de um policristal são as médias de Hill [@hill1952] entre os limites de Voigt e Reuss, e uma folha tem as suas próprias fórmulas:

[[eq:hill]]

[[eq:sheetmoduli]]

A curva de energia por volume é ajustada com a equação de Birch e Murnaghan de terceira ordem [@birch1947]:

[[eq:birch]]

As vibrações vêm das forças que aparecem em uma supercélula quando um átomo é deslocado de $h$ [@parlinski1997]:

[[eq:phonons]]

e delas saem a energia livre e o calor específico da rede:

[[eq:thermal]]

@@ `tb_mechanics`. **Estudo > Átomos e forças**.

## 13. Sistemas muito grandes

Resolver a matriz custa o cubo do número de orbitais. Com milhares de átomos, a densidade de estados é obtida sem os níveis, com uma expansão em polinômios de Chebyshev [@weisse2006]. O hamiltoniano é reescalado para caber entre $-1$ e $1$, e os momentos vêm de vetores aleatórios:

[[eq:kpm]]

O núcleo de Jackson $g_n$ tira as oscilações do corte da série. O preço é uma largura de energia que cai com o número de momentos:

[[eq:jackson]]

@@ `tb_kpm`, `tb_linalg`. O programa escolhe este caminho sozinho em células grandes, e **Estudo > Numérico** muda a escolha.

## 14. Como as contas são feitas

- Matrizes densas: redução de Householder a uma matriz tridiagonal e iterações QL, em aritmética real quando a matriz permite.
- Cada ponto $\mathbf k$, deformação, deslocamento ou energia de transmissão é um trabalho separado. Eles se dividem entre os núcleos do computador ou entre as máquinas de um cluster, e o resultado é o mesmo.
- Um cálculo com overlap cuja matriz $S$ não é positiva é recusado com um aviso, em vez de devolver números sem sentido.

## 15. Quanto isso acerta

Todos os valores desta tabela são refeitos nos testes do programa. A lista completa está em [docs/validation.md](https://github.com/iagolirapasssos/vello-tb/blob/main/docs/validation.md).

[[table:checks]]

[[fig:tubes]]

## 16. Como reproduzir na IDE

Abra a [IDE](https://iagolirapasssos.github.io/vello-tb/) e siga a linha do resultado que você quer. O que não está na tabela pode ficar como vem.

| Resultado | Abra | Ligue | Desligue |
|---|---|---|---|
| Bandas com spin-órbita (seção 7) | **Novo > Silício** ou **Novo > MoS2 com spin-órbita** | Bandas, e **Modelo > Física a incluir > Acoplamento spin-órbita** | Compare rodando de novo sem ele |
| Hoppings calculados dos orbitais (seção 5) | **Novo > Tubo a partir dos orbitais** | **Modelo > Hoppings > Calcular os hoppings a partir dos orbitais**, que já vem ligado | Energia, luz e transporte já vêm desligados |
| Carga autoconsistente (seção 9) | **Novo > Grafeno dopado com nitrogênio** | **Cargas autoconsistentes (SCC)**, que já vem ligada | – |
| Magnetismo (seção 9) | **Novo > Fita zigzag magnética** | **Hubbard U (campo médio)**, que já vem ligado | – |
| Número de Chern (seção 10) | **Novo > Isolante de Chern** | **Estudo > Topologia: Sim** | Luz já vem desligada |
| Condutância (seção 11) | **Novo > Nanotubo (6,6)** | **Estudo > Condutância: Sim** | – |
| Energia, rede e fônons (seção 12) | **Novo > Diamante** | **Relaxação**, **Energia e tamanho**, **Constantes elásticas** e **Fônons**: Sim | – |
| Milhares de átomos (seção 13) | **Novo > Folha grande com vacâncias** | **Estudo > Numérico > Solver: expansão de Chebyshev** | Bandas |

Depois aperte **Rodar**. O primeiro caso, escrito como programa para o computador ou para a aba **VelloScript**:

[[code:first]]

Todas as contas da tabela da seção 15 rodam com `velo run --release tests/library.velo`.

## 17. O que o método não faz

- Ele vale tanto quanto os seus parâmetros. Um conjunto ajustado às bandas perto do gap pode errar longe dele.
- As integrais de dois centros deixam de fora os termos de três centros, exceto pelas correções da seção 6.
- O Hückel estendido acerta formas e tendências. Gaps podem errar por 1 eV ou mais, e ele não tem energia total confiável: aqui ele não calcula forças.
- Interações entre elétrons entram só em campo médio. Excitons, satélites e isolantes de Mott ficam de fora.
- A óptica não tem efeitos de campo local nem o termo de Drude, e o transporte é coerente, sem fônons.

[[references]]

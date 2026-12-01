# ⚛️ Mecânica Quântica com Python

[![CI](https://github.com/wandszera/mecanica-quantica-python/actions/workflows/ci.yml/badge.svg)](https://github.com/wandszera/mecanica-quantica-python/actions/workflows/ci.yml)

Curso de Mecânica Quântica em **notebooks Jupyter**, em português, para a graduação em Física. Cada aula une a teoria, escrita em notação de Dirac e com as derivações passo a passo, a simulações numéricas que você roda, modifica e confere.

O curso tem **25 aulas em 7 módulos**, dos fundamentos até a informação quântica, e o **Pacote V**, uma extensão de 7 aulas que vai do cálculo variacional até a Teoria do Funcional da Densidade (DFT). Há também **listas de exercícios** que atravessam os módulos.

## 🧭 Como cada aula é organizada

1. **Objetivos, pré-requisitos e convenções** (unidades, valor de ħ, ordem das bases).
2. **Teoria alternada com código:** cada resultado é seguido de uma célula que o calcula e o **verifica** contra a resposta analítica (`assert`, `np.allclose`).
3. **Figuras:** níveis de energia, densidades de probabilidade, evolução temporal, esfera de Bloch, curvas de energia.
4. **🔍 Explore:** sugestões de parâmetros para mudar e o que observar.
5. **✏️ Exercícios:** analíticos e computacionais, cada um com uma célula para a sua resposta.
6. **📝 Resumo** com as referências.

## 🚀 Como usar

**No navegador, sem instalar nada:** clique em **Colab** ao lado de qualquer aula abaixo.

**No seu computador** (Python 3.12):

```bash
git clone https://github.com/wandszera/mecanica-quantica-python.git
cd mecanica-quantica-python
python -m venv .venv && source .venv/bin/activate     # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab                                           # ou: jupyter notebook
```

Todos os notebooks rodam do início ao fim. A CI executa cada um deles do zero a cada mudança (`pytest`). A pilha é só **NumPy, SciPy e Matplotlib**, mais **SymPy** nas aulas 10 e 11.

## 📚 Aulas

### I. Fundamentos

| Aula | Tema | Abrir |
|---|---|---|
| 1 | Introdução à Mecânica Quântica | [notebook](notebooks/Aula_01_Introducao_Mecanica_Quantica.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_01_Introducao_Mecanica_Quantica.ipynb) |
| 2 | A Equação de Schrödinger e Métodos Numéricos | [notebook](notebooks/Aula_02_Equacao_de_Schrodinger_e_Metodos_Numericos.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_02_Equacao_de_Schrodinger_e_Metodos_Numericos.ipynb) |

### II. Problemas em 1D

| Aula | Tema | Abrir |
|---|---|---|
| 3 | Degrau, Barreira e Tunelamento | [notebook](notebooks/Aula_03_Degrau_Barreira_e_Tunelamento.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_03_Degrau_Barreira_e_Tunelamento.ipynb) |
| 4 | Poço Finito, Delta e Poço Duplo | [notebook](notebooks/Aula_04_Poco_Finito_Delta_e_Poco_Duplo.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_04_Poco_Finito_Delta_e_Poco_Duplo.ipynb) |
| 5 | Potenciais Periódicos e Bandas de Energia | [notebook](notebooks/Aula_05_Potenciais_Periodicos_e_Bandas.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_05_Potenciais_Periodicos_e_Bandas.ipynb) |

### III. Formalismo

| Aula | Tema | Abrir |
|---|---|---|
| 6 | Notação de Dirac e Espaço de Hilbert | [notebook](notebooks/Aula_06_Notacao_de_Dirac.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_06_Notacao_de_Dirac.ipynb) |
| 7 | Operadores Hermitianos e os Postulados da Mecânica Quântica | [notebook](notebooks/Aula_07_Operadores_Hermitianos_e_Postulados.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_07_Operadores_Hermitianos_e_Postulados.ipynb) |
| 8 | Representação Matricial, Operadores Unitários e o Experimento de Stern-Gerlach | [notebook](notebooks/Aula_08_Representacao_Matricial_e_Stern_Gerlach.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_08_Representacao_Matricial_e_Stern_Gerlach.ipynb) |
| 9 | Observáveis Compatíveis, Evolução Temporal e Teorema de Ehrenfest | [notebook](notebooks/Aula_09_Observaveis_Compativeis_e_Evolucao_Temporal.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_09_Observaveis_Compativeis_e_Evolucao_Temporal.ipynb) |

### IV. Momento angular e 3D

| Aula | Tema | Abrir |
|---|---|---|
| 10 | Momento Angular Orbital | [notebook](notebooks/Aula_10_Momento_Angular_Orbital.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_10_Momento_Angular_Orbital.ipynb) |
| 11 | Spin e Adição de Momento Angular | [notebook](notebooks/Aula_11_Spin_e_Adicao_de_Momento_Angular.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_11_Spin_e_Adicao_de_Momento_Angular.ipynb) |
| 12 | Equação de Schrödinger em 3D e Potenciais Centrais | [notebook](notebooks/Aula_12_Schrodinger_em_3D_e_Potenciais_Centrais.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_12_Schrodinger_em_3D_e_Potenciais_Centrais.ipynb) |
| 13 | Átomo de Hidrogênio | [notebook](notebooks/Aula_13_Atomo_de_Hidrogenio.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_13_Atomo_de_Hidrogenio.ipynb) |

### V. Oscilador e métodos aproximados

| Aula | Tema | Abrir |
|---|---|---|
| 14 | Oscilador Harmônico Quântico | [notebook](notebooks/Aula_14_Oscilador_Harmonico_Quantico.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_14_Oscilador_Harmonico_Quantico.ipynb) |
| 15 | Poço Infinito e Teoria de Perturbação Não Degenerada | [notebook](notebooks/Aula_15_Poco_Infinito_e_Teoria_da_Perturbacao.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_15_Poco_Infinito_e_Teoria_da_Perturbacao.ipynb) |
| 16 | Perturbação Degenerada — Estrutura Fina, Efeito Zeeman e Efeito Stark | [notebook](notebooks/Aula_16_Perturbacao_Degenerada.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_16_Perturbacao_Degenerada.ipynb) |
| 17 | Métodos Variacional e WKB | [notebook](notebooks/Aula_17_Variacional_e_WKB.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_17_Variacional_e_WKB.ipynb) |
| 18 | Perturbação Dependente do Tempo | [notebook](notebooks/Aula_18_Perturbacao_Dependente_do_Tempo.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_18_Perturbacao_Dependente_do_Tempo.ipynb) |

### VI. Muitas partículas

| Aula | Tema | Abrir |
|---|---|---|
| 19 | Partículas Idênticas e o Princípio de Pauli | [notebook](notebooks/Aula_19_Particulas_Identicas_e_Pauli.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_19_Particulas_Identicas_e_Pauli.ipynb) |

### VII. Informação quântica

| Aula | Tema | Abrir |
|---|---|---|
| 20 | Matriz Densidade e Decoerência | [notebook](notebooks/Aula_20_Matriz_Densidade_e_Decoerencia.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_20_Matriz_Densidade_e_Decoerencia.ipynb) |
| 21 | Introdução à Computação Quântica | [notebook](notebooks/Aula_21_Introducao_Computacao_Quantica.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_21_Introducao_Computacao_Quantica.ipynb) |
| 22 | Emaranhamento, EPR e a Desigualdade de Bell | [notebook](notebooks/Aula_22_Emaranhamento_EPR_e_Bell.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_22_Emaranhamento_EPR_e_Bell.ipynb) |
| 23 | Teleporte Quântico | [notebook](notebooks/Aula_23_Teleportacao_Quantica.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_23_Teleportacao_Quantica.ipynb) |
| 24 | Codificação Superdensa | [notebook](notebooks/Aula_24_Codificacao_Superdensa.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_24_Codificacao_Superdensa.ipynb) |
| 25 | Algoritmos Quânticos — Deutsch-Jozsa e Grover | [notebook](notebooks/Aula_25_Algoritmos_Deutsch_Jozsa_e_Grover.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Aula_25_Algoritmos_Deutsch_Jozsa_e_Grover.ipynb) |

### Pacote V — Métodos Variacionais e Estrutura Eletrônica

Extensão do curso, do cálculo variacional à DFT: modelos 1D com Coulomb suavizado, sempre comparados com a solução exata. O corpo das aulas é para o fim da graduação; as seções 🔬 *Aprofundamento* são para a pós.

| Aula | Tema | Abrir |
|---|---|---|
| V1 | Cálculo Variacional — do Funcional à Equação de Schrödinger | [notebook](notebooks/Pacote_V01_Calculo_Variacional.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Pacote_V01_Calculo_Variacional.ipynb) |
| V2 | Método Variacional Linear — Bases Não Ortogonais e a Equação $H\mathbf c = ES\mathbf c$ | [notebook](notebooks/Pacote_V02_Variacional_Linear.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Pacote_V02_Variacional_Linear.ipynb) |
| V3 | Aproximação de Hartree e o Laço Autoconsistente | [notebook](notebooks/Pacote_V03_Hartree_e_Autoconsistencia.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Pacote_V03_Hartree_e_Autoconsistencia.ipynb) |
| V4 | Hartree-Fock — Determinantes de Slater e a Energia de Troca | [notebook](notebooks/Pacote_V04_Hartree_Fock.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Pacote_V04_Hartree_Fock.ipynb) |
| V5 | Fundamentos da DFT — Thomas-Fermi e os Teoremas de Hohenberg-Kohn | [notebook](notebooks/Pacote_V05_Fundamentos_da_DFT.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Pacote_V05_Fundamentos_da_DFT.ipynb) |
| V6 | Kohn-Sham — Orbitais, a Energia de Troca e Correlação e a LDA | [notebook](notebooks/Pacote_V06_Kohn_Sham.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Pacote_V06_Kohn_Sham.ipynb) |
| V7 | Funcionais e Seus Limites — Autointeração, Descontinuidade da Derivada e Correlação Estática | [notebook](notebooks/Pacote_V07_Funcionais_e_Limites.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Pacote_V07_Funcionais_e_Limites.ipynb) |

## ✏️ Listas de exercícios

| Lista | Tema | Abrir |
|---|---|---|
| 2 | Momento angular, spin e adição de momentos | [notebook](notebooks/Lista_02_Momento_Angular_e_Spin.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Lista_02_Momento_Angular_e_Spin.ipynb) |
| 4 | Informação quântica | [notebook](notebooks/Lista_04_Informacao_Quantica.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Lista_04_Informacao_Quantica.ipynb) |
| 5 | Problemas em uma e três dimensões | [notebook](notebooks/Lista_05_1D_e_3D.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Lista_05_1D_e_3D.ipynb) |
| 6 | Métodos aproximados e partículas idênticas | [notebook](notebooks/Lista_06_Metodos_Aproximados_e_Particulas_Identicas.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Lista_06_Metodos_Aproximados_e_Particulas_Identicas.ipynb) |
| V | Métodos variacionais e estrutura eletrônica | [notebook](notebooks/Lista_V_Metodos_Variacionais_e_Estrutura_Eletronica.ipynb) · [Colab](https://colab.research.google.com/github/wandszera/mecanica-quantica-python/blob/main/notebooks/Lista_V_Metodos_Variacionais_e_Estrutura_Eletronica.ipynb) |

## 📐 Convenções

- **Notação de Dirac** em todo o curso: kets como vetores-coluna, bra = conjugado transposto.
- **Unidades explícitas.** Quando uma aula usa ħ = 1 (ou unidades atômicas, no Pacote V), isso é dito no texto e no código.
- **Base de spin e de qubits:** |0⟩ = |↑⟩ = (1, 0)ᵀ e |1⟩ = |↓⟩ = (0, 1)ᵀ; no produto tensorial, o primeiro fator do `np.kron` é o primeiro qubit.
- **Problemas em malha** dizem o método (diferenças finitas, número de pontos, condições de contorno) e comparam com o resultado analítico.

## 📖 Referências

- N. Zettili, *Quantum Mechanics: Concepts and Applications*, 2ª ed. (Wiley): referência principal das aulas 1–25.
- C. Cohen-Tannoudji, B. Diu e F. Laloë, *Quantum Mechanics*: complemento.
- **Pacote V:** A. Szabo e N. S. Ostlund, *Modern Quantum Chemistry* (Hartree-Fock); R. G. Parr e W. Yang, *Density-Functional Theory of Atoms and Molecules*; K. Burke, *The ABC of DFT*; e, para os modelos 1D, E. Wagner et al., *Phys. Chem. Chem. Phys.* **14**, 8581 (2012).

Cada aula cita no resumo os capítulos e artigos que usou.

## ℹ️ Sobre os exercícios

Esta é a versão do aluno: os exercícios vêm sem resolução.

## 👤 Autor

**Wanderson Araujo**, doutorando em Física (UFPel), com pesquisa em física computacional, DFT e aprendizado de máquina para materiais. Perfil: [github.com/wandszera](https://github.com/wandszera).

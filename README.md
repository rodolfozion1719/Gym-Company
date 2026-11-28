# GymComp (Gym Companion)

CLI em Python para registro de treinos de musculação, cálculo de volume por exercício (carga × repetições) e geração de resumo da sessão — atualmente em transição gradual do código procedural para Programação Orientada a Objetos (POO).

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat-square&logo=python&logoColor=white)
![Versão](https://img.shields.io/badge/Versão-v0.2.1-2ea44f?style=flat-square)
![Status](https://img.shields.io/badge/Status-Em%20Refatoração%20(POO)-0969da?style=flat-square)

> [!NOTE]
> **Status da versão v0.2.1 (`feature/poo-v0.3.0`):**  
> A CLI procedural (`main.py`) permanece preservada na branch `main` (`v0.2.0`). Nesta etapa intermediária (**v0.2.1**), foi iniciada a modelagem em POO no arquivo `models.py` com a classe `Serie`, ainda sem integração com o `main.py`.

## Novidades da v0.2.1 (Início da POO)

- **Criação de `models.py` com a classe `Serie`:**
  - Atributos: `reps`, `peso` e `rpe` (opcional, padrão `None`).
  - Validações no `__init__` com `ValueError`: bloqueia `peso < 0`, `reps` fora de `1` a `25` e `rpe` fora de `1` a `10`.
  - Método `volume()`: calcula o volume individual da série (`reps * peso`).
- **Limpeza do repositório:** remoção do arquivo vazio `treino.py`.

## O que o programa executa hoje (`main.py`)

O `main.py` segue operando no fluxo interativo de terminal em quatro etapas:

1. **Escolha da divisão de treino:** exibe um menu numérico com 5 divisões pré-definidas e lista automaticamente todos os exercícios do treino escolhido.
2. **Registro série a série:** percorre cada exercício da divisão pedindo a quantidade de séries e a carga inicial (kg). A cada série, registra as repetições e pergunta se deseja manter ou alterar a carga para a série seguinte.
3. **Cálculo de volume e resumo por exercício:** ao concluir cada exercício, calcula a tonelagem somando `carga × repetições` de cada série e exibe as cargas usadas, as repetições, o total de séries e o volume levantado.
4. **Resumo final da sessão (`TREINO COMPLETO`):** ao terminar todos os exercícios da divisão, lista cada exercício registrado com suas cargas, séries, repetições e o **volume total individual de cada exercício** (ainda sem soma global única da sessão nem persistência em arquivo/banco).

### Divisões disponíveis no menu

| Opção | Divisão | Exercícios cadastrados |
| :---: | :--- | :---: |
| 1 | Peito e Ombro | 10 |
| 2 | Costas e Antebraço | 9 |
| 3 | Tríceps e Bíceps | 7 |
| 4 | Perna 1 (Quadríceps e Isquiossurais) | 6 |
| 5 | Perna 2 (Quadríceps e Isquiossurais) | 6 |

## Como executar

Requer **Python 3.8+** (usa apenas a biblioteca padrão, sem dependências externas).

```bash
git clone https://github.com/rodolfozion1719/Gym-Company.git
cd Gym-Company
python main.py
```

## Próximos passos (rumo à v0.3.0)

- Modelar e testar as classes `Exercicio` e `Treino` em `models.py` usando composição (incluindo o volume total consolidado da sessão).
- Integrar `models.py` ao `main.py` na **v0.3.0**, substituindo os dicionários pelos objetos e tratando erros de entrada.

Padrões de Projeto (GoF) e persistência em banco de dados (SQLite) ficam planejados apenas para versões futuras, após a base em POO estar consolidada. Detalhes completos em [docs/roadmap_v3.md](docs/roadmap_v3.md).

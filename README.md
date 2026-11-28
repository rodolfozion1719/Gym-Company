# GymComp (Gym Companion)

CLI procedural em Python para registro de treinos de musculação, cálculo de volume por exercício (carga × repetições) e geração de resumo da sessão.

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat-square&logo=python&logoColor=white)
![Versão](https://img.shields.io/badge/Versão-v0.2.0-2ea44f?style=flat-square)
![Status](https://img.shields.io/badge/Status-Congelado%20(Procedural)-0969da?style=flat-square)

> [!NOTE]
> **Versão v0.2.0 congelada (código procedural):**  
> Esta versão permanece como registro da implementação procedural em Python. O próximo passo do projeto é iniciar a refatoração para **Programação Orientada a Objetos (POO)** na **v0.3.0**.

## O que o programa faz hoje (v0.2.0)

O `main.py` executa um fluxo interativo no terminal em quatro etapas:

1. **Escolha da divisão de treino:** exibe um menu numérico com 5 divisões pré-definidas e lista automaticamente todos os exercícios do treino escolhido.
2. **Registro série a série:** percorre cada exercício da divisão pedindo a quantidade de séries e a carga inicial (kg). A cada série, registra as repetições e pergunta se deseja manter ou alterar a carga para a série seguinte.
3. **Cálculo de volume e resumo por exercício:** ao concluir cada exercício, calcula a tonelagem somando `carga × repetições` de cada série e exibe as cargas usadas, as repetições, o total de séries e o volume levantado.
4. **Resumo final da sessão (`TREINO COMPLETO`):** ao terminar todos os exercícios da divisão, lista cada exercício registrado com suas cargas, séries, repetições e o **volume total individual de cada exercício** (nesta versão não há soma global única de toda a sessão nem salvamento em arquivo/banco).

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
git clone [<url-do-repositorio>](https://github.com/rodolfozion1719/Gym-Company)
cd GymCompanion
python main.py
```

## Próximos passos (v0.3.0)

O foco da **v0.3.0** é começar a migração do código procedural para **Programação Orientada a Objetos (POO)**, estruturando o domínio nas classes `Serie`, `Exercicio` e `Treino` (incluindo o volume total consolidado da sessão).

Padrões de Projeto (GoF) e persistência em banco de dados (SQLite) ficam planejados apenas para versões futuras, após a base em POO estar consolidada. Detalhes completos em [docs/roadmap_v3.md](docs/roadmap_v3.md).

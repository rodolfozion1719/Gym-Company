# Roadmap GymComp — v0.3.0 e Visão Futura

> Este documento registra o plano de evolução do **GymComp**, mantendo o código procedural da **v0.2.0** (`main.py`) intacto.

---

## 🎯 Escopo da v0.3.0 — Início da Refatoração para POO

O objetivo da **v0.3.0** é dar o primeiro passo na transição do script procedural da v0.2.0 para **Programação Orientada a Objetos (POO)**, organizando as entidades principais do domínio sem adicionar complexidade de padrões GoF ou banco de dados nesta etapa.

### Modelagem de Domínio (Classes)

- **`Serie`**
  - Atributos: carga, repetições, RPE (*Rate of Perceived Exertion*).
  - Responsabilidade: cálculo individual de esforço/volume da série.
- **`Exercicio`**
  - Atributos: nome, grupo muscular, lista de instâncias de `Serie`.
  - Responsabilidade: cálculo do volume total do exercício a partir de suas séries.
- **`Treino`**
  - Atributos: data, divisão/split, lista de instâncias de `Exercicio`.
  - Responsabilidade: cálculo do volume total consolidado da sessão de treino.

---

## 🔭 Visão futura (versões posteriores)

Os itens abaixo ficam registrados como evolução futura, para serem estudados e implementados somente após a base em POO da v0.3.0 estar consolidada:

### Padrões de Projeto (GoF)
- **Strategy:** isolar algoritmos de cálculo (volume bruto $\text{peso} \times \text{reps}$, 1RM estimada pelas fórmulas de Brzycki/Epley e tonnage ponderado por RPE).
- **Composite:** tratar `Serie`, `Exercicio` e `Treino` sob uma interface comum para cálculo uniforme de volume em hierarquia.
- **Factory:** centralizar a instanciação de diferentes tipos de séries (*aquecimento*, *working set*, *drop-set*) sem espalhar blocos `if/else`.
- **Observer:** disparar alertas/notificações ao atingir um novo PR (Recorde Pessoal) ou registrar sobrecarga progressiva.

### Persistência de Dados (SQLite)
- Migrar do armazenamento em memória/arquivos planos para tabelas relacionais em **SQLite**.
- **Repository Pattern:** `TreinoRepository` e `ExercicioRepository` para isolar consultas SQL das classes de domínio.
- **Singleton:** gerenciar a instância única de conexão com o banco `.db`.

# rgfedz: Distributed AI Orchestration for the Birch and Swinnerton-Dyer Conjecture

[![Lean 4 Verification](https://github.com/prompttoapp-lgtm/rgfedz/actions/workflows/verify-proofs.yml/badge.svg)](https://github.com/prompttoapp-lgtm/rgfedz/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Formal Math: Mathlib 4](https://img.shields.io/badge/Formal_Math-Lean_4_/_Mathlib-blueviolet.svg)](https://leanprover-community.github.io/)

> **rgfedz** is an autonomous multi-agent formal theorem proving orchestration framework targeting the **Birch and Swinnerton-Dyer (BSD) Conjecture** — one of the seven Millennium Prize Problems designated by the Clay Mathematics Institute.

Inspired by frontier breakthroughs in AI-assisted mathematics (such as the Lean 4 formalization pipelines used by researchers at Anthropic and the Mathlib community), **rgfedz** implements an automated **Macro-Strategist / Micro-Prover** loop with Monte Carlo Tree Search (MCTS), dependency DAG tracking, and rigorous formal kernel verification.

---

## 🏛️ Mathematical Background: The BSD Conjecture

Let $E$ be an elliptic curve defined over the rational numbers $\mathbb{Q}$:
$$y^2 = x^3 + ax + b \quad (a, b \in \mathbb{Q}, \Delta \neq 0)$$

By the **Mordell-Weil theorem**, the group of rational points $E(\mathbb{Q})$ is a finitely generated abelian group:
$$E(\mathbb{Q}) \cong \mathbb{Z}^r \oplus E(\mathbb{Q})_{\text{tors}}$$
where $r = \operatorname{rank}(E(\mathbb{Q}))$ is the algebraic rank, and $E(\mathbb{Q})_{\text{tors}}$ is the finite torsion subgroup.

Associated to $E$ is its Hasse-Weil $L$-function $L(E, s)$, defined as an Euler product for $\operatorname{Re}(s) > 3/2$ and analytically continued to the entire complex plane $\mathbb{C}$ by the Modularity Theorem (Wiles, Taylor-Wiles, Breuil-Conrad-Diamond-Taylor).

### 1. The Weak BSD Conjecture
The algebraic rank $r$ is equal to the order of vanishing of $L(E, s)$ at the central point $s = 1$:
$$\operatorname{ord}_{s=1} L(E, s) = r$$

### 2. The Strong BSD Conjecture
The leading coefficient of the Taylor expansion of $L(E, s)$ at $s = 1$ is given by:
$$\lim_{s \to 1} \frac{L(E, s)}{(s-1)^r} = \frac{\Omega(E) \cdot R(E) \cdot \#\operatorname{Ш}(E) \cdot \prod_{p \mid N} c_p}{(\#E(\mathbb{Q})_{\text{tors}})^2}$$

where:
* **$\Omega(E)$**: Real period (or fundamental volume of $E(\mathbb{R})$).
* **$R(E)$**: Elliptic regulator (Gram determinant of the canonical Néron-Tate height pairing).
* **$\operatorname{Ш}(E)$**: The Tate-Shafarevich group, measuring failure of the Hasse local-to-global principle. Conjectured to be finite for all $E$.
* **$c_p$**: Local Tamagawa numbers at primes of bad reduction dividing the conductor $N$.
* **$\#E(\mathbb{Q})_{\text{tors}}$**: Cardinality of the torsion subgroup.

---

## 🏗️ Orchestration Architecture

```
                                +---------------------------+
                                |     Master Conjecture     |
                                |       (Strong BSD)        |
                                +-------------+-------------+
                                              |
                                              v
                                +---------------------------+
                                |  Macro-Strategist Agent   |
                                | (Top-Down Goal Reduction) |
                                +-------------+-------------+
                                              |
                     +------------------------+------------------------+
                     |                        |                        |
                     v                        v                        v
             [ Goal: Rank 0 ]         [ Goal: Rank 1 ]        [ Goal: Rank r >= 2 ]
            (Coates-Wiles, Kol.)     (Gross-Zagier, Euler)     (Selmer / Iwasawa)
                     |                        |                        |
                     +------------------------+------------------------+
                                              |
                                              v
                              +-------------------------------+
                              |    Lemma Dependency DAG       |
                              |  (NetworkX / Topological Q)   |
                              +---------------+---------------+
                                              |
                                              v
                              +-------------------------------+
                              |      Asynchronous Pool        |
                              |   of Micro-Prover Workers     |
                              |  (MCTS Tactic Search Engine)  |
                              +---------------+---------------+
                                              |
                      +-----------------------+-----------------------+
                      |                                               |
                      v                                               v
          +-----------------------+                       +-----------------------+
          |   Lean 4 Kernel Check |                       |   Proof Refactoring   |
          |  (Zero Hallucination) |                       | & Dependency Pruning  |
          +-----------------------+                       +-----------------------+
```

### Key Components

1. **Formal Engine (`formal/`)**:
   - Written in **Lean 4** and integrated with **Mathlib 4**.
   - Encapsulates exact definitions for elliptic curves, Mordell-Weil groups, heights, $L$-series, and Selmer groups.
   - Formalizes known theorems (Coates-Wiles, Gross-Zagier, Kolyvagin, Bhargava-Shankar) as established foundations so workers don't reinvent known mathematics.

2. **Lemma Dependency DAG (`orchestrator/dag.py`)**:
   - Tracks mathematical hypotheses, intermediate lemmata, and unresolved goals (`sorry` tokens).
   - Automatically computes topological execution orders and unblocks downstream proofs when prerequisites are verified.

3. **Multi-Agent Worker Pool (`orchestrator/workers/`)**:
   - **Macro-Strategist**: Uses mathematical knowledge bases to formulate candidate sub-lemmas.
   - **Tactic-Prover**: Generates sequences of Lean 4 tactics (`ring`, `linarith`, `simp`, `apply`, `exact`, etc.) via Monte Carlo Tree Search.
   - **Critic / Verifier**: Evaluates compilation output from the Lean kernel. Re-injects type mismatches and compiler feedback into the exploration loop.
   - **Refactorer**: Minimizes proof scripts, removing dead branches and optimizing tactic applications.

---

## 🚀 Quick Start

### 1. Prerequisites
* Python 3.10+
* (Optional for full compilation) [Lean 4 & elan](https://leanprover-community.github.io/get_started.html)

### 2. Setup
```bash
# Clone the repository
git clone https://github.com/prompttoapp-lgtm/rgfedz.git
cd rgfedz

# Install dependencies
pip install -r requirements.txt
```

### 3. Running the Orchestrator
```bash
# Display system overview and goals
python cli.py status

# Launch the distributed worker orchestration
python cli.py run --workers 4 --max-depth 5

# Inspect current progress of the Lemma DAG
python cli.py inspect
```

---

## 📁 Repository Layout

```
rgfedz/
├── formal/
│   ├── BSD.lean                       # Formal definition of BSD (Weak & Strong)
│   ├── EllipticCurve.lean             # Mordell-Weil theorem, Selmer & Tate-Shafarevich groups
│   ├── LFunction.lean                 # L-function, modularity, functional equation
│   ├── HeightPairing.lean             # Néron-Tate canonical height & regulator
│   ├── Tamagawa.lean                  # Local factors and Tamagawa numbers
│   └── KnownResults.lean              # Coates-Wiles, Gross-Zagier, Kolyvagin
├── orchestrator/
│   ├── config.py                      # Concurrency and search hyperparameters
│   ├── models.py                      # Data models (Goal, Lemma, ProofState)
│   ├── dag.py                         # Graph dependency manager
│   ├── verification.py                # Lean 4 kernel compiler & feedback loop
│   ├── tree_search.py                 # MCTS tactical exploration
│   ├── knowledge_base.py              # Number theory & arithmetic geometry context
│   ├── workers/                       # Distributed worker agents
│   └── engine.py                      # Central event orchestrator
├── .github/workflows/
│   ├── verify-proofs.yml              # CI automated Lean verification
│   └── orchestrator-ci.yml            # CI test suite
├── cli.py                             # Command-line interface
└── lakefile.lean                      # Lean 4 Lake configuration
```

---

## 📜 License
Released under the [MIT License](LICENSE).

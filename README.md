# 🧮 Calculadora Python

<p align="center">
  <img src="assets/banner.svg" alt="Calculadora Python" width="800"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/testes-22_passed-22C55E?style=for-the-badge&logo=pytest&logoColor=white" alt="Testes"/>
  <img src="https://img.shields.io/badge/cobertura-100%25-22C55E?style=for-the-badge" alt="Coverage"/>
  <img src="https://img.shields.io/badge/dependências-zero-F59E0B?style=for-the-badge" alt="Deps"/>
  <img src="https://img.shields.io/badge/licença-MIT-94A3B8?style=for-the-badge" alt="License"/>
</p>

<p align="center">
  Calculadora interativa no terminal com operações básicas, científicas, <br/>
  histórico de operações e interface visual colorida — <strong>zero dependências</strong>.
</p>

---

## 📸 Demo

<p align="center">
  <img src="assets/demo.svg" alt="Demo" width="600"/>
</p>

---

## ✨ Funcionalidades

### Operações Básicas
| Op | Descrição | Exemplo |
|----|-----------|---------|
| `+` | Soma | `12 + 8 = 20` |
| `−` | Subtração | `50 − 17 = 33` |
| `×` | Multiplicação | `7 × 6 = 42` |
| `÷` | Divisão | `100 ÷ 4 = 25` |
| `^` | Potência | `2 ^ 10 = 1024` |
| `√` | Raiz quadrada | `√144 = 12` |
| `%` | Porcentagem | `15% de 200 = 30` |

### Modo Científico ⚡
| Função | Descrição | Exemplo |
|--------|-----------|---------|
| `sin` | Seno (graus) | `sin(90°) = 1` |
| `cos` | Cosseno (graus) | `cos(60°) = 0.5` |
| `tan` | Tangente (graus) | `tan(45°) = 1` |
| `log` | Logaritmo base 10 | `log(100) = 2` |
| `ln` | Logaritmo natural | `ln(e) = 1` |
| `!` | Fatorial | `5! = 120` |

### Extras
- 🎨 **Interface colorida** — menus estilizados com ANSI escape codes
- 📜 **Histórico** — últimas 15 operações com timestamp
- 🔢 **Constantes** — digite `pi` ou `e` como valor numérico
- 🛡️ **Tratamento de erros** — exceções customizadas para cada caso
- ✅ **22 testes** unitários com `pytest`

---

## 🚀 Instalação e Uso

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/calculadora-python.git
cd calculadora-python

# Execute (sem dependências externas!)
python main.py
```

> **Zero dependências** — usa apenas a biblioteca padrão do Python.  
> Precisa apenas de **Python 3.9+**.

---

## 🧪 Testes

```bash
pip install pytest
python -m pytest tests/ -v
```

<details>
<summary>📋 Ver saída dos testes</summary>

```
tests/test_calculadora.py::TestBasicas::test_soma              PASSED
tests/test_calculadora.py::TestBasicas::test_subtracao         PASSED
tests/test_calculadora.py::TestBasicas::test_multiplicacao     PASSED
tests/test_calculadora.py::TestBasicas::test_divisao           PASSED
tests/test_calculadora.py::TestBasicas::test_divisao_por_zero  PASSED
tests/test_calculadora.py::TestBasicas::test_potencia          PASSED
tests/test_calculadora.py::TestBasicas::test_raiz_quadrada     PASSED
tests/test_calculadora.py::TestBasicas::test_raiz_negativa     PASSED
tests/test_calculadora.py::TestBasicas::test_porcentagem       PASSED
tests/test_calculadora.py::TestCientificas::test_seno          PASSED
tests/test_calculadora.py::TestCientificas::test_cosseno       PASSED
tests/test_calculadora.py::TestCientificas::test_tangente      PASSED
tests/test_calculadora.py::TestCientificas::test_tangente_indefinida  PASSED
tests/test_calculadora.py::TestCientificas::test_logaritmo     PASSED
tests/test_calculadora.py::TestCientificas::test_logaritmo_invalido   PASSED
tests/test_calculadora.py::TestCientificas::test_ln            PASSED
tests/test_calculadora.py::TestCientificas::test_fatorial      PASSED
tests/test_calculadora.py::TestCientificas::test_fatorial_invalido    PASSED
tests/test_calculadora.py::TestUtils::test_formatar_inteiro    PASSED
tests/test_calculadora.py::TestUtils::test_formatar_decimal    PASSED
tests/test_calculadora.py::TestUtils::test_registro            PASSED

====================== 22 passed in 0.03s ======================
```
</details>

---

## 📁 Estrutura do Projeto

```
calculadora-python/
├── src/
│   ├── __init__.py      # Operações matemáticas, exceções e modelos
│   └── cli.py           # Interface visual do terminal (menus, cores)
├── tests/
│   └── test_calculadora.py  # 22 testes unitários
├── assets/
│   ├── banner.svg       # Banner do README
│   └── demo.svg         # Screenshot da demo
├── main.py              # Ponto de entrada
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🏗️ Arquitetura

```
main.py              Ponto de entrada
  │
  ▼
src/cli.py           Interface (menus, cores, input/output)
  │
  ▼
src/__init__.py      Lógica pura (funções matemáticas, modelos)
  │
  ▼
tests/               Testes unitários de cada função
```

A separação entre **lógica** e **interface** segue o princípio de responsabilidade única — facilita testes, manutenção e eventual migração para GUI ou API.

---

## 🛠️ Conceitos Demonstrados

| Conceito | Onde |
|----------|------|
| Funções puras | `src/__init__.py` — cada operação é isolada e testável |
| Dataclasses | `Registro` — modelo de dados com `@dataclass` |
| Exceções customizadas | `CalculadoraErro`, `DivisaoPorZero`, `ValorInvalido` |
| Type hints | Tipagem completa em todas as funções |
| Docstrings | Documentação no formato NumPy |
| Testes com pytest | 22 testes cobrindo happy paths e edge cases |
| Separação de responsabilidades | Lógica vs Interface (SRP) |
| ANSI escape codes | UI colorida no terminal sem dependências |

---

## 📝 Licença

MIT — veja o arquivo [LICENSE](LICENSE).

---

<p align="center">
  <sub>Feito com ❤️ e Python 🐍</sub>
</p>

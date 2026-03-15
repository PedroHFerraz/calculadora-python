"""
Interface de linha de comando (CLI) da calculadora.

Responsável por toda a interação visual no terminal.
"""

from __future__ import annotations

from src import (
    OPERACOES_BASICAS,
    OPERACOES_CIENTIFICAS,
    PI,
    EULER,
    CalculadoraErro,
    Registro,
    formatar_numero,
)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Cores ANSI
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class Cor:
    """Códigos de cor ANSI para terminal."""

    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"

    LARANJA = "\033[38;5;208m"
    VERDE = "\033[38;5;78m"
    VERMELHO = "\033[38;5;203m"
    AZUL = "\033[38;5;75m"
    CINZA = "\033[38;5;245m"
    BRANCO = "\033[38;5;255m"
    AMARELO = "\033[38;5;221m"


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Componentes visuais
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def exibir_menu() -> None:
    """Exibe o menu principal estilizado."""
    c = Cor
    o, g, v, w, am, vm = c.LARANJA, c.CINZA, c.VERDE, c.BRANCO, c.AMARELO, c.VERMELHO
    r, b, d = c.RESET, c.BOLD, c.DIM

    print(f"""
{o}╔══════════════════════════════════════════════════╗
║{r}{b}             🧮  CALCULADORA  PYTHON              {r}{o}║
╠══════════════════════════════════════════════════╣
║                                                  ║
║  {g}[{v}1{g}]{r}{w} Soma          {g}[{v}5{g}]{r}{w} Potência           {o}║
║  {g}[{v}2{g}]{r}{w} Subtração     {g}[{v}6{g}]{r}{w} Raiz Quadrada      {o}║
║  {g}[{v}3{g}]{r}{w} Multiplicação {g}[{v}7{g}]{r}{w} Porcentagem        {o}║
║  {g}[{v}4{g}]{r}{w} Divisão       {g}[{v}8{g}]{r}{w} Científica ⚡      {o}║
║                                                  ║
║  {g}[{am}9{g}]{r}{d} Histórico     {g}[{vm}0{g}]{r}{d} Sair               {o}║
╚══════════════════════════════════════════════════╝{r}""")


def exibir_submenu_cientifico() -> None:
    """Exibe o submenu de operações científicas."""
    c = Cor
    az, g, v, w, vm = c.AZUL, c.CINZA, c.VERDE, c.BRANCO, c.VERMELHO
    r, b, d = c.RESET, c.BOLD, c.DIM

    print(f"""
  {az}┌────────────────────────────────────────┐
  │{r}{b}        ⚡  MODO CIENTÍFICO             {r}{az}│
  ├────────────────────────────────────────┤
  │                                        │
  │  {g}[{v}1{g}]{r}{w} sin    {g}[{v}2{g}]{r}{w} cos    {g}[{v}3{g}]{r}{w} tan       {az}│
  │  {g}[{v}4{g}]{r}{w} log    {g}[{v}5{g}]{r}{w} ln     {g}[{v}6{g}]{r}{w} fatorial  {az}│
  │                                        │
  │  {d}π = {formatar_numero(PI)}   e = {formatar_numero(EULER)}{r}   {az}│
  │  {g}[{vm}0{g}]{r}{d} Voltar                            {az}│
  └────────────────────────────────────────┘{r}""")


def exibir_historico(historico: list[Registro]) -> None:
    """Exibe o histórico de operações."""
    c = Cor
    print(f"\n  {c.AMARELO}{c.BOLD}📜  HISTÓRICO DE OPERAÇÕES{c.RESET}")
    print(f"  {c.CINZA}{'─' * 44}{c.RESET}")

    if not historico:
        print(f"  {c.DIM}Nenhuma operação realizada ainda.{c.RESET}")
    else:
        for reg in historico[-15:]:
            cor = c.VERDE if reg.resultado >= 0 else c.VERMELHO
            print(
                f"  {c.CINZA}{reg.timestamp}{c.RESET}  "
                f"{c.BRANCO}{reg.expressao}{c.RESET} = "
                f"{cor}{c.BOLD}{formatar_numero(reg.resultado)}{c.RESET}"
            )

    print(f"  {c.CINZA}{'─' * 44}{c.RESET}")
    print(f"  {c.DIM}Total: {len(historico)} operação(ões){c.RESET}\n")


def exibir_resultado(expressao: str, resultado: float) -> None:
    """Exibe o resultado formatado."""
    c = Cor
    print(f"\n  {c.VERDE}{c.BOLD}✅  {expressao} = {formatar_numero(resultado)}{c.RESET}\n")


def exibir_erro(msg: str) -> None:
    """Exibe uma mensagem de erro."""
    print(f"\n  {Cor.VERMELHO}{Cor.BOLD}❌  {msg}{Cor.RESET}\n")


def exibir_aviso(msg: str) -> None:
    """Exibe um aviso."""
    print(f"  {Cor.AMARELO}⚠  {msg}{Cor.RESET}")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Entrada de dados
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def ler_numero(prompt: str) -> float:
    """Lê um número do usuário com validação e suporte a constantes."""
    while True:
        try:
            raw = input(f"  {Cor.CINZA}{prompt}{Cor.RESET} {Cor.BRANCO}").strip().lower()
            print(Cor.RESET, end="")

            if raw in ("pi", "π"):
                return PI
            if raw in ("e", "euler"):
                return EULER

            return float(raw)
        except ValueError:
            exibir_aviso("Digite um número válido (ou 'pi' / 'e').")


def ler_escolha(prompt: str = "→ Escolha:") -> str:
    """Lê a escolha do menu."""
    result = input(f"\n{Cor.LARANJA}{prompt}{Cor.RESET} {Cor.BRANCO}").strip()
    print(Cor.RESET, end="")
    return result


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Lógica principal
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def executar_basica(escolha: str, historico: list[Registro]) -> None:
    """Executa uma operação básica."""
    nome, simbolo, func = OPERACOES_BASICAS[escolha]

    try:
        if escolha == "6":  # raiz quadrada — 1 argumento
            a = ler_numero("Número:")
            resultado = func(a)
            expressao = f"√{formatar_numero(a)}"

        elif escolha == "7":  # porcentagem
            a = ler_numero("Valor:")
            b = ler_numero("Porcentagem:")
            resultado = func(a, b)
            expressao = f"{formatar_numero(b)}% de {formatar_numero(a)}"

        else:  # operações com 2 argumentos
            a = ler_numero("1º número:")
            b = ler_numero("2º número:")
            resultado = func(a, b)
            expressao = f"{formatar_numero(a)} {simbolo} {formatar_numero(b)}"

        exibir_resultado(expressao, resultado)
        historico.append(Registro(expressao=expressao, resultado=resultado))

    except CalculadoraErro as e:
        exibir_erro(str(e))


def executar_cientifica(historico: list[Registro]) -> None:
    """Executa o submenu científico."""
    while True:
        exibir_submenu_cientifico()
        escolha = ler_escolha("  → Função:")

        if escolha == "0":
            break

        if escolha not in OPERACOES_CIENTIFICAS:
            exibir_aviso("Opção inválida.")
            continue

        nome, simbolo, func = OPERACOES_CIENTIFICAS[escolha]

        try:
            if escolha in ("1", "2", "3"):  # trigonométricas
                a = ler_numero("Ângulo (graus):")
                resultado = func(a)
                expressao = f"{simbolo}({formatar_numero(a)}°)"
            elif escolha == "6":  # fatorial
                a = ler_numero("Número:")
                resultado = func(a)
                expressao = f"{formatar_numero(a)}!"
            else:  # log, ln
                a = ler_numero("Número:")
                resultado = func(a)
                expressao = f"{simbolo}({formatar_numero(a)})"

            # Arredondar valores muito próximos de inteiros
            if abs(resultado - round(resultado)) < 1e-10:
                resultado = round(resultado)

            exibir_resultado(expressao, resultado)
            historico.append(Registro(expressao=expressao, resultado=resultado))

        except CalculadoraErro as e:
            exibir_erro(str(e))


def executar() -> None:
    """Loop principal da calculadora."""
    historico: list[Registro] = []

    print(f"\n{Cor.DIM}  Dica: digite 'pi' ou 'e' como valores numéricos.{Cor.RESET}")

    while True:
        exibir_menu()

        if historico:
            ultimo = historico[-1]
            print(
                f"  {Cor.DIM}Último: {ultimo.expressao} = "
                f"{Cor.VERDE}{formatar_numero(ultimo.resultado)}{Cor.RESET}"
            )

        escolha = ler_escolha()

        if escolha == "0":
            print(f"\n  {Cor.LARANJA}Até mais! 👋{Cor.RESET}\n")
            break

        elif escolha == "9":
            exibir_historico(historico)
            input(f"  {Cor.DIM}Pressione Enter para voltar...{Cor.RESET}")

        elif escolha == "8":
            executar_cientifica(historico)

        elif escolha in OPERACOES_BASICAS:
            executar_basica(escolha, historico)

        else:
            exibir_aviso("Opção inválida.")

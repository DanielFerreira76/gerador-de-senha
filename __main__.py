from rich import print
from rich.panel import Panel
from rich.align import Align
from util import *

def main():
    print("[bold bright_blue]────────────────────────── [bold bright_green]GERADOR DE SENHAS[/] ──────────────────────────[/]")
    tam = selectnum('Tamanho da senha: [entre 6 e 50] ', 6, 50)
    opcli = selectnum('Incluir letras minúsculas? [0 = não / 1 = sim] ')
    opcla = selectnum('Incluir letras maiúsculas? [0 = não / 1 = sim] ')
    opcn = selectnum('Incluir números? [0 = não / 1 = sim] ')
    opce = selectnum('Incluir caracteres especiais? [0 = não / 1 = sim] ')

    while True:
        if opcli == 0 and opcla == 0 and opcn == 0 and opce == 0:
            print('[bold red]Não é possível gerar essa senha[/]')
        else:
            print(Panel(Align.center(f'[bright_green]{gerar(tam, opcli, opcla, opcn, opce)}[/]'), title='[bright_yellow]Senha Gerada[/]', width=70, border_style='bright_blue'))

        rep = selectnum('Quer gerar outra senha? [0 = não / 1 = sim] ')
        if rep == 0:
            break

        m = selectnum('Quer mudar alguma preferência? [0 = não / 1 = sim] ')
        if m == 1:
            while True:
                opcm = selectnum('''Qual preferência quer mudar?
[ 1 ] Tamanho
[ 2 ] Incluir Letras Minúsculas
[ 3 ] Incluir Letras Maiúsculas
[ 4 ] Incluir Números
[ 5 ] Incluir Caracteres especiais
[ 6 ] Cancelar Mudança
Sua opção: ''', 1, 6)
                if opcm == 1:
                    tam = selectnum('Tamanho da senha: [entre 6 e 50] ', 6, 50)
                elif opcm == 2:
                    opcli = selectnum('Incluir letras minúsculas? [0 = não / 1 = sim] ')
                elif opcm == 3:
                    opcla = selectnum('Incluir letras maiúsculas? [0 = não / 1 = sim] ')
                elif opcm == 4:
                    opcn = selectnum('Incluir números? [0 = não / 1 = sim] ')
                elif opcm == 5:
                    opce = selectnum('Incluir caracteres especiais? [0 = não / 1 = sim] ')
                elif opcm == 6:
                    break

                c = selectnum('Quer alterar mais alguma preferência? [0 = não / 1 = sim] ')
                if c == 0:
                    break

    print('[bold bright_red]─[/]' * 70)
    print('[bold bright_red]Programa encerrado![/]'.center(92))
    print('[bold bright_red]─[/]' * 70)


if __name__ == "__main__":
    main()

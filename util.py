from random import choice
from rich import print


def gerar(tamanho, letrasmi, letrasma, numeros, especiais) -> str:
    alfami = 'abcdefghijklmnopqrstuvwxyz'
    alfama = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    num = '1234567890'
    especial = '@#$%&*'
    caracteres = ''
    ok = False
    if letrasmi == 1:
        caracteres += alfami
    if letrasma == 1:
        caracteres += alfama
    if numeros == 1:
        caracteres += num
    if especiais == 1:
        caracteres += especial

    while not ok:
        senha = ''
        for _ in range(tamanho):
                senha += choice(caracteres)
        if letrasmi == 1:
            okli = any(b in senha for b in alfami)
        else:
            okli = True
        if letrasma == 1:
            okla = any(b in senha for b in alfama)
        else:
            okla = True
        if numeros == 1:
            okn = any(b in senha for b in num)
        else:
            okn = True
        if especiais == 1:
            oke = any(b in senha for b in especial)
        else:
            oke = True
        ok = okli and okla and okn and oke
        
    return senha


def selectnum(txt, minimo=0, maximo=1) -> int:
    while True:
        try:
            resp = int(input(txt))
            while not minimo <= resp <= maximo:
                print('[bold red]Opção inválida, tente novamente![/]')
                resp = int(input(txt))
            break
        except ValueError:
                print('[bold red]Opção inválida, tente novamente![/]')
    return resp

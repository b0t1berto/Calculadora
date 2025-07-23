from funções import *

cabecalho('CALCULADORA')
while True:
    try:
        print('[1] SOMA', end='                      ')
        print('[2] SUBTRAÇÃO')
        print('[3] MULTIPLICAÇÃO', end='             ')
        print('[4] DIVISÃO')
        print('[5] RESTO DA DIVISÃO', end='          ')
        print('[6] POTÊNCIA')
        print('[7] RAIZ QUADRADA', end='             ')
        print('[8] RAIZ CÚBICA')
        print('[9] LOGARITMO BASE 10', end='         ')
        print('[10] FATORIAL')
        print(linha())
        oper = int(input('Qual operação você deseja fazer? [0 PRA PARAR]: '))
        if oper == 0:
            break
        if oper > 14 or oper < 0:
            raise ValueError

        if oper == 1:
            try:
                print(linha())
                a = float(input('Primeiro número: '))
                b = float(input('Segundo número: '))
                print(linha())
                result = soma(a, b)
                if result.is_integer():
                    result = int(result)
                print(f'O resultado é {result}.')
            except ValueError:
                print('\033[31mERRO!! Digite um valor válido.\033[m')
                print(linha())
            break

        if oper == 2:
            try:
                print(linha())
                a = float(input('Primeiro número: '))
                b = float(input('Segundo número: '))
                print(linha())
                result = subtr(a, b)
                if result.is_integer():
                    result = int(result)
                print(f'O resultado é {result}.')
            except ValueError:
                print('\033[31mERRO!! Digite um valor válido.\033[m')
                print(linha())
            break

        if oper == 3:
            try:
                print(linha())
                a = float(input('Primeiro número: '))
                b = float(input('Segundo número: '))
                print(linha())
                result = mult(a, b)
                if result.is_integer():
                    result = int(result)
                print(f'O resultado é {result}.')
            except ValueError:
                print('\033[31mERRO!! Digite um valor válido.\033[m')
                print(linha())
            break

        if oper == 4:
            try:
                print(linha())
                a = float(input('Primeiro número: '))
                b = float(input('Segundo número: '))
                print(linha())
                result = div(a, b)
                if result.is_integer():
                    result = int(result)
                print(f'O resultado é {result}.')
            except ValueError:
                print('\033[31mERRO!! Digite um valor válido.\033[m')
                print(linha())
            except ZeroDivisionError:
                print('\033[31mERRO!! Não é possível dividir por 0.\033[m')
                print(linha())
            break

        if oper == 5:
            try:
                print(linha())
                a = float(input('Primeiro número: '))
                b = float(input('Segundo número: '))
                print(linha())
                result = resto(a, b)
                if result.is_integer():
                    result = int(result)
                print(f'O resto é {result}.')
            except ValueError:
                print('\033[31mERRO!! Digite um valor válido.\033[m')
                print(linha())
            break

        if oper == 6:
            try:
                print(linha())
                b = float(input('Base: '))
                e = float(input('Expoente: '))
                print(linha())
                result = pot(b, e)
                if result.is_integer():
                    result = int(result)
                print(f'O resultado é {result}.')
            except ValueError:
                print('\033[31mERRO!! Digite um valor válido.\033[m')
                print(linha())
            break

        if oper == 7:
            try:
                print(linha())
                a = float(input('Raíz quadrada de: '))
                print(linha())
                result = raiz(a)
                if result.is_integer():
                    result = int(result)
                print(f'A raiz é {result}.')
            except ValueError:
                print(f'\033[31mERRO!! Não é possível calcular a raiz quadrada desse número.\033[m')
                print(linha())
            break

        if oper == 8:
            try:
                print(linha())
                a = float(input('Raíz cúbica de: '))
                print(linha())
                result = raizCub(a)
                if result.is_integer():
                    result = int(result)
                print(f'A raíz é {result}.')
            except (ValueError, AttributeError):
                print('\033[31mERRO!! Não é possível calcular a raíz cúbica desse número.\033[m')
                print(linha())
            break

        if oper == 9:
            try:
                print(linha())
                a = float(input('Log de: '))
                print(linha())
                result = log(a)
                if a.is_integer():
                    a = int(a)
                if result.is_integer():
                    result = int(result)
                print(f'O log de {a} é {result}.')
            except (ValueError, AttributeError):
                print('\033[31mERRO!! Não é possível calcular o logaritmo desse número.\033[m')
                print(linha())
            break

        if oper == 10:
            try:
                print(linha())
                a = int(input('Fatorial de: '))
                print(linha())
                result = fat(a)
                print(f'O resultado é {result}.')
            except (ValueError, AttributeError):
                print('\033[31mERRO!! Não é possível calcular o fatorial desse número.\033[m')
                print(linha())
            break

    finally:
        break
        
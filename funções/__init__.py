import math
from math import sqrt

def linha():
    return '=' * 42


def cabecalho(txt):
    """
    -> Função que cria um título
    :param txt: Texto do título
    :return: Título
    Função criada por Humberto Nascimento
    """
    print(linha())
    print(txt.center(42))
    print(linha())


def soma(a, b):
    """
    -> Função que soma dois números
    :param a: Primeiro número
    :param b: Segundo número
    :return: Soma
    Função criada por Humberto Nascimento
    """
    return a + b


def subtr(a, b):
    """
    -> Função que subtrai um número do outro
    :param a: Primeiro número
    :param b: Segundo número
    :return: Resultado da subtração
    Função criada por Humberto Nascimento
    """
    return a - b


def mult(a, b):
    """
    -> Função que multiplica dois números
    :param a: Primeiro número
    :param b: Segundo número
    :return: Resultado da multiplicação
    Função criada por Humberto Nascimento
    """
    return a * b


def div(a, b):
    """
    -> Função que realiza uma divisão entre dois números
    :param a: Primeiro número
    :param b: Segundo número
    :return: Resultado da divisão
    Função criada por Humberto NAscimento
    """
    return a / b


def resto(a, b):
    """
    -> Função que mostra o resto de uma divisão
    :param a: Primeiro número
    :param b: Segundo número
    :return: Resto da divisão
    Função criada por Humberto Nascimento
    """
    return a % b


def pot(b, e):
    """
    -> Função que calcula o exponencial de um número
    :param b: Base
    :param e: Expoente
    :return: b elevado a e
    Função criada por Humberto Nascimento
    """
    return b ** e


def raiz(a):
    """
    -> Função que calcula a raiz quadrada de um número
    :param a: Radicando
    :return: Resultado da radiciação
    Função criada por Humberto Nascimento
    """
    return sqrt(a)


def raizCub(a):
    """
    -> Função que calcula a raiz cúbica de um número
    :param a: Radicando
    :return: Resultado da radiciação
    Função criada por Humberto Nascimento
    """
    return a ** (1/3)


def log(a):
    """
    -> Calcula o logaritmo de um número
    :param a: Logaritmando
    :return: log de a
    Função criada por Humberto Nascimento
    """
    return math.log10(a)


def fat(a):
    """
    -> Função que calcula o fatorial de um número
    :param a: Número a ser fatorado
    :return: Fatorial de a
    Função criada por Humberto Nascimento
    """
    return math.factorial(a)

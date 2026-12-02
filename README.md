# Calculadora

Uma calculadora simples de linha de comando escrita em Python, com operações matemáticas básicas e avançadas. O projeto está todo em português.

## Funcionalidades

A calculadora suporta as seguintes operações:

| Opção | Operação | Descrição |
|-------|----------|-----------|
| 1 | Soma | Soma de dois números |
| 2 | Subtração | Subtrai um número do outro |
| 3 | Multiplicação | Multiplica dois números |
| 4 | Divisão | Divide um número por outro |
| 5 | Resto da divisão | Mostra o resto da divisão entre dois números |
| 6 | Potência | Calcula a base elevada a um expoente |
| 7 | Raiz quadrada | Calcula a raiz quadrada de um número |
| 8 | Raiz cúbica | Calcula a raiz cúbica de um número |
| 9 | Logaritmo base 10 | Calcula o logaritmo base 10 de um número |
| 10 | Fatorial | Calcula o fatorial de um número inteiro |
| 0 | Sair | Encerra o programa |

## Estrutura do projeto

```
Calculadora/
├── calc.py          # Programa principal (menu e interface)
└── funções/
    └── __init__.py  # Módulo com todas as funções matemáticas
```

- `calc.py`: exibe o menu de opções, lê a escolha do usuário, solicita os valores de entrada e mostra o resultado.
- `funções/__init__.py`: contém as funções `linha`, `cabecalho` e as operações matemáticas (`soma`, `subtr`, `mult`, `div`, `resto`, `pot`, `raiz`, `raizCub`, `log`, `fat`).

## Como executar

Certifique-se de ter o Python 3 instalado. Então, na pasta `Calculadora`, execute:

```bash
python calc.py
```

Ou:

```bash
python3 calc.py
```

### Exemplo de uso

```
============================================
          CALCULADORA
============================================
[1] SOMA                      [2] SUBTRAÇÃO
[3] MULTIPLICAÇÃO             [4] DIVISÃO
[5] RESTO DA DIVISÃO          [6] POTÊNCIA
[7] RAIZ QUADRADA             [8] RAIZ CÚBICA
[9] LOGARITMO BASE 10         [10] FATORIAL
============================================
Qual operação você deseja fazer? [0 PRA PARAR]: 1
============================================
Primeiro número: 10
Segundo número: 5
============================================
O resultado é 15.
```

## Requisitos

- Python 3.x
- Biblioteca padrão (`math`) — nenhuma instalação extra é necessária.

## Autor

Criado por Humberto Nascimento.

## Licença

Este projeto está sob a licença MIT.
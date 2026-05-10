# Problema da Mochila Multidimensional (MKP)

Solução exata via Programação Linear Inteira para o Problema da Mochila 0-1 Multidimensional,
baseada na instância real de Weingartner & Ness (1967).

## Descrição

Seleciona um conjunto de projetos que maximiza o retorno total,
respeitando os limites de capital e mão de obra disponíveis.

Cada projeto pode ser:
- **selecionado** (1) ou
- **descartado** (0)

## Instância

| Parâmetro | Valor |
|---|---|
| Número de projetos | 28 |
| Capital disponível (B) | 500 |
| Mão de obra disponível (L) | 600 |

## Estrutura do projeto

```
Mochila/
├── mochila.py        # código principal
├── instancias.py     # dados do problema
├── requirements.txt  # dependências
└── README.md         # documentação
```

## Como instalar

```bash
pip install -r requirements.txt
```

## Como rodar

```bash
python mochila.py
```

## Exemplo de saída

```
Status  : Optimal
Retorno : 140895
Projetos: [2, 3, 5, 7, 8, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26]
Capital : 455/500  |  Mão de obra: 598/600
```

## Referências

- Weingartner, H.M. & Ness, D.N. (1967). *Methods for the Solution of the Multidimensional 0/1 Knapsack Problem*
- Mitchell, S., OSullivan, M., & Dunning, I. (2011). *PuLP: A Linear Programming Toolkit for Python*

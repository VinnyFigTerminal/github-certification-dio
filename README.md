# Algoritmos em Python · Desafio DIO

Seis exercícios de programação em um menu de terminal. As soluções foram desenvolvidas a partir dos enunciados do projeto [Resolvendo Códigos em Python com o GitHub Copilot](https://github.com/alinealien/resolvendo-codigos-py-copilot), de Aline Alien.

## Como executar

Com Python 3.10 ou superior instalado, baixe o repositório, abra o terminal na pasta do projeto e execute o comando abaixo. O programa usa apenas a biblioteca padrão.

```bash
python algoritmos.py
```

No Windows, se o comando usual for `py`, use `py algoritmos.py`. Digite o número do exercício, responda às perguntas e escolha **0** para sair.

| Opção | Exercício | Exemplo de entrada | Resultado |
| --- | --- | --- | --- |
| 1 | Concatenar textos | `DIO` e `2026` | `DIO2026` |
| 2 | Repetir texto | `Oi` e `3` | `OiOiOi` |
| 3 | Calcular com +, −, × ou ÷ | `7`, `/`, `2` | `3.5` |
| 4 | Verificar paridade | `-3` | ímpar |
| 5 | Calcular a média de três notas | `7,5`, `8`, `8,5` | `8,00` |
| 6 | Reconhecer palíndromos | `Ame a ema!` | Sim |

Para a calculadora, use os símbolos `+`, `-`, `*` e `/`. Valores decimais aceitam ponto ou vírgula.

## Decisões técnicas

O arquivo [algoritmos.py](algoritmos.py) separa os cálculos da leitura do teclado. Isso permite importar uma função em outro programa e testar cada solução isoladamente.

- **Texto.** A concatenação mantém espaços e zeros à esquerda. Repetir zero vezes produz uma string vazia. Quantidades negativas geram uma mensagem de erro.
- **Calculadora.** Uma tabela associa cada símbolo a uma função do módulo `operator`. Só a operação escolhida é executada. Assim, somar zero continua válido, mesmo que dividir por zero seja inválido.
- **Paridade e média.** O resto da divisão por dois identifica pares, inclusive zero e números negativos. A média usa três notas e só recebe formatação de duas casas na exibição.
- **Palíndromos.** A comparação direta falha em frases com acentos e pontuação. A função uniformiza maiúsculas e minúsculas, decompõe acentos e mantém letras e números. Depois compara a sequência com sua inversão. Uma entrada como `!!!` é rejeitada porque não contém texto comparável.

## Desenvolvimento com IA

O material da instrutora permite usar outro assistente de IA quando o GitHub Copilot está indisponível. Essa alternativa foi usada para desenvolver as funções e propor casos de teste. O GitHub Copilot não foi executado nesta implementação.

Uma decisão de revisão foi testar os dois usos do zero na calculadora. Verificar apenas a divisão poderia deixar passar uma implementação que calcula todas as operações antes de selecionar uma delas. O teste de soma com zero cobre esse erro.

## Como verificar

```bash
python -m unittest -v
```

A suíte [test_algoritmos.py](test_algoritmos.py) contém dez testes. Além das funções, simula o teclado para conferir as seis opções e a recuperação após uma entrada inválida. Em uma execução local com Python 3.13.15, os dez testes passaram.

Para experimentar manualmente, escolha **4**, digite `abc` e observe a mensagem. Escolha **4** novamente e digite `2`. O programa deve responder **par** sem precisar ser reiniciado.

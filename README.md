# Jogo da Forca

Jogo da forca no terminal, em Python puro, com modo solo e modo dupla.

## O que faz
- **Solo:** sorteia uma palavra com dica; você chuta letras ou a palavra inteira.
- **Dupla:** o jogador 1 digita a palavra secreta escondida (sem aparecer na tela) e o jogador 2 tenta adivinhar.
- Desenha o boneco em ASCII a cada erro (até 6 erros).
- Ignora acentos e maiúsculas na comparação (`unicodedata`).
- Guarda o placar em um arquivo JSON local, que não vai para o repositório.

## Tecnologias
Python 3 (biblioteca padrão: `json`, `random`, `getpass`, `unicodedata`).

## Como rodar
```
python forca.py
```

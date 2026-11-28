# Caça Dados

Projeto final da disciplina de Introdução a Algoritmos/Programação, desenvolvido com Python e Pygame.

## Integrantes do grupo

- Guilherme Miranda Nascimento

## Estrutura do projeto

- `main.py`: ponto de entrada da aplicação.
- `src/`: código-fonte principal do jogo (loop, regras, sprites e dados).
- `assets/`: imagens, fontes e sons.
- `data/`: arquivos persistentes (recorde/ranking).
- `tests/`: testes unitários com `pytest`.
- `docs/`: documentação do projeto, incluindo proposta inicial.

## Descrição do jogo

O jogador controla um robô usando as setas do teclado.
Existem itens espalhados pela tela.
"Dados confiáveis" dão pontos.
"Dados falsos" fazem o jogador perder pontos.
"Dados pessoais" representam um risco e devem ser evitados.
Ao alcançar uma pontuação mínima, o jogador vence.
Se o tempo acabar ou as vidas chegarem a zero, perde.

## Objetivo do jogador

O objetivo é coletar "Dados confiáveis" antes do tempo acabar, evitar "Dados falsos" e "Dados pessoais" para não perder vidas.

## Regras do jogo

- O jogador controla um robô utilizando as setas do teclado.
- Cada dado confiável coletado acrescenta 10 pontos à pontuação.
- Cada dado falso coletado retira 5 pontos.
- Coletar dados pessoais faz o jogador perder uma vida.
- O jogador começa com 3 vidas e tem 120 segundos para completar o objetivo.

## Controles

- Seta para cima: mover para cima
- Seta para baixo: mover para baixo
- Seta para esquerda: mover para esquerda
- Seta para direita: mover para direita
- ESC: sair do jogo

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone LINK_DO_REPOSITORIO
cd NOME_DA_PASTA
pip install -r requirements.txt
python main.py
```

## Como executar os testes

```bash
python -m pytest
```

## Checklist mínimo para entrega

- Preencher este README com nome final, descrição real, regras e controles do jogo.
- Atualizar `docs/proposta.MD` com a proposta do grupo.
- Garantir que o jogo executa com `python main.py`.
- Garantir que os testes passam com `pytest`.

## Observações para os alunos

- Mantenham o código organizado em módulos pequenos e com responsabilidade clara.
- Comentem partes importantes da lógica, principalmente regras do jogo.
- Registrem decisões técnicas no README do grupo ao longo do desenvolvimento.

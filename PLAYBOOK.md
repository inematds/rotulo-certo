# Playbook: da pasta vazia à rotina da semana

**🇧🇷 Português · [Guia](https://inematds.github.io/rotulo-certo/guia/) · [README](README.md)**

## 1. A pasta

```
rotulo-certo/
  kit/        PEDIDO.md · CHECKLIST.md (e .en/.es) · posts.csv · confere.py
  exemplos/   posts-antes.csv · posts-depois.csv
  testes/     test_confere.py
```

```bash
git clone https://github.com/inematds/rotulo-certo.git
cd rotulo-certo
python3 -m unittest discover -s testes      # termina em OK
cp kit/posts.csv meus-posts.csv
```

## 2. Liste os posts da semana

Cole o texto de [kit/PEDIDO.md](kit/PEDIDO.md) na sua IA e responda às perguntas. Ou abra `meus-posts.csv` numa planilha e escreva uma linha por post:

```
post;formato;ia_fez;parece_real;rotulo
Paciente sorrindo que não existe;imagem;tudo;sim;não
```

Um vídeo com cena real e voz de IA pede duas linhas: uma de `video`, outra de `voz`.

## 3. Rode o conferidor

```bash
python3 kit/confere.py meus-posts.csv
```

| Resposta | O que fazer |
|---|---|
| PONHA O RÓTULO | ligar a opção de rótulo de IA no aplicativo |
| PEÇA OUTRA OPINIÃO | mostrar a alguém sem contar que é IA |
| FALTA PREENCHER | completar a coluna indicada |
| TUDO CERTO | publicar |
| NÃO PRECISA | publicar |

## 4. Publique e olhe

No Instagram do celular, a opção “Adicionar rótulo de IA” fica na última tela, onde você escreve a legenda, antes de Compartilhar. No Story, abra as opções e procure “Rótulo de IA”. O nome e o lugar podem mudar. Não achou? Procure “rótulo de IA” na ajuda do aplicativo. Depois, abra o post e veja se o aviso aparece.

## 5. O que já está no ar

Faça a mesma lista com os posts antigos. É de IA e parece real: declare. A foto é sua e foi marcada por engano: peça a revisão.

## 6. Repita toda semana

Guarde a tabela. Uma vez por mês, leia de novo a [nota da Meta](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/) (em inglês): se a regra mudou, mude a função `avalia` em `kit/confere.py` e os testes.

## 7. Agendar (opcional)

O conferidor pode barrar a publicação num script seu: `python3 kit/confere.py meus-posts.csv || exit 1`. Pôr o rótulo continua com uma pessoa.

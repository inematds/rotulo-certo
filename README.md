# Rótulo Certo

[![Rótulo Certo](guia/assets/banner.jpg)](https://inematds.github.io/rotulo-certo/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O Instagram pode parar de recomendar a imagem de IA que parece real quando ela não traz o aviso. O Rótulo Certo é um kit grátis para quem divulga empresa, escritório ou o próprio nome e usa IA nos posts. Ele faz três perguntas sobre cada post e mostra quais precisam do rótulo de IA antes de publicar. Você precisa só da IA de conversa que já usa. O kit não olha a imagem nem promete alcance: quem diz se ela parece real é você.

## 📖 Guia de uso

Guia completo, com as 3 dúvidas e exemplos: **https://inematds.github.io/rotulo-certo/guia/**

🎬 Vídeo: [O Instagram pode parar de recomendar seu post feito com IA sem aviso](https://youtube.com/shorts/x-xPXK5sxX0) (2 min 29 s)

## Peça para a sua IA

Copie o texto de [kit/PEDIDO.md](kit/PEDIDO.md) e cole na IA que você já usa. Ela pergunta sobre um post por vez.

## Quanto custa

O guia e o kit são grátis, e o kit não cobra por uso. A conversa com a IA conta no limite do plano que você já tem; confira o preço no site oficial dela. O conferidor roda no seu computador, sem internet e sem IA.

## O que vem no kit

Este kit serve para você saber, antes de publicar, se o post feito com IA precisa de rótulo. Para isso, você recebe:

- **[Pedido pronto](kit/PEDIDO.md)**: faz a IA perguntar sobre cada post e montar a tabela.
- **[Lista de conferência](kit/CHECKLIST.md)**: sete itens para olhar antes de publicar, sem instalar nada.
- **[Tabela de posts](kit/posts.csv)**: guarda o que a IA fez, se parece real e se há rótulo.
- **[Conferidor](kit/confere.py)**: lê a tabela e aponta os posts a resolver.
- **[Exemplos](exemplos/)**: seis posts inventados, dois a resolver, e a versão arrumada.
- **[Playbook](PLAYBOOK.md)**: da pasta vazia à rotina da semana.
- **[Testes](testes/test_confere.py)**: 14 testes do conferidor.

---

## O processo, do início ao fim

1. 🧠 **Começar pelo que é seu.** A história e a opinião vêm da pessoa; a IA fica no acabamento.
2. 🤖 **Listar os posts.** A IA segue o [pedido](kit/PEDIDO.md), pergunta e monta `meus-posts.csv`.
3. 🧠 **Dizer se parece real.** Uma pessoa responde; na dúvida, mostra a outra.
4. ⚙️ **Conferir.** `python3 kit/confere.py meus-posts.csv`
5. 🧠 **Pôr o rótulo no aplicativo** e só então publicar.

## Instalação técnica

Precisa de Python 3 (testado em Linux, 30/12/2026). Não há dependências.

```bash
git clone https://github.com/inematds/rotulo-certo.git
cd rotulo-certo
python3 -m unittest discover -s testes

# exemplo com dois posts a resolver (sai com código 1)
python3 kit/confere.py exemplos/posts-antes.csv

# os mesmos posts, arrumados (sai com código 0)
python3 kit/confere.py exemplos/posts-depois.csv

# os seus
cp kit/posts.csv meus-posts.csv
```

| Coluna | O que pôr |
|---|---|
| `post` | um nome para você reconhecer |
| `formato` | `imagem`, `video`, `voz` ou `texto` |
| `ia_fez` | `tudo`, `muito` (uma parte importante), `pouco` (ajuste pequeno) ou `nada` |
| `parece_real` | `sim`, `não` ou `não sei` |
| `rotulo` | `sim` ou `não` |

| Resposta | O que quer dizer |
|---|---|
| `PONHA O RÓTULO` | parece real, a IA fez e falta o aviso |
| `PEÇA OUTRA OPINIÃO` | você não sabe se parece real |
| `FALTA PREENCHER` | uma coluna está vazia ou com outro valor |
| `TUDO CERTO` | o rótulo já está lá |
| `NÃO PRECISA` | texto, ajuste pequeno, sem IA ou não parece real |

Código de saída: `0` nada a resolver, `1` há post a resolver, `2` não deu para ler a lista.

**Limites.** O conferidor aplica a regra às suas respostas. Ele não olha a imagem, não descobre se ela é de IA e não entra na rede social.

## De onde vem a regra

- [Nota da Meta, atualizada em 2/12/2026](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/): conteúdo de IA realista sem rótulo, no Instagram e no Facebook, deixa de ser elegível para recomendação; dá para declarar o uso de IA ou pedir revisão.
- [Copenhagen Business School](https://www.cbs.dk/en/articles/ai-labels-reduce-social-media-engagement): o aviso reduz a reação, e reduz bem menos quando a IA só melhora o que uma pessoa fez.
- [Estudo dos anúncios, Marketing Science](https://www.eurekalert.org/news-releases/1141025): imagem de IA contra a de um designer, numa empresa só.

As páginas estão em inglês e foram conferidas em 30/12/2026. A regra pode mudar.

## Mais no INEMA.CLUB

Conteúdo aberto e gratuito em [inema.club](https://inema.club).

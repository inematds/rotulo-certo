# Rótulo Certo

[![Rótulo Certo](guia/assets/banner-en.jpg)](https://inematds.github.io/rotulo-certo/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Instagram may stop recommending an AI image that looks real when it doesn't carry a notice. Rótulo Certo is a free kit for anyone who promotes a business, an office, or their own name and uses AI in their posts. It asks three questions about each post and shows which ones need the AI label before you publish. All you need is the AI chat tool you already use. The kit doesn't look at the image or promise reach: you're the one who says whether it looks real.

## 📖 User guide

Full guide, with the 3 common questions and examples: **https://inematds.github.io/rotulo-certo/guia/en/**

🎬 Video (in Portuguese): [O Instagram pode parar de recomendar seu post feito com IA sem aviso](https://youtube.com/shorts/x-xPXK5sxX0) (2 min 29 s)

## Ask your AI

Copy the text from [kit/PEDIDO.en.md](kit/PEDIDO.en.md) and paste it into the AI you already use. It asks about one post at a time.

## How much it costs

The guide and the kit are free, and the kit doesn't charge per use. Your chat with the AI counts toward the limit of the plan you already have; check the price on its official website. The checker runs on your computer, with no internet and no AI.

## What's in the kit

This kit helps you find out, before publishing, whether a post made with AI needs a label. For that, you get:

- **[Ready-made prompt](kit/PEDIDO.en.md)**: has the AI ask about each post and build the table.
- **[Checklist](kit/CHECKLIST.en.md)**: seven items to look at before publishing, with nothing to install.
- **[Post table](kit/posts.csv)**: records what the AI did, whether it looks real, and whether there's a label.
- **[Checker](kit/confere.py)**: reads the table and points out the posts you need to fix.
- **[Examples](exemplos/posts-antes.en.csv)**: six made-up posts, two that need fixing, and the [fixed version](exemplos/posts-depois.en.csv).
- **[Playbook](PLAYBOOK.en.md)**: from an empty folder to a weekly routine.
- **[Tests](testes/test_confere.py)**: 14 tests for the checker.

---

## The process, from start to finish

1. 🧠 **Start with what's yours.** The story and the opinion come from the person; the AI only does the finishing touches.
2. 🤖 **List the posts.** The AI follows the [prompt](kit/PEDIDO.en.md), asks questions, and builds `meus-posts.csv`.
3. 🧠 **Say whether it looks real.** A person answers; if in doubt, they show it to someone else.
4. ⚙️ **Check.** `python3 kit/confere.py meus-posts.csv`
5. 🧠 **Add the label in the app** and only then publish.

## Technical setup

You need Python 3 (tested on Linux, December 30, 2026). There are no dependencies.

```bash
git clone https://github.com/inematds/rotulo-certo.git
cd rotulo-certo
python3 -m unittest discover -s testes

# example with two posts to fix (exits with code 1)
python3 kit/confere.py exemplos/posts-antes.en.csv

# the same posts, fixed (exits with code 0)
python3 kit/confere.py exemplos/posts-depois.en.csv

# your own
cp kit/posts.csv meus-posts.csv
```

| Column | What to enter |
|---|---|
| `post` | a name you'll recognize |
| `formato` | `imagem` (image), `video` (video), `voz` (voice), or `texto` (text) |
| `ia_fez` | `tudo` (everything), `muito` (a lot: an important part), `pouco` (a little: a small adjustment), or `nada` (nothing) |
| `parece_real` | `sim` (yes), `não` (no), or `não sei` (I don't know) |
| `rotulo` | `sim` or `não` |

| Answer | What it means |
|---|---|
| `PONHA O RÓTULO` (add the label) | it looks real, AI made it, and the notice is missing |
| `PEÇA OUTRA OPINIÃO` (get another opinion) | you don't know whether it looks real |
| `FALTA PREENCHER` (still to be filled in) | a column is empty or has a different value |
| `TUDO CERTO` (all good) | the label is already there |
| `NÃO PRECISA` (not needed) | text, a small adjustment, no AI, or it doesn't look real |

Exit code: `0` nothing to fix, `1` there's a post to fix, `2` the list couldn't be read.

**Limits.** The checker applies the rule to your answers. It doesn't look at the image, doesn't find out whether it's AI, and doesn't access the social network.

## Where the rule comes from

- [Meta's note, updated December 2, 2026](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/): realistic AI content without a label, on Instagram and Facebook, is no longer eligible for recommendation; you can disclose the use of AI or request a review.
- [Copenhagen Business School](https://www.cbs.dk/en/articles/ai-labels-reduce-social-media-engagement): the notice reduces reactions, and reduces them much less when AI only improves what a person made.
- [Advertising study, Marketing Science](https://www.eurekalert.org/news-releases/1141025): an AI image compared with a designer's, at a single company.

The pages are in English and were checked on December 30, 2026. The rule may change.

## More at INEMA.CLUB

Free, open content at [inema.club](https://inema.club).

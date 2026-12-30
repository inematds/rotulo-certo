# Playbook: from an empty folder to your weekly routine

**🇺🇸 English · [Guide](https://inematds.github.io/rotulo-certo/guia/en/) · [README](README.en.md)**

## 1. The folder

```
rotulo-certo/
  kit/        PEDIDO.md · CHECKLIST.md (and .en/.es) · posts.csv · confere.py
  exemplos/   posts-antes.csv · posts-depois.csv
  testes/     test_confere.py
```

```bash
git clone https://github.com/inematds/rotulo-certo.git
cd rotulo-certo
python3 -m unittest discover -s testes      # ends with OK
cp kit/posts.csv meus-posts.csv
```

## 2. List this week's posts

Paste the text from [kit/PEDIDO.md](kit/PEDIDO.en.md) into your AI and answer the questions. Or open `meus-posts.csv` in a spreadsheet and write one line per post:

```
post;formato;ia_fez;parece_real;rotulo
Smiling patient who does not exist;imagem;tudo;sim;não
```

The values stay in Portuguese. This example describes a smiling patient who doesn't exist: `imagem` (image), `tudo` (all of it was made by AI), `sim` (yes, it looks real), and `não` (no, it has no label). The other accepted values are `muito` (a lot), `pouco` (a little), `nada` (nothing), and `não sei` (I don't know).

A video with a real scene and an AI voice needs two lines: one for `video`, another for `voz` (voice).

## 3. Run the checker

```bash
python3 kit/confere.py meus-posts.csv
```

| Answer | What to do |
|---|---|
| PONHA O RÓTULO (add the label) | turn on the AI label option in the app |
| PEÇA OUTRA OPINIÃO (get a second opinion) | show it to someone without telling them it's AI |
| FALTA PREENCHER (information missing) | fill in the column it points to |
| TUDO CERTO (all good) | publish |
| NÃO PRECISA (not needed) | publish |

## 4. Publish and check

In the Instagram phone app, the “Add AI label” option is on the last screen, where you write the caption, before you tap Share. For a Story, open the options and look for “AI label”. The name and location may change. Can't find it? Search for “AI label” in the app's help section. Then open the post and check that the notice appears.

## 5. What's already online

Make the same list for your older posts. If it's AI and looks real, disclose it. If the photo is yours and was labeled by mistake, ask for a review.

## 6. Repeat every week

Keep the spreadsheet. Once a month, reread [Meta's announcement](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/): if the rule has changed, update the `avalia` function in `kit/confere.py` and the tests.

## 7. Automate (optional)

The checker can block publishing in a script of your own: `python3 kit/confere.py meus-posts.csv || exit 1`. Adding the label is still a person's job.

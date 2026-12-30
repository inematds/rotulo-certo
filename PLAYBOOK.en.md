# Playbook: from empty folder to weekly routine

**🇺🇸 English · [Guide](https://inematds.github.io/rotulo-certo/guia/en/) · [README](README.en.md)**

## 1. The folder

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

## 2. List the week's posts

Paste the text from [kit/PEDIDO.md](kit/PEDIDO.en.md) into your AI and answer the questions. Or open `meus-posts.csv` in a spreadsheet and write one line per post:

```
post;formato;ia_fez;parece_real;rotulo
Paciente sorrindo que não existe;imagem;tudo;sim;não
```

In this example, `imagem` (image) is the format, `tudo` (all) is how much AI did, `sim` (yes) means it looks real, and `não` (no) is the label column. The other accepted values are `muito` (a lot), `pouco` (a little), `nada` (nothing) and `não sei` (I don't know).

A video with a real scene and an AI voice needs two lines: one for `video`, another for `voz`.

## 3. Run the checker

```bash
python3 kit/confere.py meus-posts.csv
```

| Answer | What to do |
|---|---|
| PONHA O RÓTULO (add the label) | turn on the AI label option in the app |
| PEÇA OUTRA OPINIÃO (get another opinion) | show it to someone without telling them it's AI |
| FALTA PREENCHER (information missing) | fill in the column indicated |
| TUDO CERTO (all good) | publish |
| NÃO PRECISA (no label needed) | publish |

## 4. Publish and check

Add the label before you share. The name and location of the option change over time; search for “AI label” in the app's help section. Then open the post and see whether the notice shows up.

## 5. What's already online

Make the same list with your old posts. If it's made with AI and looks real: disclose it. If the photo is yours and was labeled by mistake: ask for a review.

## 6. Repeat every week

Keep the table. Once a month, reread [Meta's note](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/) (in English): if the rule has changed, change the `avalia` function in `kit/confere.py` and the tests.

## 7. Schedule it (optional)

The checker can block publishing in a script of your own: `python3 kit/confere.py meus-posts.csv || exit 1`. Adding the label is still a person's job.

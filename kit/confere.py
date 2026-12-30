#!/usr/bin/env python3
"""Rótulo Certo: lê a sua lista de posts e diz quais precisam do aviso de IA.

  python3 kit/confere.py posts.csv

Colunas: post;formato;ia_fez;parece_real;rotulo
O programa não olha a imagem nem abre a rede social: ele aplica a regra às respostas que você escreveu.
Saída: 0 = nada a resolver · 1 = há post a resolver · 2 = não deu para ler a lista.
"""
import csv
import io
import sys
import unicodedata
from pathlib import Path

COLUNAS = ("post", "formato", "ia_fez", "parece_real", "rotulo")
VALORES = {
    "formato": ("imagem", "video", "voz", "texto"),
    "ia_fez": ("tudo", "muito", "pouco", "nada"),
    "parece_real": ("sim", "nao", "nao sei"),
    "rotulo": ("sim", "nao"),
}
RESOLVER = ("PONHA O RÓTULO", "PEÇA OUTRA OPINIÃO", "FALTA PREENCHER")


def limpa(texto):
    """Sem acento, sem maiúscula e sem espaço sobrando: 'Não Sei ' vira 'nao sei'."""
    texto = unicodedata.normalize("NFD", (texto or "").strip().lower())
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return " ".join(texto.replace("_", " ").split())


def avalia(linha):
    """Devolve (resposta, porquê) para um post."""
    v = {c: limpa(linha.get(c)) for c in VALORES}

    def falta(*campos):
        ruins = [c for c in campos if v[c] not in VALORES[c]]
        if ruins:
            return "FALTA PREENCHER", "; ".join(f"{c}: use {', '.join(VALORES[c])}" for c in ruins)

    if (r := falta("formato", "ia_fez")):
        return r
    if v["formato"] == "texto":
        return "NÃO PRECISA", "a regra fala de imagem, vídeo e voz; texto fica de fora"
    if v["ia_fez"] == "nada":
        return "NÃO PRECISA", "a IA não fez nada na imagem, no vídeo nem na voz"
    if v["ia_fez"] == "pouco":
        return "NÃO PRECISA", "foi um ajuste pequeno"
    if (r := falta("parece_real", "rotulo")):
        return r
    if v["parece_real"] == "nao":
        return "NÃO PRECISA", "ninguém confunde com algo real"
    if v["rotulo"] == "sim":
        return "TUDO CERTO", "o rótulo já está no post"
    if v["parece_real"] == "nao sei":
        return "PEÇA OUTRA OPINIÃO", "mostre a alguém; se a pessoa ficar em dúvida, ponha o rótulo"
    return "PONHA O RÓTULO", "parece real e a IA criou ou mudou uma parte importante"


def le(caminho):
    dados = Path(caminho).read_bytes()
    try:
        texto = dados.decode("utf-8-sig")
    except UnicodeDecodeError:
        texto = dados.decode("cp1252")   # planilha salva pelo Excel antigo
    primeira = texto.lstrip().splitlines()[0] if texto.strip() else ""
    leitor = csv.DictReader(io.StringIO(texto.lstrip()), delimiter=";" if ";" in primeira else ",")
    leitor.fieldnames = [limpa(c).replace(" ", "_") for c in leitor.fieldnames or []]
    falta = [c for c in COLUNAS if c not in leitor.fieldnames]
    if falta:
        raise ValueError("falta a coluna " + ", ".join(falta))
    linhas = [l for l in leitor if any(isinstance(x, str) and x.strip() for x in l.values())]
    if not linhas:
        raise ValueError("a lista está vazia")
    return linhas


def main(args):
    if len(args) != 1 or args[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 0 if args and args[0] in ("-h", "--help") else 2
    try:
        linhas = le(args[0])
    except (OSError, ValueError, csv.Error) as e:
        print(f"Não deu para ler a lista: {e}")
        return 2
    abertos = 0
    for n, linha in enumerate(linhas, 1):
        resposta, porque = avalia(linha)
        abertos += resposta in RESOLVER
        nome = (linha.get("post") or "").strip() or f"post {n} (sem nome)"
        print(f"{'!!' if resposta in RESOLVER else 'ok'}  {resposta}: {nome}\n      {porque}")
    print(f"\n{len(linhas)} post(s), {abertos} a resolver.")
    print("Quem disse se parece real foi você. O programa não olhou a imagem nem a rede social.")
    return 1 if abertos else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

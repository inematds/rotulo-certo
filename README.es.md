# Rótulo Certo

[![Rótulo Certo](guia/assets/banner-es.jpg)](https://inematds.github.io/rotulo-certo/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Instagram puede dejar de recomendar una imagen de IA que parece real cuando no lleva el aviso. Rótulo Certo es un kit gratis para quienes promocionan una empresa, un despacho o su propio nombre y usan IA en sus publicaciones. Hace tres preguntas sobre cada publicación y muestra cuáles necesitan la etiqueta de IA antes de publicarse. Solo necesitas la IA de chat que ya usas. El kit no mira la imagen ni promete alcance: quien dice si parece real eres tú.

## 📖 Guía de uso

Guía completa, con las 3 dudas y ejemplos: **https://inematds.github.io/rotulo-certo/guia/es/**

🎬 Video (en portugués): [O Instagram pode parar de recomendar seu post feito com IA sem aviso](https://youtube.com/shorts/x-xPXK5sxX0) (2 min 29 s)

## Pídeselo a tu IA

Copia el texto de [kit/PEDIDO.es.md](kit/PEDIDO.es.md) y pégalo en la IA que ya usas. Te preguntará por una publicación a la vez.

## Cuánto cuesta

La guía y el kit son gratis, y el kit no cobra por uso. La conversación con la IA cuenta dentro del límite del plan que ya tienes; revisa el precio en su sitio oficial. El verificador funciona en tu computadora, sin internet y sin IA.

## Qué incluye el kit

Este kit sirve para que sepas, antes de publicar, si la publicación hecha con IA necesita etiqueta. Para eso, recibes:

- **[Solicitud lista](kit/PEDIDO.es.md)**: hace que la IA pregunte por cada publicación y arme la tabla.
- **[Lista de revisión](kit/CHECKLIST.es.md)**: siete puntos para revisar antes de publicar, sin instalar nada.
- **[Tabla de publicaciones](kit/posts.csv)**: guarda qué hizo la IA, si parece real y si hay etiqueta.
- **[Verificador](kit/confere.py)**: lee la tabla y señala las publicaciones por resolver.
- **[Ejemplos](exemplos/)**: seis publicaciones inventadas, dos por resolver, y la versión corregida.
- **[Playbook](PLAYBOOK.es.md)**: de la carpeta vacía a la rutina de la semana.
- **[Pruebas](testes/test_confere.py)**: 14 pruebas del verificador.

---

## El proceso, de principio a fin

1. 🧠 **Empieza por lo que es tuyo.** La historia y la opinión vienen de la persona; la IA se queda en los acabados.
2. 🤖 **Haz la lista de publicaciones.** La IA sigue la [solicitud](kit/PEDIDO.es.md), pregunta y arma `meus-posts.csv`.
3. 🧠 **Di si parece real.** Responde una persona; si hay duda, se lo muestra a otra.
4. ⚙️ **Verifica.** `python3 kit/confere.py meus-posts.csv`
5. 🧠 **Pon la etiqueta en la aplicación** y solo entonces publica.

## Instalación técnica

Necesitas Python 3 (probado en Linux, 30 de diciembre de 2026). No hay dependencias.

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

| Columna | Qué poner |
|---|---|
| `post` | un nombre para que la reconozcas |
| `formato` | `imagem` (imagen), `video`, `voz` (voz) o `texto` (texto) |
| `ia_fez` | `tudo` (todo), `muito` (mucho: una parte importante), `pouco` (poco: un ajuste pequeño) o `nada` (nada) |
| `parece_real` | `sim` (sí), `não` (no) o `não sei` (no sé) |
| `rotulo` | `sim` o `não` |

| Respuesta | Qué quiere decir |
|---|---|
| `PONHA O RÓTULO` (pon la etiqueta) | parece real, la IA lo hizo y falta el aviso |
| `PEÇA OUTRA OPINIÃO` (pide otra opinión) | no sabes si parece real |
| `FALTA PREENCHER` (falta llenar) | una columna está vacía o tiene otro valor |
| `TUDO CERTO` (todo bien) | la etiqueta ya está puesta |
| `NÃO PRECISA` (no hace falta) | texto, ajuste pequeño, sin IA o no parece real |

Código de salida: `0` nada por resolver, `1` hay publicaciones por resolver, `2` no se pudo leer la lista.

**Límites.** El verificador aplica la regla a tus respuestas. No mira la imagen, no descubre si es de IA y no entra a la red social.

## De dónde viene la regla

- [Nota de Meta, actualizada el 2 de diciembre de 2026](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/): el contenido de IA realista sin etiqueta, en Instagram y Facebook, deja de ser elegible para recomendación; se puede declarar el uso de IA o pedir una revisión.
- [Copenhagen Business School](https://www.cbs.dk/en/articles/ai-labels-reduce-social-media-engagement): el aviso reduce la reacción, y la reduce mucho menos cuando la IA solo mejora lo que hizo una persona.
- [Estudio de los anuncios, Marketing Science](https://www.eurekalert.org/news-releases/1141025): imagen de IA contra la de un diseñador, en una sola empresa.

Las páginas están en inglés y se revisaron el 30 de diciembre de 2026. La regla puede cambiar.

## Más en INEMA.CLUB

Contenido abierto y gratuito en [inema.club](https://inema.club).

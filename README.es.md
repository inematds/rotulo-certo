# Rótulo Certo

[![Rótulo Certo](guia/assets/banner-es.jpg)](https://inematds.github.io/rotulo-certo/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Instagram puede dejar de recomendar una imagen hecha con IA que parece real cuando no lleva el aviso. Rótulo Certo es un kit gratis para quien promociona una empresa, una oficina o su propio nombre y usa IA en sus publicaciones. Hace tres preguntas sobre cada publicación y muestra cuáles necesitan la etiqueta de IA antes de publicarlas. Solo necesitas la IA de chat que ya usas. El kit no mira la imagen ni promete alcance: quien dice si parece real eres tú.

## 📖 Guía de uso

Guía completa, con las 3 dudas y ejemplos: **https://inematds.github.io/rotulo-certo/guia/es/**

🎬 Video (en portugués): [O Instagram pode parar de recomendar seu post feito com IA sem aviso](https://youtube.com/shorts/x-xPXK5sxX0) (2 min 29 s)

## Pídeselo a tu IA

Copia el texto de [kit/PEDIDO.es.md](kit/PEDIDO.es.md) y pégalo en la IA que ya usas. Te pregunta por una publicación a la vez.

## Cuánto cuesta

La guía y el kit son gratis, y el kit no cobra por usarlo. La conversación con la IA cuenta dentro del límite del plan que ya tienes; revisa el precio en su sitio oficial. El verificador funciona en tu computadora, sin internet y sin IA.

## Qué incluye el kit

Este kit sirve para que sepas, antes de publicar, si una publicación hecha con IA necesita etiqueta. Para eso, recibes:

- **[Instrucción lista](kit/PEDIDO.es.md)**: hace que la IA pregunte sobre cada publicación y arme la tabla.
- **[Lista de verificación](kit/CHECKLIST.es.md)**: siete puntos para mirar antes de publicar, sin instalar nada.
- **[Tabla de publicaciones](kit/posts.csv)**: guarda qué hizo la IA, si parece real y si tiene etiqueta.
- **[Verificador](kit/confere.py)**: lee la tabla y señala las publicaciones que hay que resolver.
- **[Ejemplos](exemplos/posts-antes.es.csv)**: seis publicaciones inventadas, dos por resolver, y la [versión corregida](exemplos/posts-depois.es.csv).
- **[Playbook](PLAYBOOK.es.md)**: desde la carpeta vacía hasta la rutina de la semana.
- **[Pruebas](testes/test_confere.py)**: 14 pruebas del verificador.

---

## El proceso, de principio a fin

1. 🧠 **Empezar por lo que es tuyo.** La historia y la opinión vienen de la persona; la IA se queda en los acabados.
2. 🤖 **Hacer la lista de publicaciones.** La IA sigue la [instrucción](kit/PEDIDO.es.md), pregunta y arma `meus-posts.csv`.
3. 🧠 **Decir si parece real.** Responde una persona; si tiene dudas, se lo muestra a otra.
4. ⚙️ **Verificar.** `python3 kit/confere.py meus-posts.csv`
5. 🧠 **Poner la etiqueta en la aplicación** y solo entonces publicar.

## Instalación técnica

Necesitas Python 3 (probado en Linux, 30 de diciembre de 2026). No hay dependencias.

```bash
git clone https://github.com/inematds/rotulo-certo.git
cd rotulo-certo
python3 -m unittest discover -s testes

# ejemplo con dos publicaciones por resolver (termina con código 1)
python3 kit/confere.py exemplos/posts-antes.es.csv

# las mismas publicaciones, corregidas (termina con código 0)
python3 kit/confere.py exemplos/posts-depois.es.csv

# las tuyas
cp kit/posts.csv meus-posts.csv
```

| Columna | Qué poner |
|---|---|
| `post` | un nombre para que la reconozcas |
| `formato` | `imagem` (imagen), `video` (video), `voz` (voz) o `texto` (texto) |
| `ia_fez` | `tudo` (todo), `muito` (mucho: una parte importante), `pouco` (poco: un ajuste pequeño) o `nada` (nada) |
| `parece_real` | `sim` (sí), `não` (no) o `não sei` (no sé) |
| `rotulo` | `sim` o `não` |

| Respuesta | Qué quiere decir |
|---|---|
| `PONHA O RÓTULO` (PON LA ETIQUETA) | parece real, la IA lo hizo y falta el aviso |
| `PEÇA OUTRA OPINIÃO` (PIDE OTRA OPINIÓN) | no sabes si parece real |
| `FALTA PREENCHER` (FALTA COMPLETAR) | una columna está vacía o tiene otro valor |
| `TUDO CERTO` (TODO BIEN) | la etiqueta ya está puesta |
| `NÃO PRECISA` (NO HACE FALTA) | texto, ajuste pequeño, sin IA o no parece real |

Código de salida: `0` nada que resolver, `1` hay publicaciones por resolver, `2` no se pudo leer la lista.

**Límites.** El verificador aplica la regla a tus respuestas. No mira la imagen, no descubre si es de IA y no entra a la red social.

## De dónde viene la regla

- [Nota de Meta, actualizada el 2 de diciembre de 2026](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/): el contenido realista hecho con IA y sin etiqueta, en Instagram y en Facebook, deja de ser elegible para recomendación; se puede declarar el uso de IA o pedir una revisión.
- [Copenhagen Business School](https://www.cbs.dk/en/articles/ai-labels-reduce-social-media-engagement): el aviso reduce las reacciones, y las reduce mucho menos cuando la IA solo mejora lo que hizo una persona.
- [Estudio de los anuncios, Marketing Science](https://www.eurekalert.org/news-releases/1141025): imagen de IA frente a la de un diseñador, en una sola empresa.

Las páginas están en inglés y se revisaron el 30 de diciembre de 2026. La regla puede cambiar.

## Más en INEMA.CLUB

Contenido abierto y gratuito en [inema.club](https://inema.club).

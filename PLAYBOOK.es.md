# Playbook: de la carpeta vacía a la rutina de la semana

**🇪🇸 Español · [Guía](https://inematds.github.io/rotulo-certo/guia/es/) · [README](README.es.md)**

## 1. La carpeta

```
rotulo-certo/
  kit/        PEDIDO.md · CHECKLIST.md (e .en/.es) · posts.csv · confere.py
  exemplos/   posts-antes.csv · posts-depois.csv
  testes/     test_confere.py
```

```bash
git clone https://github.com/inematds/rotulo-certo.git
cd rotulo-certo
python3 -m unittest discover -s testes      # termina en OK
cp kit/posts.csv meus-posts.csv
```

## 2. Haz la lista de las publicaciones de la semana

Pega el texto de [kit/PEDIDO.es.md](kit/PEDIDO.es.md) en tu IA y responde las preguntas. O abre `meus-posts.csv` en una hoja de cálculo y escribe una línea por publicación:

```
post;formato;ia_fez;parece_real;rotulo
Paciente sorrindo que não existe;imagem;tudo;sim;não
```

Un video con una escena real y voz de IA necesita dos líneas: una de `video` y otra de `voz`.

## 3. Ejecuta el verificador

```bash
python3 kit/confere.py meus-posts.csv
```

| Respuesta | Qué hacer |
|---|---|
| PONHA O RÓTULO (pon la etiqueta) | activar la opción de etiqueta de IA en la aplicación |
| PEÇA OUTRA OPINIÃO (pide otra opinión) | mostrárselo a alguien sin contarle que es IA |
| FALTA PREENCHER (falta completar) | completar la columna indicada |
| TUDO CERTO (todo bien) | publicar |
| NÃO PRECISA (no hace falta) | publicar |

## 4. Publica y revisa

En Instagram desde el celular, la opción “Añadir etiqueta de IA” está en la última pantalla, donde escribes el texto de la publicación, antes de Compartir. En las historias, abre las opciones y busca “Etiqueta de IA”. El nombre y el lugar pueden cambiar. ¿No la encontraste? Busca “etiqueta de IA” en la ayuda de la aplicación. Después, abre la publicación y fíjate si aparece el aviso.

## 5. Lo que ya está publicado

Haz la misma lista con las publicaciones antiguas. Si es de IA y parece real, decláralo. Si la foto es tuya y la marcaron por error, pide una revisión.

## 6. Repite cada semana

Guarda la tabla. Una vez al mes, vuelve a leer la [nota de Meta](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/) (en inglés): si la regla cambió, cambia la función `avalia` en `kit/confere.py` y las pruebas.

## 7. Automatizar (opcional)

El verificador puede frenar la publicación en un script tuyo: `python3 kit/confere.py meus-posts.csv || exit 1`. Poner la etiqueta sigue siendo tarea de una persona.

# Entrada semanal automática del blog

Cada domingo a las 18:00 (hora de Madrid), GitHub hace esto:

1. Lee lo que has añadido en los últimos 7 días a la colección **Blog** de Zotero: tus notas, los comentarios a los subrayados y los subrayados. Lee también lo que has publicado esa semana en Substack.
2. Si no hay lecturas nuevas en Zotero, se para y no genera nada.
3. Con tu [guía de estilo](../../blog-config/guia-estilo.md), Gemini escribe la entrada en español, de 600 a 900 palabras, y la traduce al inglés.
4. Comprueba que no haya 12 palabras seguidas copiadas de un texto ajeno, que cada fuente tenga como mucho una cita literal y que esa cita tenga menos de 15 palabras. Si algo falla, pide una versión corregida una vez y, si sigue fallando, lo avisa.
5. Guarda las dos versiones como borrador (`borrador: true`) y abre un **pull request en borrador** para que lo revises. Nunca publica en `main` por su cuenta.

## Archivos

| Dónde | Qué es |
| --- | --- |
| `blog-config/config.yaml` | Modelo de IA, fuentes, número de palabras y reglas de copia |
| `blog-config/guia-estilo.md` | Tu guía de estilo. Edítala cuando quieras |
| `blog-config/instrucciones-entrada.md` | Lo que se le pide a la IA para escribir la entrada |
| `blog-config/instrucciones-traduccion.md` | Lo que se le pide para traducirla |
| `blog-config/Estilo/` | Tus textos de muestra. **No se suben a GitHub**: dos son personales |
| `scripts/weekly_post/` | El código |
| `.github/workflows/entrada-semanal.yml` | El horario y los pasos en GitHub |

## Configurar a mano (una sola vez)

Antes de nada, la web tiene que estar en GitHub: sigue «Publicar la web» en el [README principal](../../README.md).

### 1. Zotero: una clave nueva

La clave que pegaste en el chat conviene cambiarla.

1. Entra en <https://www.zotero.org/settings/keys> y pulsa **Create new private key**.
2. Ponle un nombre, por ejemplo «Blog GitHub».
3. En **Personal Library**, marca **Allow library access** y también **Allow notes access**. Sin esta segunda casilla, Zotero no entrega tus notas. En la prueba ninguna lectura traía notas, solo comentarios a subrayados; puede que sea por esto.
4. No marques **Allow write access**: solo hace falta leer.
5. Guarda la clave y borra la antigua de la lista.
6. Tu identificador de usuario (`userID`) sale en la misma página: «Your userID for use in API calls is …».

Las lecturas tienen que estar en una colección que se llame exactamente **Blog**. Puede tener subcolecciones, pero solo se leen los elementos de Blog.

### 2. Gemini: una clave gratuita

1. Entra en <https://aistudio.google.com/apikey> con una cuenta de Google.
2. Pulsa **Create API key**. No hace falta tarjeta: el plan gratuito basta para una entrada a la semana.

### 3. GitHub: los secrets

En el repositorio, ve a **Settings → Secrets and variables → Actions → New repository secret** y crea estos tres:

| Nombre | Valor |
| --- | --- |
| `ZOTERO_USER_ID` | Tu userID de Zotero (un número) |
| `ZOTERO_API_KEY` | La clave nueva de Zotero |
| `IA_API_KEY` | La clave de Gemini |

### 4. GitHub: permiso para abrir pull requests

En **Settings → Actions → General**, al final, en **Workflow permissions**:

- Marca **Read and write permissions**.
- Marca **Allow GitHub Actions to create and approve pull requests**.
- Pulsa **Save**.

## Probarlo

### En GitHub

1. Ve a **Actions → Entrada semanal del blog → Run workflow**.
2. Para la primera prueba, pon **60** en «Días hacia atrás» para que encuentre lecturas aunque esta semana no hayas añadido ninguna.
3. Al terminar, en **Pull requests** aparecerá uno en borrador con la entrada, las fuentes y la lista de cosas que revisar.

Si el paso «Generar la entrada» falla, ábrelo: el mensaje dice qué ha pasado (por ejemplo, una clave que falta o un modelo que no existe).

### En tu ordenador

Necesitas Python 3.12 o posterior. La primera vez:

```sh
python -m pip install -r scripts/weekly_post/requirements.txt
```

En PowerShell, carga las claves solo para esa ventana:

```powershell
$env:ZOTERO_USER_ID = "tu userID"
$env:ZOTERO_API_KEY = "tu clave de Zotero"
$env:IA_API_KEY = "tu clave de Gemini"
```

| Orden | Qué hace |
| --- | --- |
| `python scripts/weekly_post/main.py --prueba --dias 60` | Lee las fuentes y enseña lo que se enviaría a la IA. No gasta IA ni escribe nada |
| `python scripts/weekly_post/main.py --dias 60` | Escribe la entrada de verdad en `src/content/blog/es/` y `en/`, y la descripción del PR en `pr-entrada.md`. No abre ningún PR |
| `python scripts/weekly_post/main.py --modelos` | Lista los modelos que ofrece el servicio de IA |
| `python -m unittest discover -s scripts/weekly_post` | Prueba la comprobación de copia |

Con `npm run dev` ves la entrada en la web local. Como es borrador, no sale en el listado: cambia `borrador` a `false` para verla y borra el archivo al terminar.

## Revisar y publicar

1. Abre el pull request y lee la entrada en la pestaña **Files changed**.
2. Para corregir algo, pulsa los tres puntos del archivo → **Edit file** y guarda con **Commit changes** en la misma rama.
3. Para publicarla, cambia `borrador: true` por `borrador: false` en los dos archivos (`es` y `en`).
4. Pulsa **Ready for review** y después **Merge pull request**. La web se vuelve a publicar sola en unos minutos.

Si no quieres publicarla, cierra el pull request.

## Cambiar cosas

- **Otro modelo u otro servicio:** cambia `ia.url` e `ia.modelo` en `config.yaml`. Vale cualquier servicio compatible con la API de OpenAI (Groq, OpenRouter…). Guarda su clave en el secret `IA_API_KEY`.
- **Otra hora o día:** cambia las dos líneas `cron` del workflow (van en hora UTC) y `entrada.hora` en `config.yaml`.
- **Más o menos palabras, otras series:** en `config.yaml`. Si añades una serie, añádela también en `src/config.ts`.

## Límites

- GitHub Models, que se pensó al principio, cerró el 30 de julio de 2026. Por eso se usa Gemini.
- GitHub puede retrasar las ejecuciones programadas unos minutos.
- En un repositorio público, GitHub desactiva las ejecuciones programadas tras 60 días sin actividad. Si pasa, actívalas otra vez en **Actions**.
- La comprobación de copia compara con lo que hay en Zotero: el resumen del editor y tus subrayados. No compara con el artículo completo, porque no se descarga.
- Las ejecuciones que hace GitHub Actions no lanzan otros workflows. Por eso el pull request no compila la web: se compila al fusionarlo.

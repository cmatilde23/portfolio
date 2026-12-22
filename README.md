# Portfolio

Web hecha con [Astro](https://astro.build). Los proyectos y el blog son archivos de texto: se añaden sin tocar el código.

## Verla en tu ordenador

Necesitas Node 22.23 o posterior. La primera vez, ejecuta `npm install`. Después:

| Orden | Qué hace |
| --- | --- |
| `npm run dev` | Abre la web en <http://localhost:4321> y la actualiza mientras escribes |
| `npm run build` | Genera la web final en `dist/` y avisa si algo está mal |
| `npm run preview` | Enseña la web ya generada |

## Añadir un proyecto

1. Copia un archivo de `src/content/proyectos/es/`. El nombre será la dirección: `mi-proyecto.mdx` sale en `/proyectos/mi-proyecto/`.
2. Cambia los datos de arriba, entre las dos líneas `---`.
3. Escribe el texto debajo.

| Campo | Qué es |
| --- | --- |
| `titulo` | Título de la página |
| `pestana` | Nombre en la carpeta, de 34 caracteres como mucho |
| `orden` | Posición en el archivador |
| `tipo` | `Académico`, `Propuesta`, `En curso` o `Personal` |
| `pasos` | Uno o varios de `Ver`, `Ordenar` y `Mostrar` |
| `estado` | En qué punto está y para cuándo |
| `resumen` | Una frase |
| `color` | `granate`, `azul`, `espinaca`, `amarillo`, `tierra` o `java` |
| `imagen`, `imagenAlt` | Opcionales. La imagen va en `src/assets/proyectos/` |

Los seis apartados son obligatorios y van en este orden: `## Contexto`, `## Problema`, `## Mi papel`, `## Método`, `## Resultado` y `## Qué aprendí`. Si falta uno, `npm run build` lo dice.

Dentro del texto puedes usar:

- `<Provisional>Pendiente de escribir</Provisional>` para marcar algo provisional.
- `<Hueco texto="Planta del recorrido." />` para guardar el sitio de una imagen.
- `<Capas lateral />` para el comparador. Sus imágenes y notas están en `src/data/obras.ts`. Con `obra="terciopelo"` enseña el mapa de incertidumbre.
- `<Panel />` para los gráficos. Sus datos están en `src/data/inventario-ejemplo.json`.
- `<Fases />` para el cronograma del hotel (`src/data/hotel.ts`) y `<Pantallas />` para sus bocetos.
- `<EsquemaBim />` para las tres capas del TFM de BIM.
- `<Flujo pasos={[['Escanear', 'Qué se hace'], ['Imprimir', 'Qué se hace']]} />` para un proceso por pasos.
- `<Cartela>Autor, fuente y licencia</Cartela>` debajo de una imagen.

## Español e inglés

Cada texto tiene dos copias con el mismo nombre de archivo, una en la carpeta `es/` y otra en `en/`. En la inglesa:

- Los apartados se llaman `## Context`, `## Problem`, `## My role`, `## Method`, `## Result` y `## What I learned`.
- `tipo`, `pasos` y `series` se dejan en español: la web los traduce.

Si una entrada del blog solo está en español, su botón EN lleva al índice del blog en inglés. Los textos de menús y botones están en `src/i18n.ts`.

## Añadir una entrada del blog

Lo normal es que la escriba la automatización semanal (ver más abajo). Para escribirla a mano, crea un archivo en `src/content/blog/es/` que se llame, por ejemplo, `2027-semana-03.md`:

```md
---
titulo: "Título de la entrada"
fecha: 2027-01-22
semana: 3
series: ["Lo que no se ve"]
resumen: "Una frase."
fuentes:
  - titulo: "Nombre de la lectura"
    url: "https://..."
---

El texto.
```

Si quieres la versión en inglés, crea otro archivo con el mismo nombre en `src/content/blog/en/`.

Las series son `Lo que no se ve`, `Ordenar el pasado`, `Museos del futuro` y `Tartessos`. Con `borrador: true` la entrada no se publica, y con `ejemplo: true` sale marcada como ejemplo.

## Entrada semanal automática

Cada domingo a las 18:00, GitHub escribe una entrada con lo que has leído y comentado en Zotero y la deja en un pull request en borrador para que la revises. Cómo funciona, cómo configurarla y cómo probarla: [scripts/weekly_post/README.md](scripts/weekly_post/README.md).

## Publicar la web en GitHub Pages

Se hace una sola vez. Después, cada cambio que llegue a `main` se publica solo en unos minutos.

### 1. Crear el repositorio

1. Entra en <https://github.com/new>.
2. Nombre: por ejemplo `portfolio`. La web quedará en `https://TU-USUARIO.github.io/portfolio/`.
3. Visibilidad: **Public**. GitHub Pages gratis y los pull requests en borrador lo necesitan. Las carpetas privadas (`inspiracion/`, `capturas/` y `blog-config/Estilo/`) no se suben nunca.
4. No marques README, .gitignore ni licencia: el proyecto ya los tiene. Pulsa **Create repository**.

### 2. Subir el proyecto

En la terminal de VS Code (PowerShell), dentro de la carpeta del proyecto. Cambia `TU-USUARIO` y `TU-NOMBRE`:

```powershell
git config --global user.name "TU-NOMBRE"
# Este correo sale en el historial público. El de GitHub lo oculta:
# está en GitHub → Settings → Emails, y es del tipo 12345+usuario@users.noreply.github.com
git config --global user.email "TU-CORREO-NOREPLY"
git init -b main
git add .
git status
git commit -m "Primera versión de la web"
git remote add origin https://github.com/TU-USUARIO/portfolio.git
git push -u origin main
```

Antes del commit, mira la lista de `git status`: no deben salir `inspiracion/`, `capturas/` ni `blog-config/Estilo/`. La primera vez que hagas `git push`, se abrirá el navegador para iniciar sesión en GitHub.

### 3. Activar GitHub Pages

1. En el repositorio, ve a **Settings → Pages**.
2. En **Build and deployment → Source**, elige **GitHub Actions**.
3. Ve a **Actions → Desplegar la web → Run workflow**. Cuando acabe, la dirección de la web aparece en el resumen de la ejecución y en **Settings → Pages**.

### 4. Activar la entrada semanal

Sigue «Configurar a mano» en [scripts/weekly_post/README.md](scripts/weekly_post/README.md): una clave de Zotero, una de Gemini, tres secrets y un permiso.

## Cambiar los datos personales

Ahora son de prueba.

- Nombre, correo y LinkedIn: `src/config.ts`. Cuando los cambies, pon `deprueba: false`.
- «Sobre mí»: `src/data/sobre.ts`. Quita `prueba: true` de cada bloque que ya sea real.
- Manifiesto: `src/content/textos/es/manifiesto.md` y su copia en `en/`. Al terminarlo, pon `provisional: false`.

## Exportar el PDF

Pendiente: se hará en la fase 4.

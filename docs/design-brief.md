# Brief de diseño

Fase 1. Sale de las 17 imágenes de `inspiracion/` y del encargo. Cuando los dos chocan, mandan las imágenes.

## Qué hay en la inspiración

| Grupo | Imágenes | Qué tomo |
| --- | --- | --- |
| Muestrarios de color | `2c800aa…` (The color archive), `c45ee18…` (Pantone), `2aa807c…`, `descargar.png` | La paleta, y la pestaña de carpeta como forma |
| Cortes y calados | `39eb4b9…` (Suhri), `ae320bc…` (margaritas y punto de cruz) | El estrato, la media luna troquelada y el punto de cruz |
| Webs y marcas editoriales | `4ac83f8…` (State of Sage), `8fc08a4…` (Object & Archive), `a145ae6…` (tarjeta de visita) | Serif grande, mucho aire, color plano a sangre |
| Gente trabajando | `4b33972…`, `b9f4567…`, `c63c7e7…`, `ae68a0b…` (mesa de muestras) | El patrimonio como trabajo: manos, instrumentos, pruebas sobre la mesa |
| Espacios y materiales | `b488e30…`, `cb1a447…`, `526078c…`, `fbe307d…` | Madera, fresco, tapiz y pana: la trama y la veta |

## Lo que se repite

- **Granate, oliva y azul claro juntos.** El granate sale en más de la mitad de las imágenes.
- **Franjas apiladas.** Carpetas, estratos, muestras: casi todo está en capas. Es la misma idea que el componente «Capas».
- **Serif estrecha y alta** en los titulares, con una sans ligera al lado.
- **La trama**: tela, pana, punto de cruz. Una trama es una rejilla, así que sirve de puente entre lo textil y lo técnico.

## Paleta

| Nombre | Hex | Uso |
| --- | --- | --- |
| Papel | `#FFFFFF` | Fondo general |
| Java | `#1D120E` | Texto |
| Granate | `#490B0C` | Color principal: botones, enlaces, pie |
| Azul plácido | `#A4BCD4` | Segundo color |
| Espinaca | `#909B4D` | Tercer color |
| Amarillo transparente | `#F3E5C2` | Fondos claros |
| Tierra | `#462E24` | Fondos oscuros |
| Lima | `#B2AA2D` | Acento, solo en la dirección B |

Granate, azul, amarillo, tierra y java llevan el hex escrito en «The color archive». Espinaca y lima están medidos sobre las imágenes.

El texto es java sobre los colores claros y blanco sobre los oscuros. El contraste AA se medirá en la fase 2.

## Dirección A: El archivo

La web es un archivador de museo. Los proyectos son carpetas de color y cada una deja asomar una foto.

- **Titulares:** Libre Caslon Condensed, cercana a la de «The color archive». **Texto:** Hanken Grotesk.
- **Capas:** las tres capas son pestañas de carpeta y la hoja cambia de color con cada una. El tirador es la media luna troquelada de las margaritas.
- **Trama:** un tejido fino sobre el color de las carpetas.
- **En papel:** cada proyecto abre con su color y su pestaña, así que el PDF y la web se reconocen como lo mismo.

## Dirección B: Estratos

La web es una excavación. La pintura aparece cortada en capas, como un perfil del terreno.

- **Titulares y texto:** Archivo, estrecha y negrita en los títulos, como en «Suhri».
- **Capas:** las tres se ven a la vez y un control de profundidad baja de una a otra.
- **Proyectos:** una columna estratigráfica, con una banda de imagen por proyecto.
- **En papel:** las curvas quedan bien en la portada, pero piden adaptar cada página.

## Común a las dos

- **Blog:** un calendario de 52 cruces de punto de cruz, una por semana. Se oscurecen al publicar.
- **Datos (P3):** la misma cruz como unidad, una cruz por pieza del inventario.
- **Cartelas:** autor, título, fecha, museo e inventario, y una frase con lo que muestra la capa.
- **Movimiento:** solo responde a quien usa la página. Nada se anima al bajar.
- **Lo provisional** se marca con subrayado discontinuo y la palabra «provisional», «ejemplo» o «pendiente».

## Imágenes provisionales

| Imagen | Uso | Licencia |
| --- | --- | --- |
| Hans Memling, *La Virgen con el Niño y las santas Catalina y Bárbara*, The Met 14.40.634: [visible](https://commons.wikimedia.org/wiki/File:Virgin_and_Child_with_Saints_Catherine_of_Alexandria_and_Barbara_MET_DT1465FXD.jpg), [infrarrojo](https://commons.wikimedia.org/wiki/File:Virgin_and_Child_with_Saints_Catherine_of_Alexandria_and_Barbara_MET_LC-14_40_634_Suppl_4_IRR.jpg), [rayos X](https://commons.wikimedia.org/wiki/File:Virgin_and_Child_with_Saints_Catherine_of_Alexandria_and_Barbara_MET_LC-14_40_634_Suppl_5_xray.jpg) | Capas | CC0 |
| Terciopelo con las armas de Felipe II, The Met | Textiles | CC0 |
| Sección de Sant'Andrea al Quirinale, The Met | BIM | CC0 |
| Claustro del Parador de Plasencia, Zarateman | Hotel | CC0 |
| Bronce Carriazo, Ángel M. Felicísimo | Tartessos | CC BY 2.0 |

Las tres imágenes de Memling son reales y están alineadas por software para que coincidan; la radiografía lleva además un ajuste de contraste. Las frases que describen cada capa dicen solo lo que se ve y hay que contrastarlas con la ficha del museo.

## Skills

- **`frontend-design`** y **`emil-design-eng`**: se siguen.
- **`design-taste-frontend`**: se sigue en acabado, accesibilidad y textos. Está pensada para webs de empresa, y no aplico lo que choca con el encargo: prohíbe los pies de imagen (aquí hay cartelas), sortea la paleta y la composición (aquí mandan las imágenes) y pide una sección por pantalla.

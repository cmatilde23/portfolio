import type { ImageMetadata } from 'astro';
import type { Idioma } from '../i18n';
import memVisible from '../assets/obras/memling-visible.jpg';
import memInfrarrojo from '../assets/obras/memling-infrarrojo.jpg';
import memRayos from '../assets/obras/memling-rayos-x.jpg';
import telaFoto from '../assets/obras/terciopelo-foto.jpg';
import telaMapa from '../assets/obras/terciopelo-incertidumbre.png';

interface Texto { es: string; en: string }
interface Punto { x: number; y: number; texto: Texto }
interface Capa { id: string; nombre: Texto; imagen: ImageMetadata; fondo: string; texto: string; nota: Texto; puntos?: Punto[] }
export interface Obra { alt: Texto; ficha: Texto; capas: Capa[] }

// La primera capa es siempre la visible. Los puntos van en % de la imagen.
const obras: Record<string, Obra> = {
  memling: {
    alt: {
      es: 'La Virgen con el Niño entre santa Catalina y santa Bárbara, con dos ángeles músicos y un donante, pintura de Hans Memling',
      en: 'The Virgin and Child between Saint Catherine and Saint Barbara, with two musician angels and a donor, painting by Hans Memling',
    },
    ficha: {
      es: 'Hans Memling, La Virgen con el Niño y las santas Catalina y Bárbara, hacia 1480. The Metropolitan Museum of Art, 14.40.634 (CC0). Obra y observaciones provisionales.',
      en: 'Hans Memling, Virgin and Child with Saints Catherine of Alexandria and Barbara, about 1480. The Metropolitan Museum of Art, 14.40.634 (CC0). Placeholder work and notes.',
    },
    capas: [
      { id: 'visible', nombre: { es: 'Visible', en: 'Visible' }, imagen: memVisible, fondo: '#490b0c', texto: '#fff',
        nota: { es: 'Lo que se ve en la sala. Arrastra sobre la imagen para abrir otra capa.', en: 'What you see in the gallery. Drag across the image to open another layer.' } },
      { id: 'infrarrojo', nombre: { es: 'Infrarrojo', en: 'Infrared' }, imagen: memInfrarrojo, fondo: '#a4bcd4', texto: '#1d120e',
        nota: { es: 'El infrarrojo atraviesa parte de la pintura y deja ver el dibujo.', en: 'Infrared passes through some of the paint and shows the drawing.' },
        puntos: [
          { x: 78, y: 14, texto: { es: 'Casi sin hojas, se ve la estructura de la pérgola.', en: 'With hardly any leaves, the frame of the pergola shows.' } },
          { x: 63, y: 68, texto: { es: 'En el manto aparecen trazos de dibujo.', en: 'Drawn lines appear in the robe.' } },
        ] },
      { id: 'rayos-x', nombre: { es: 'Rayos X', en: 'X-ray' }, imagen: memRayos, fondo: '#1d120e', texto: '#fff',
        nota: { es: 'Los rayos X atraviesan también la tabla. Lo más denso sale más claro.', en: 'X-rays pass through the panel as well. Denser areas look lighter.' },
        puntos: [
          { x: 73, y: 30.3, texto: { es: 'Una línea horizontal cruza toda la tabla.', en: 'A horizontal line crosses the whole panel.' } },
          { x: 47, y: 86, texto: { es: 'El borde recto es de las placas radiográficas, no del cuadro.', en: 'The straight edge belongs to the X-ray plates, not to the painting.' } },
        ] },
    ],
  },
  terciopelo: {
    alt: { es: 'Terciopelo labrado con las armas de Felipe II, en blanco y negro', en: 'Cut velvet with the arms of Philip II, in black and white' },
    ficha: {
      es: 'Mapa conceptual, sin medidas reales: supone que las zonas más oscuras son las que peor capta el escáner. Foto: terciopelo con las armas de Felipe II, The Metropolitan Museum of Art (CC0).',
      en: 'Concept map with no real measurements: it assumes that the darkest areas are the hardest to scan. Photo: velvet with the arms of Philip II, The Metropolitan Museum of Art (CC0).',
    },
    capas: [
      { id: 'tejido', nombre: { es: 'Tejido', en: 'Fabric' }, imagen: telaFoto, fondo: '#1d120e', texto: '#fff',
        nota: { es: 'La pieza tal y como se fotografía.', en: 'The piece as photographed.' } },
      { id: 'incertidumbre', nombre: { es: 'Incertidumbre', en: 'Uncertainty' }, imagen: telaMapa, fondo: '#909b4d', texto: '#1d120e',
        nota: { es: 'Sin puntada, la zona se ha medido. Media cruz: medida dudosa. Cruz entera: la ha inferido la IA.', en: 'No stitch: the area was measured. Half cross: a doubtful reading. Full cross: inferred by AI.' } },
    ],
  },
};

export function obraDe(nombre: string, i: Idioma) {
  const o = obras[nombre];
  if (!o) throw new Error(`No existe la obra «${nombre}». Las que hay: ${Object.keys(obras).join(', ')}`);
  return {
    alt: o.alt[i], ficha: o.ficha[i],
    capas: o.capas.map((c) => ({ ...c, nombre: c.nombre[i], nota: c.nota[i], puntos: c.puntos?.map((p) => ({ ...p, texto: p.texto[i] })) })),
  };
}

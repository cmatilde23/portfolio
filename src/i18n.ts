import { getCollection } from 'astro:content';
import { ruta } from './config';

export type Idioma = 'es' | 'en';

/** El idioma sale de la dirección: todo lo que cuelga de /en/ está en inglés. */
export const idiomaDe = (url: URL): Idioma => ((url.pathname + '/').startsWith(ruta('/en/')) ? 'en' : 'es');

export const rutas = {
  inicio: { es: '/', en: '/en/' },
  proyectos: { es: '/proyectos/', en: '/en/projects/' },
  blog: { es: '/blog/', en: '/en/blog/' },
  sobre: { es: '/sobre-mi/', en: '/en/about/' },
};

/** Apartados obligatorios de toda página de proyecto, en orden. */
export const partes: Record<Idioma, string[]> = {
  es: ['Contexto', 'Problema', 'Mi papel', 'Método', 'Resultado', 'Qué aprendí'],
  en: ['Context', 'Problem', 'My role', 'Method', 'Result', 'What I learned'],
};

// En los archivos de contenido estas palabras van siempre en español.
const enIngles: Record<string, string> = {
  Académico: 'Academic', Propuesta: 'Proposal', 'En curso': 'In progress', Personal: 'Personal',
  Ver: 'See', Ordenar: 'Organise', Mostrar: 'Show',
  'Lo que no se ve': 'What can’t be seen', 'Ordenar el pasado': 'Organising the past', 'Museos del futuro': 'Museums of the future', Tartessos: 'Tartessos',
  Bueno: 'Good', Regular: 'Fair', Malo: 'Poor', Bajo: 'Low', Medio: 'Medium', Alto: 'High',
};
export const di = (s: string, i: Idioma) => (i === 'en' ? (enIngles[s] ?? s) : s);

export const t = {
  es: {
    proyectos: 'Proyectos', blog: 'Blog', sobre: 'Sobre mí', contacto: 'Contacto', principal: 'Principal', saltar: 'Ir al contenido',
    lema: 'tecnología aplicada al arte', escribeme: 'Escríbeme', deprueba: 'Datos de prueba', pendiente: 'Imagen pendiente',
    semana: 'Semana', ejemplo: 'Entrada de ejemplo', cuaderno: 'Cuaderno de cada semana', fuentes: 'Fuentes', todas: 'Todas', serie: 'Serie',
    nada: 'Todavía no hay entradas de esta serie.', pasos: 'Pasos', estado: 'Estado', apartados: 'Apartados', siguiente: 'Siguiente proyecto',
    provisional: 'Texto provisional',
  },
  en: {
    proyectos: 'Projects', blog: 'Blog', sobre: 'About', contacto: 'Contact', principal: 'Main', saltar: 'Skip to content',
    lema: 'technology for art', escribeme: 'Write to me', deprueba: 'Placeholder details', pendiente: 'Image to come',
    semana: 'Week', ejemplo: 'Sample post', cuaderno: 'Weekly notebook', fuentes: 'Sources', todas: 'All', serie: 'Series',
    nada: 'No posts in this series yet.', pasos: 'Steps', estado: 'Status', apartados: 'Sections', siguiente: 'Next project',
    provisional: 'Draft text',
  },
};

export const slug = (id: string) => id.split('/')[1];
export const proyectosDe = async (i: Idioma) =>
  (await getCollection('proyectos', (p) => p.id.startsWith(`${i}/`))).sort((a, b) => a.data.orden - b.data.orden);
export const blogDe = async (i: Idioma) =>
  (await getCollection('blog', (e) => e.id.startsWith(`${i}/`) && !e.data.borrador)).sort((a, b) => +b.data.fecha - +a.data.fecha);

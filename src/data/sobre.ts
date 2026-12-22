// Contenido de «Sobre mí». Lo que lleva `prueba: true` es inventado y sale marcado.
interface Bloque { titulo: string; prueba?: boolean; filas: [string, string][] }
interface Sobre { entrada: string; foto: string; cv: string; bloques: Bloque[] }
export const sobre: Record<'es' | 'en', Sobre> = {
  es: {
    entrada: 'Soy ingeniera industrial y quiero dedicarme a la tecnología aplicada al arte: ver lo que el patrimonio esconde, ordenarlo y mostrarlo.',
    foto: 'Retrato', cv: 'Descarga del CV pendiente',
    bloques: [
      { titulo: 'Formación', filas: [
        ['Desde septiembre de 2027', 'Máster de gestión de activos y BIM, Universidad de Zaragoza'],
        ['En curso', 'Máster de investigación en ingeniería, Universidad de Extremadura'],
        ['Grado', 'Ingeniería industrial y ADE'],
      ] },
      { titulo: 'Experiencia', prueba: true, filas: [
        ['2025, 2026', 'Prácticas en una ingeniería de ejemplo'],
        ['2024', 'Voluntariado en un museo de ejemplo'],
      ] },
      { titulo: 'Herramientas', prueba: true, filas: [
        ['Ver', 'Fotogrametría, Gaussian Splatting, impresión 3D'],
        ['Ordenar', 'Revit, bases de datos, Python'],
        ['Mostrar', 'Figma, desarrollo web, visualización de datos'],
      ] },
      { titulo: 'Idiomas', prueba: true, filas: [['Español', 'Lengua materna'], ['Inglés', 'Nivel de ejemplo']] },
    ],
  },
  en: {
    entrada: 'I am an industrial engineer and I want to work in technology for art: seeing what heritage hides, organising it and showing it.',
    foto: 'Portrait', cv: 'CV download to come',
    bloques: [
      { titulo: 'Education', filas: [
        ['From September 2027', 'Master’s in asset management and BIM, University of Zaragoza'],
        ['In progress', 'Master’s in engineering research, University of Extremadura'],
        ['Degree', 'Industrial engineering and business administration'],
      ] },
      { titulo: 'Experience', prueba: true, filas: [
        ['2025, 2026', 'Internship at a sample engineering firm'],
        ['2024', 'Volunteering at a sample museum'],
      ] },
      { titulo: 'Tools', prueba: true, filas: [
        ['See', 'Photogrammetry, Gaussian Splatting, 3D printing'],
        ['Organise', 'Revit, databases, Python'],
        ['Show', 'Figma, web development, data visualisation'],
      ] },
      { titulo: 'Languages', prueba: true, filas: [['Spanish', 'Native'], ['English', 'Sample level']] },
    ],
  },
};

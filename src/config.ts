// Datos personales. DE PRUEBA: cambia los valores y pon `deprueba: false`.
export const persona = {
  nombre: 'Matilde',
  apellidos: 'Apellido Apellido',
  correo: 'matilde@example.com',
  linkedin: 'https://example.com/linkedin',
  deprueba: true,
};

/** Añade la carpeta base del sitio (en GitHub Pages no siempre es la raíz). */
export const ruta = (p: string) => `${import.meta.env.BASE_URL.replace(/\/$/, '')}/${p.replace(/^\//, '')}`;

export const colores = {
  granate: { fondo: '#490b0c', texto: '#ffffff' },
  azul: { fondo: '#a4bcd4', texto: '#1d120e' },
  espinaca: { fondo: '#909b4d', texto: '#1d120e' },
  amarillo: { fondo: '#f3e5c2', texto: '#1d120e' },
  tierra: { fondo: '#462e24', texto: '#ffffff' },
  java: { fondo: '#1d120e', texto: '#ffffff' },
} as const;

export const fecha = (d: Date, idioma = 'es') => d.toLocaleDateString(idioma === 'en' ? 'en-GB' : 'es-ES', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });

/** Series del blog. Se usan en el esquema y en el filtro. */
export const series = ['Lo que no se ve', 'Ordenar el pasado', 'Museos del futuro', 'Tartessos'] as const;

import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { series } from './config';

const proyectos = defineCollection({
  loader: glob({ pattern: '*/*.{md,mdx}', base: './src/content/proyectos' }),
  schema: ({ image }) =>
    z.object({
      titulo: z.string(),
      /** Nombre que va en la pestaña de la carpeta: corto. */
      pestana: z.string().max(34),
      orden: z.number(),
      tipo: z.enum(['Académico', 'Propuesta', 'En curso', 'Personal']),
      pasos: z.array(z.enum(['Ver', 'Ordenar', 'Mostrar'])),
      estado: z.string(),
      resumen: z.string(),
      color: z.enum(['granate', 'azul', 'espinaca', 'amarillo', 'tierra', 'java']),
      imagen: image().optional(),
      imagenAlt: z.string().optional(),
      credito: z.string().optional(),
    }),
});

const blog = defineCollection({
  loader: glob({ pattern: '*/*.{md,mdx}', base: './src/content/blog' }),
  schema: z.object({
    titulo: z.string(),
    fecha: z.coerce.date(),
    semana: z.number().int().min(1).max(53),
    series: z.array(z.enum(series)).min(1),
    resumen: z.string(),
    fuentes: z.array(z.object({ titulo: z.string(), url: z.url() })).default([]),
    /** true = la entrada aparece marcada como ejemplo. */
    ejemplo: z.boolean().default(false),
    /** true = no se publica (para revisarla antes). */
    borrador: z.boolean().default(false),
  }),
});

const textos = defineCollection({
  loader: glob({ pattern: '*/*.md', base: './src/content/textos' }),
  schema: z.object({ titulo: z.string(), provisional: z.boolean().default(false) }),
});

export const collections = { proyectos, blog, textos };

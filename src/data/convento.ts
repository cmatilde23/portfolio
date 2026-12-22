// Las ocho fases del caso del convento de las Trinitarias.
interface Ficha { nombre: string; hago: string; enseno: string }
export const fases: { es: Ficha; en: Ficha }[] = [
  { es: { nombre: 'Encargo', hago: 'Defino el cliente ficticio, lo que necesita y los límites.', enseno: 'Una ficha de una página.' },
    en: { nombre: 'Brief', hago: 'I define the fictional client, their needs and the limits.', enseno: 'A one-page brief.' } },
  { es: { nombre: 'Documentación', hago: 'Reúno las fuentes y marco cada dato como confirmado, dudoso o hipótesis.', enseno: 'Cronología y tabla de fuentes.' },
    en: { nombre: 'Research', hago: 'I gather the sources and mark each fact as confirmed, doubtful or a hypothesis.', enseno: 'Timeline and table of sources.' } },
  { es: { nombre: 'Análisis', hago: 'Estudio las fases de construcción, los espacios, los materiales y los daños visibles.', enseno: 'Planos por épocas y un modelo BIM sencillo.' },
    en: { nombre: 'Analysis', hago: 'I study the building phases, the spaces, the materials and the visible damage.', enseno: 'Plans by period and a simple BIM model.' } },
  { es: { nombre: 'Valoración', hago: 'Decido qué es intocable, qué se puede adaptar y qué se puede sustituir.', enseno: 'Plano de valores en tres colores.' },
    en: { nombre: 'Assessment', hago: 'I decide what is untouchable, what can be adapted and what can be replaced.', enseno: 'Plan of values in three colours.' } },
  { es: { nombre: 'Patrimonio contenido', hago: 'Hago el inventario de lo perdido, lo trasladado y lo conservado.', enseno: 'Fichas de las piezas y mapa de dispersión.' },
    en: { nombre: 'The art inside', hago: 'I list what was lost, what was moved and what is still there.', enseno: 'Records of the pieces and a map of where they went.' } },
  { es: { nombre: 'Usos', hago: 'Puntúo cada opción con criterios fijados antes: compatibilidad, reversibilidad, conservación, viabilidad y valor para la ciudad.', enseno: 'Matriz comparativa.' },
    en: { nombre: 'Uses', hago: 'I score each option against criteria set beforehand: compatibility, reversibility, conservation, viability and value for the city.', enseno: 'Comparison matrix.' } },
  { es: { nombre: 'Propuesta', hago: 'Diseño el programa, los recorridos, el clima y la accesibilidad del uso elegido.', enseno: 'Planos, dos o tres vistas y un antes y después.' },
    en: { nombre: 'Proposal', hago: 'I design the programme, the routes, the climate and the accessibility of the chosen use.', enseno: 'Plans, two or three views and a before and after.' } },
  { es: { nombre: 'Conservación', hago: 'Planteo el mantenimiento y el seguimiento del edificio.', enseno: 'Un plan breve, enlazado con la colección textil.' },
    en: { nombre: 'Conservation', hago: 'I plan the maintenance and monitoring of the building.', enseno: 'A short plan, linked to the textile collection.' } },
];

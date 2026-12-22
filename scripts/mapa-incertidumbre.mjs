// Dibuja el mapa de incertidumbre conceptual de los textiles.
// Regla: cuanto más oscura es una zona de la foto, peor la captaría un escáner.
// Uso: node scripts/mapa-incertidumbre.mjs
import sharp from 'sharp';

const foto = 'src/assets/proyectos/terciopelo.jpg';
const W = 1600, celda = 20;
const m = await sharp(foto).metadata();
const width = m.width - 40, height = m.height;
const base = await sharp(foto).extract({ left: 16, top: 0, width, height }).toBuffer();
const cols = W / celda, filas = Math.floor((W * height) / width / celda), H = filas * celda;

await sharp(base).resize(W, H).jpeg({ quality: 84 }).toFile('src/assets/obras/terciopelo-foto.jpg');

const { data, info } = await sharp(base).greyscale().resize(cols, filas).blur(1.1).raw().toBuffer({ resolveWithObject: true });
const luz = Array.from({ length: cols * filas }, (_, i) => data[i * info.channels]);
const orden = [...luz].sort((a, b) => a - b);
const inferido = orden[Math.floor(orden.length * 0.2)], dudoso = orden[Math.floor(orden.length * 0.42)];

let media = '', cruz = '', fondo = '';
luz.forEach((v, i) => {
  const x = (i % cols) * celda, y = Math.floor(i / cols) * celda, a = 4, b = celda - 4;
  if (v > dudoso) return;
  const t = `M${x + a} ${y + b}L${x + b} ${y + a}`;
  if (v > inferido) media += t;
  else { cruz += `${t}M${x + a} ${y + a}L${x + b} ${y + b}`; fondo += `M${x} ${y}h${celda}v${celda}h-${celda}z`; }
});
const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}"><rect width="100%" height="100%" fill="#fff" opacity=".62"/><path d="${fondo}" fill="#f3e5c2"/><g fill="none" stroke-linecap="round" stroke-width="3.4"><path d="${media}" stroke="#5f6b1f"/><path d="${cruz}" stroke="#490b0c"/></g></svg>`;
await sharp(base).resize(W, H).composite([{ input: Buffer.from(svg) }]).png({ palette: true, quality: 90 }).toFile('src/assets/obras/terciopelo-incertidumbre.png');

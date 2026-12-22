"""Pruebas de la comprobación de copia. Ejecuta: python -m unittest discover scripts/weekly_post"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from copia import Fuente, comprueba, cuenta_palabras  # noqa: E402

CFG = {'palabras_seguidas': 12, 'palabras_cita': 15, 'citas_por_fuente': 1}
AJENO = Fuente('Autor', 'La reflectografía infrarroja permite ver el dibujo subyacente que el pintor trazó antes de aplicar las capas de color sobre la tabla preparada.', False)
PROPIO = Fuente('tus notas', 'Me interesa usar esto en Capas para enseñar los arrepentimientos del pintor a cualquier visitante del museo.', True)


class Copia(unittest.TestCase):
    def test_marca_12_palabras_seguidas(self):
        md = 'Leí que el infrarrojo permite ver el dibujo subyacente que el pintor trazó antes de aplicar las capas de color, y me encantó.'
        inf = comprueba(md, [AJENO], CFG, 0, 0)
        self.assertEqual(len(inf.coincidencias), 1)
        self.assertGreaterEqual(inf.coincidencias[0]['palabras'], 12)

    def test_ignora_tildes_y_mayusculas(self):
        md = 'LA REFLECTOGRAFIA INFRARROJA PERMITE VER EL DIBUJO SUBYACENTE QUE EL PINTOR TRAZO ANTES DE APLICAR.'
        self.assertTrue(comprueba(md, [AJENO], CFG, 0, 0).coincidencias)

    def test_11_palabras_no_salta(self):
        md = 'Dice que permite ver el dibujo subyacente que el pintor trazó antes, y punto.'
        self.assertFalse(comprueba(md, [AJENO], CFG, 0, 0).coincidencias)

    def test_cita_corta_valida(self):
        md = 'Como escribe el autor, «permite ver el dibujo subyacente que el pintor trazó».'
        inf = comprueba(md, [AJENO], CFG, 0, 0)
        self.assertFalse(inf.falla)
        self.assertEqual(inf.citas[0]['fuente'], 'Autor')

    def test_cita_larga_falla(self):
        md = '«La reflectografía infrarroja permite ver el dibujo subyacente que el pintor trazó antes de aplicar las capas»'
        self.assertTrue(comprueba(md, [AJENO], CFG, 0, 0).errores_citas)

    def test_dos_citas_de_la_misma_fuente(self):
        md = '«permite ver el dibujo subyacente» y luego «antes de aplicar las capas de color».'
        self.assertTrue(comprueba(md, [AJENO], CFG, 0, 0).errores_citas)

    def test_cita_inventada_avisa(self):
        md = 'Dijo «esto no lo dijo nunca nadie en ningún sitio».'
        self.assertTrue(comprueba(md, [AJENO], CFG, 0, 0).avisos_citas)

    def test_textos_propios_no_fallan(self):
        md = 'Me interesa usar esto en Capas para enseñar los arrepentimientos del pintor a cualquier visitante del museo.'
        inf = comprueba(md, [PROPIO], CFG, 0, 0)
        self.assertFalse(inf.falla)
        self.assertTrue(inf.propias)

    def test_longitud(self):
        self.assertTrue(comprueba('Muy corta.', [], CFG, 600, 900).errores_longitud)
        self.assertEqual(cuenta_palabras('Hola [mundo](https://a.b/c) **bonito**'), 3)


if __name__ == '__main__':
    unittest.main()

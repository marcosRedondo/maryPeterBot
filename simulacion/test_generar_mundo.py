"""Pruebas del mapa y del generador sin instalar Webots."""

import copy
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import generar_mundo as gm


class PruebasMapa(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mapa = json.loads((gm.BASE / "mapa.json").read_text(encoding="utf-8"))
        cls.vista = json.loads((gm.BASE / "vista.json").read_text(encoding="utf-8"))

    def test_mapa_valido_y_geometrias(self):
        gm.validar(self.mapa)
        formas = {e["geometria"]["forma"] for e in self.mapa["elementos"]}
        self.assertTrue({"circulo", "linea", "poligono"} <= formas)
        rectangulo = {"forma": "rectangulo", "origen": [1, 2], "tamano": [3, 4]}
        gm.validar_geometria(rectangulo)
        self.assertEqual(abs(gm.area(gm.poligono(rectangulo))), 12)
        for e in self.mapa["elementos"]:
            with self.subTest(elemento=e["id"]):
                g = e["geometria"]
                if g["forma"] == "linea":
                    figuras = [gm.corredor([a, b], g["ancho"])
                               for a, b in zip(g["puntos"], g["puntos"][1:])]
                else:
                    figuras = [gm.poligono(g)]
                for ps in figuras:
                    area = sum(abs(gm.cruz(ps[a], ps[b], ps[c])) / 2
                               for a, b, c in gm.triangulos(ps))
                    self.assertAlmostEqual(area, abs(gm.area(ps)))

    def test_unidades_y_datos_obligatorios(self):
        for cambio in (lambda m: m.update(unidades="cm"),
                       lambda m: m["elementos"][0].pop("id"),
                       lambda m: m["elementos"][0].pop("origen"),
                       lambda m: m["elementos"][0]["geometria"].pop("puntos"),
                       lambda m: m["elementos"][2]["geometria"].update(ancho=-1)):
            m = copy.deepcopy(self.mapa)
            cambio(m)
            with self.assertRaises(ValueError):
                gm.generar(m)

    def test_poligono_autointersectado(self):
        with self.assertRaises(ValueError):
            gm.validar_geometria({"forma": "poligono", "puntos": [[0, 0], [3, 3], [0, 3], [2, 0]]})

    def test_camino_continuo_y_anchura(self):
        g = next(e["geometria"] for e in self.mapa["elementos"] if e["id"] == "rampa")
        self.assertEqual(g["ancho"], 1.5)
        ps = g["puntos"]
        for lado in (-1, 1):
            borde = gm.desplazar_linea(ps, lado * g["ancho"] / 2)
            for a, b, c, d in zip(ps, ps[1:], borde, borde[1:]):
                distancia = abs(gm.cruz(a, b, c)) / math.dist(a, b)
                self.assertAlmostEqual(distancia, 0.75)
                self.assertAlmostEqual(abs(gm.cruz(a, b, d)) / math.dist(a, b), 0.75)
        zonas = {z["id"]: z["contorno"]["puntos"] for z in self.mapa["zonas"]}
        self.assertTrue(gm.dentro(ps[0], zonas["superior"]))
        self.assertTrue(gm.dentro(ps[-1], zonas["inferior"]))
        self.assertTrue(all(gm.dentro(p, zonas["inferior"]) or gm.dentro(p, zonas["superior"]) for p in ps))

    def test_separacion_y_bordes_abiertos(self):
        elementos = {e["id"]: e for e in self.mapa["elementos"]}
        g = elementos["rampa"]["geometria"]
        muro = elementos["muro-separacion"]
        self.assertEqual(muro["paso"], "rampa")
        a, b = muro["geometria"]["puntos"]
        corredor = gm.corredor(g["puntos"], g["ancho"] + 2 * g["espesor_bordes"]
                               + muro["geometria"]["ancho"])
        partes = gm.recortar_segmento(a, b, corredor)
        self.assertEqual(len(partes), 2)
        self.assertEqual(partes[0][0], a)
        self.assertLess(math.dist(partes[-1][1], b), 1e-8)
        for c, d in partes:
            medio = [(c[0]+d[0])/2, (c[1]+d[1])/2]
            self.assertFalse(gm.dentro(medio, corredor))
        # Los bordes recorren el camino y no incluyen tapas en sus entradas.
        for lado in (-1, 1):
            borde = gm.desplazar_linea(g["puntos"], lado * (g["ancho"]/2 + g["espesor_bordes"]))
            self.assertEqual(len(borde), len(g["puntos"]))
        mundo = gm.generar(self.mapa)
        for lado in (-1, 1):
            self.assertEqual(mundo.count(f'name "Camino plano de conexión borde {lado}"'), 1)

    def test_cerramiento_cubre_los_limites(self):
        def arista(a, b):
            return frozenset((tuple(a), tuple(b)))

        limites = []
        for zona in self.mapa["zonas"]:
            ps = zona["contorno"]["puntos"]
            limites.extend(arista(a, b) for a, b in zip(ps, ps[1:] + ps[:1]))
        compartidos = {a for a in limites if limites.count(a) == 2}
        exteriores = {a for a in limites if limites.count(a) == 1}
        elementos = {e["id"]: e for e in self.mapa["elementos"]}
        for nombre, esperadas in (("cerramiento", exteriores), ("muro-separacion", compartidos)):
            ps = elementos[nombre]["geometria"]["puntos"]
            self.assertEqual({arista(a, b) for a, b in zip(ps, ps[1:])}, esperadas)

    def test_mundo_determinista_y_cambio_de_dimension(self):
        mundo = gm.generar(self.mapa, self.vista)
        self.assertEqual(mundo, gm.generar(self.mapa, self.vista))
        self.assertNotIn("solid FALSE", mundo)
        self.assertEqual(mundo, (gm.BASE / "mundos" / "terreno.wbt").read_text(encoding="utf-8"))
        m = copy.deepcopy(self.mapa)
        caseta = next(e for e in m["elementos"] if e["id"] == "caseta")
        for punto in caseta["geometria"]["puntos"]:
            punto[0] += 1
        self.assertNotEqual(mundo, gm.generar(m, self.vista))

    def test_sombra_elevada_sin_colision(self):
        sombra = next(e for e in self.mapa["elementos"] if e["id"] == "arbol-vecino")
        self.assertEqual(sombra["tipo"], "sombra")
        self.assertEqual(sombra["altura_base"], 2)
        mundo = gm.generar(self.mapa, self.vista)
        bloque = next(b for b in mundo.splitlines() if 'name "Árbol de la huerta vecina"' in b)
        self.assertNotIn("boundingObject", bloque)
        self.assertIn("castShadows TRUE", mundo)
        mapa = copy.deepcopy(self.mapa)
        next(e for e in mapa["elementos"] if e["id"] == "arbol-vecino").pop("altura_base")
        with self.assertRaises(ValueError):
            gm.generar(mapa)

    def test_vista_invalida(self):
        with self.assertRaises(ValueError):
            gm.generar(self.mapa, {"posicion": [0, 0, 1]})

    def test_error_no_sobrescribe_salida(self):
        with tempfile.TemporaryDirectory() as carpeta:
            mapa = Path(carpeta) / "invalido.json"
            salida = Path(carpeta) / "mundo.wbt"
            mapa.write_text('{"unidades":"cm"}', encoding="utf-8")
            salida.write_text("anterior", encoding="utf-8")
            proceso = subprocess.run([sys.executable, str(gm.BASE / "generar_mundo.py"),
                                      "--mapa", str(mapa), "--salida", str(salida)],
                                     capture_output=True, text=True)
            self.assertNotEqual(proceso.returncode, 0)
            self.assertEqual(salida.read_text(encoding="utf-8"), "anterior")

    def test_lectura_independiente(self):
        # El mapa es JSON ordinario, sin importar módulos del simulador.
        self.assertEqual(self.mapa["ejes"], ["x", "y"])
        self.assertEqual(len(self.mapa["zonas"]), 2)
        self.assertTrue(all(e["origen"] == "estimacion" for e in self.mapa["elementos"]))


if __name__ == "__main__":
    unittest.main()

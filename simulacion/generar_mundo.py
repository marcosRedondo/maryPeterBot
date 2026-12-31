"""Genera un mundo de Webots desde un mapa métrico independiente."""

import argparse
import json
import math
from pathlib import Path
import tempfile


BASE = Path(__file__).resolve().parent
EPS = 1e-8
TIPOS = {"trabajo", "transitable", "obstaculo", "prohibida", "acceso", "conexion", "sombra"}


def numero(valor):
    return type(valor) in (int, float) and math.isfinite(valor)


def punto(p):
    return isinstance(p, list) and len(p) == 2 and all(numero(v) for v in p)


def cruz(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def area(puntos):
    return sum(a[0] * b[1] - b[0] * a[1]
               for a, b in zip(puntos, puntos[1:] + puntos[:1])) / 2


def interseccion(a, b, c, d):
    """Parámetro del cruce de AB con CD, si existe un cruce no paralelo."""
    ux, uy = b[0] - a[0], b[1] - a[1]
    vx, vy = d[0] - c[0], d[1] - c[1]
    den = ux * vy - uy * vx
    if abs(den) < EPS:
        return None
    dx, dy = c[0] - a[0], c[1] - a[1]
    t = (dx * vy - dy * vx) / den
    s = (dx * uy - dy * ux) / den
    return t if -EPS <= t <= 1 + EPS and -EPS <= s <= 1 + EPS else None


def dentro(p, poligono):
    resultado = False
    for a, b in zip(poligono, poligono[1:] + poligono[:1]):
        if (a[1] > p[1]) != (b[1] > p[1]):
            if p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]:
                resultado = not resultado
    return resultado


def desplazar_linea(puntos, distancia):
    """Paralela con uniones a inglete, sin cerrar los extremos."""
    normales = []
    for a, b in zip(puntos, puntos[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]
        largo = math.hypot(dx, dy)
        if largo < EPS:
            raise ValueError("La línea contiene un segmento de longitud cero")
        normales.append((-dy / largo, dx / largo))
    salida = []
    for i, p in enumerate(puntos):
        if i == 0:
            nx, ny = normales[0]
        elif i == len(puntos) - 1:
            nx, ny = normales[-1]
        else:
            a, b = normales[i - 1], normales[i]
            den = 1 + a[0] * b[0] + a[1] * b[1]
            if den < EPS:
                raise ValueError("La línea contiene un giro de 180 grados")
            nx, ny = (a[0] + b[0]) / den, (a[1] + b[1]) / den
        salida.append([p[0] + distancia * nx, p[1] + distancia * ny])
    return salida


def corredor(puntos, ancho):
    return (desplazar_linea(puntos, ancho / 2)
            + list(reversed(desplazar_linea(puntos, -ancho / 2))))


def recortar_segmento(a, b, hueco):
    """Devuelve las partes de AB exteriores al polígono del hueco."""
    cortes = [0.0, 1.0]
    for c, d in zip(hueco, hueco[1:] + hueco[:1]):
        t = interseccion(a, b, c, d)
        if t is not None:
            cortes.append(max(0, min(1, t)))
    cortes = sorted(set(cortes))

    def en(t):
        return [a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])]

    return [(en(s), en(t)) for s, t in zip(cortes, cortes[1:])
            if t - s > EPS and not dentro(en((s + t) / 2), hueco)]


def validar_geometria(g):
    if not isinstance(g, dict):
        raise ValueError("Geometría ausente o inválida")
    forma = g.get("forma")
    if forma == "rectangulo":
        if not punto(g.get("origen")) or not punto(g.get("tamano")) or min(g["tamano"]) <= 0:
            raise ValueError("Rectángulo inválido")
    elif forma == "circulo":
        if not punto(g.get("centro")) or not numero(g.get("radio")) or g["radio"] <= 0:
            raise ValueError("Círculo inválido")
    elif forma in ("linea", "poligono"):
        ps = g.get("puntos")
        if not isinstance(ps, list) or len(ps) < (2 if forma == "linea" else 3) or not all(punto(p) for p in ps):
            raise ValueError("Lista de puntos inválida")
        if any(a == b for a, b in zip(ps, ps[1:])):
            raise ValueError("Puntos consecutivos iguales")
        if forma == "linea":
            if not numero(g.get("ancho")) or g["ancho"] <= 0:
                raise ValueError("La línea necesita ancho positivo")
            desplazar_linea(ps, g["ancho"] / 2)
        else:
            if ps[0] == ps[-1] or abs(area(ps)) < EPS:
                raise ValueError("Polígono degenerado")
            n = len(ps)
            for i in range(n):
                for j in range(i + 1, n):
                    if j == i + 1 or (i == 0 and j == n - 1):
                        continue
                    if interseccion(ps[i], ps[(i + 1) % n], ps[j], ps[(j + 1) % n]) is not None:
                        raise ValueError("El polígono se cruza consigo mismo")
    else:
        raise ValueError(f"Forma desconocida: {forma}")


def validar(mapa):
    if not isinstance(mapa, dict) or mapa.get("version") != 1 or mapa.get("unidades") != "m" or mapa.get("ejes") != ["x", "y"]:
        raise ValueError("Se requiere versión 1, unidades m y ejes locales x, y")
    zonas, elementos = mapa.get("zonas"), mapa.get("elementos")
    if not isinstance(zonas, list) or not zonas or not isinstance(elementos, list):
        raise ValueError("Se requieren listas de zonas y elementos")
    ids = set()
    zonas_id = set()
    for zona in zonas:
        if not isinstance(zona, dict) or not isinstance(zona.get("id"), str) or not zona["id"] or not zona.get("nombre"):
            raise ValueError("Zona sin identificador o nombre")
        if zona["id"] in ids:
            raise ValueError("Identificador de zona repetido")
        ids.add(zona["id"])
        zonas_id.add(zona["id"])
        if zona.get("origen") not in ("estimacion", "medida"):
            raise ValueError("Origen de zona inválido")
        validar_geometria(zona.get("contorno"))
    por_id = {}
    for e in elementos:
        if not isinstance(e, dict) or not isinstance(e.get("id"), str) or not e["id"] or not e.get("nombre"):
            raise ValueError("Elemento sin identificador o nombre")
        if e["id"] in ids:
            raise ValueError(f"Identificador repetido: {e['id']}")
        ids.add(e["id"])
        por_id[e["id"]] = e
        if e.get("zona") not in zonas_id | {"conexion"} or e.get("tipo") not in TIPOS or e.get("origen") not in ("estimacion", "medida"):
            raise ValueError(f"Metadatos inválidos: {e['id']}")
        validar_geometria(e.get("geometria"))
        if e["tipo"] == "sombra":
            if (not numero(e.get("altura_base")) or e["altura_base"] < 0
                    or not numero(e.get("altura")) or e["altura"] <= 0):
                raise ValueError("La sombra requiere altura base y altura válidas")
        if e["tipo"] == "conexion":
            g = e["geometria"]
            if g["forma"] != "linea" or not numero(g.get("espesor_bordes")) or g["espesor_bordes"] <= 0:
                raise ValueError("La conexión requiere línea y espesor de bordes positivo")
    for e in elementos:
        if "paso" in e:
            paso = por_id.get(e["paso"])
            if e["tipo"] != "obstaculo" or e["geometria"]["forma"] != "linea" or not paso or paso["tipo"] != "conexion":
                raise ValueError("Referencia de paso inválida")
    for medida in mapa.get("mediciones", []):
        if (not isinstance(medida, dict) or medida.get("elemento") not in ids
                or not medida.get("dimension") or not numero(medida.get("valor"))
                or medida["valor"] <= 0 or not medida.get("fecha")):
            raise ValueError("Medición inválida")


def poligono(g):
    forma = g["forma"]
    if forma == "poligono":
        return g["puntos"]
    if forma == "rectangulo":
        x, y = g["origen"]
        w, h = g["tamano"]
        return [[x, y], [x + w, y], [x + w, y + h], [x, y + h]]
    if forma == "circulo":
        x, y = g["centro"]
        return [[x + g["radio"] * math.cos(i * math.tau / 24),
                 y + g["radio"] * math.sin(i * math.tau / 24)] for i in range(24)]
    return corredor(g["puntos"], g["ancho"])


def triangulos(ps):
    """Triangulación por recorte de orejas para polígonos simples."""
    indices = list(range(len(ps)))
    if area(ps) < 0:
        indices.reverse()
    resultado = []
    while len(indices) > 3:
        for i, b in enumerate(indices):
            a, c = indices[i - 1], indices[(i + 1) % len(indices)]
            if cruz(ps[a], ps[b], ps[c]) <= EPS:
                continue
            if any(cruz(ps[a], ps[b], ps[k]) >= -EPS
                   and cruz(ps[b], ps[c], ps[k]) >= -EPS
                   and cruz(ps[c], ps[a], ps[k]) >= -EPS
                   for k in indices if k not in (a, b, c)):
                continue
            resultado.append([a, b, c])
            del indices[i]
            break
        else:
            raise ValueError("No se pudo triangular el polígono")
    resultado.append(indices)
    return resultado


def fmt(n):
    return f"{n:.6f}".rstrip("0").rstrip(".") if abs(n) >= 0.0000005 else "0"


def vector(v):
    return " ".join(fmt(x) for x in v)


def apariencia(color):
    return f"PBRAppearance {{ baseColor {vector(color)} roughness 1 metalness 0 }}"


def superficie(ps, z, color):
    caras = triangulos(ps)
    puntos = ", ".join(vector([x, y, z]) for x, y in ps)
    indices = " ".join(" ".join(map(str, t)) + " -1" for t in caras)
    return (f"Shape {{ appearance {apariencia(color)} geometry IndexedFaceSet {{ "
            f"coord Coordinate {{ point [ {puntos} ] }} coordIndex [ {indices} ] }} }}")


def caja_segmento(a, b, ancho, altura, color, nombre, base=0):
    largo = math.dist(a, b)
    if largo < EPS:
        return ""
    centro = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, base + altura / 2]
    angulo = math.atan2(b[1] - a[1], b[0] - a[0])
    return (f"Solid {{ translation {vector(centro)} rotation 0 0 1 {fmt(angulo)} "
            f"name {json.dumps(nombre, ensure_ascii=False)} children [ Shape {{ "
            f"appearance {apariencia(color)} geometry Box {{ size {vector([largo, ancho, altura])} }} "
            f"}} ] boundingObject Box {{ size {vector([largo, ancho, altura])} }} }}")


def prolongar(a, b, margen):
    largo = math.dist(a, b)
    if largo < EPS:
        raise ValueError("Segmento vacío")
    dx, dy = (b[0] - a[0]) * margen / largo, (b[1] - a[1]) * margen / largo
    return [a[0] - dx, a[1] - dy], [b[0] + dx, b[1] + dy]


def solido_poligono(ps, altura, color, nombre, base=0, colision=True):
    if area(ps) < 0:
        ps = list(reversed(ps))
    n = len(ps)
    tris = triangulos(ps)
    caras = [list(reversed(t)) for t in tris] + [[i + n for i in t] for t in tris]
    caras += [[i, (i + 1) % n, (i + 1) % n + n, i + n] for i in range(n)]
    puntos = ", ".join(vector([x, y, z]) for z in (base, base + altura) for x, y in ps)
    indices = " ".join(" ".join(map(str, f)) + " -1" for f in caras)
    malla = (f"IndexedFaceSet {{ coord Coordinate {{ point [ {puntos} ] }} "
             f"coordIndex [ {indices} ] convex FALSE }}")
    limites = f" boundingObject {malla}" if colision else ""
    return (f"Solid {{ name {json.dumps(nombre, ensure_ascii=False)} children [ Shape {{ "
            f"appearance {apariencia(color)} geometry {malla} }} ]{limites} }}")


def generar(mapa, vista=None):
    validar(mapa)
    colores = {"trabajo": (0.32, 0.57, 0.25), "transitable": (0.55, 0.63, 0.35),
               "conexion": (0.76, 0.57, 0.29), "prohibida": (0.18, 0.58, 0.76),
               "acceso": (0.94, 0.78, 0.22), "obstaculo": (0.48, 0.36, 0.24)}
    elementos = mapa["elementos"]
    por_id = {e["id"]: e for e in elementos}
    puntos = [p for z in mapa["zonas"] for p in poligono(z["contorno"])]
    for e in elementos:
        puntos.extend(poligono(e["geometria"]))
    xmin, xmax = min(p[0] for p in puntos) - 4, max(p[0] for p in puntos) + 4
    ymin, ymax = min(p[1] for p in puntos) - 4, max(p[1] for p in puntos) + 4
    cx, cy = (xmin + xmax) / 2, (ymin + ymax) / 2
    posicion = [cx, cy, max(xmax-xmin, ymax-ymin) * 1.5]
    orientacion = [-0.57735, 0.57735, 0.57735, 2.094395]
    campo = 1.2
    if vista is not None:
        posicion = vista.get("posicion")
        orientacion = vista.get("orientacion")
        campo = vista.get("campo_vision")
        if (not isinstance(posicion, list) or len(posicion) != 3 or not all(map(numero, posicion))
                or not isinstance(orientacion, list) or len(orientacion) != 4
                or not all(map(numero, orientacion)) or math.hypot(*orientacion[:3]) < EPS
                or not numero(campo) or not 0 < campo < math.pi):
            raise ValueError("Vista inválida")
    salida = ["#VRML_SIM R2025a utf8", 'WorldInfo { coordinateSystem "ENU" basicTimeStep 32 }',
              f"Viewpoint {{ position {vector(posicion)} orientation {vector(orientacion)} "
              f"fieldOfView {fmt(campo)} }}",
              "Background { skyColor [ 0.75 0.84 0.92 ] }",
              "DirectionalLight { direction -0.3 -0.4 -1 intensity 1"
              + (" castShadows TRUE" if any(e["tipo"] == "sombra" for e in elementos) else "") + " }",
              caja_segmento([xmin, cy], [xmax, cy], ymax-ymin, 0.1, (0.47, 0.49, 0.41), "Suelo", -0.1)]
    for z in mapa["zonas"]:
        salida.append(superficie(poligono(z["contorno"]), 0.002, (0.39, 0.52, 0.30)))
    orden = {"trabajo": 0, "transitable": 1, "acceso": 2, "conexion": 3, "prohibida": 4, "obstaculo": 5, "sombra": 6}
    for e in sorted(elementos, key=lambda x: orden[x["tipo"]]):
        g, tipo, nombre = e["geometria"], e["tipo"], e["nombre"]
        color = colores.get(tipo, colores["obstaculo"])
        if tipo == "sombra":
            salida.append(solido_poligono(poligono(g), e["altura"], color, nombre,
                                          e["altura_base"], colision=False))
        elif tipo == "conexion":
            salida.append(superficie(poligono(g), 0.04, color))
            for lado in (-1, 1):
                interior = desplazar_linea(g["puntos"], lado * g["ancho"] / 2)
                exterior = desplazar_linea(g["puntos"], lado * (g["ancho"] / 2 + g["espesor_bordes"]))
                salida.append(solido_poligono(interior + list(reversed(exterior)), 0.45,
                                              colores["obstaculo"], nombre + f" borde {lado}"))
        elif tipo == "obstaculo":
            if g["forma"] == "linea":
                segmentos = list(zip(g["puntos"], g["puntos"][1:]))
                if "paso" in e:
                    paso = por_id[e["paso"]]["geometria"]
                    hueco = corredor(paso["puntos"], paso["ancho"] + 2 * paso["espesor_bordes"] + g["ancho"])
                    segmentos = [s for a, b in segmentos for s in recortar_segmento(a, b, hueco)]
                for i, (a, b) in enumerate(segmentos):
                    a, b = prolongar(a, b, g["ancho"] / 2)
                    salida.append(caja_segmento(a, b, g["ancho"], 0.65, color, nombre + f" {i + 1}"))
            else:
                altura = 1.8 if nombre in ("Caseta", "Invernadero", "Pérgola con parra") else 1.2
                salida.append(solido_poligono(poligono(g), altura, color, nombre))
        else:
            salida.append(superficie(poligono(g), 0.05 if tipo == "prohibida" else 0.01, color))
    return "\n".join(salida) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mapa", type=Path, default=BASE / "mapa.json")
    parser.add_argument("--salida", type=Path, default=BASE / "mundos" / "terreno.wbt")
    parser.add_argument("--vista", type=Path, help="Vista inicial opcional en JSON")
    args = parser.parse_args()
    try:
        ruta_vista = args.vista
        if ruta_vista is None and args.mapa.resolve() == BASE / "mapa.json":
            ruta_vista = BASE / "vista.json"
        vista = json.loads(ruta_vista.read_text(encoding="utf-8")) if ruta_vista else None
        mundo = generar(json.loads(args.mapa.read_text(encoding="utf-8")), vista)
        args.salida.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                         dir=args.salida.parent, delete=False) as archivo:
            temporal = Path(archivo.name)
            archivo.write(mundo)
        temporal.replace(args.salida)
    except (ValueError, OSError, TypeError, KeyError) as error:
        parser.exit(1, f"Error: {error}\n")
    print(f"Mundo generado: {args.salida}")


if __name__ == "__main__":
    main()

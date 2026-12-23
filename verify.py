"""Verify the 64 cube packings with exact integers and fractions (Python 3.9+).
The witness coordinates are scaled by sqrt(2) for octahedra or 2*sqrt(2)
for tetrahedra. Each row has three center coordinates divided by D and
an integer quaternion (w,x,y,z) giving an exact rational rotation.
The CSV records the historical comparison, not a proof of optimality.
"""
import csv
import json
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from math import isqrt

D = 10**14

def resta(a,b):
    return tuple(x-y for x,y in zip(a,b))

def cruz(a,b):
    x,y,z = a
    u,v,w = b
    return y*w-z*v, z*u-x*w, x*v-y*u

def punto(a,b):
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]

def pieza(fila, kind):
    # Tanto los vertices como los ejes se representan por enteros.
    # Todos los vertices de una pieza comparten un denominador.
    w,x,y,z = fila[3:]
    k = w*w+x*x+y*y+z*z
    if not k:
        raise ValueError("Cuaternion nulo")
    base = [(k-2*(y*y+z*z), 2*(x*y+w*z), 2*(x*z-w*y)),
            (2*(x*y-w*z), k-2*(x*x+z*z), 2*(y*z+w*x)),
            (2*(x*z+w*y), 2*(y*z-w*x), k-2*(x*x+y*y))]
    den = D*k
    if kind == "tet":
        caras = [tuple(i*a+j*b+i*j*c for a,b,c in zip(*base))
                 for i in (-1,1) for j in (-1,1)]
        aristas = [resta(a,b) for a,b in combinations(caras,2)]
        if any(punto(d,d)!=8*k*k for d in aristas):
            raise ValueError("Irregular tetrahedron")
        vertices = [tuple(k*c+D*v for c,v in zip(fila[:3],u)) for u in caras]
        return vertices, den, caras, aristas
    vertices = [tuple(k*c + signo*D*v for c,v in zip(fila[:3],u))
                for u in base for signo in (1,-1)]
    # 12 aristas de longitud sqrt(2), tres diagonales de longitud 2.
    dist = [resta(a,b) for a,b in combinations(vertices,2)]
    if sorted(punto(d,d) for d in dist) != [2*den*den]*12 + [4*den*den]*3:
        raise ValueError("Pieza irregular")
    caras = [tuple(a+s*b+t*c for a,b,c in zip(*base))
             for s in (-1,1) for t in (-1,1)]
    aristas = [tuple(x+s*y for x,y in zip(a,b))
               for a,b in combinations(base,2) for s in (-1,1)]
    return vertices, den, caras, aristas

def separados(p,q):
    # Un eje con proyecciones disjuntas certifica un plano separador.
    v,d,f,e = p
    u,h,g,r = q
    for eje in f+g+[cruz(a,b) for a in e for b in r]:
        if not any(eje):
            continue
        a = [punto(eje,x) for x in v]
        b = [punto(eje,x) for x in u]
        if max(a)*h < min(b)*d or max(b)*d < min(a)*h:
            return True
    return False


def verify(kind, n, rows):
    if kind not in ("tet", "oct") or len(rows) != n:
        raise ValueError("Unexpected packing")
    pieces = [pieza(r,kind) for r in rows]
    for i,j in combinations(range(n),2):
        if not separados(pieces[i],pieces[j]):
            raise ValueError(f"{kind} {n}: cannot separate {i+1}, {j+1}")
    widths = []
    for axis in range(3):
        points = [F(v[axis],d) for vs,d,_,_ in pieces for v in vs]
        widths.append(max(points)-min(points))
    side2 = max(widths)**2 / (8 if kind=="tet" else 2)
    scale = 10**9
    upper = isqrt(side2.numerator*scale**2 // side2.denominator)+1
    return f"{upper//scale}.{upper%scale:09d}"


def main():
    root = Path(__file__).resolve().parent
    data = json.loads((root / "witnesses.json").read_text("utf8"))
    count = pairs = improvements = 0
    with (root / "results.csv").open(encoding="utf8",newline="") as file:
        for record in csv.DictReader(file):
            kind,n = record["kind"],int(record["n"])
            if kind in ("tri", "tricosqu", "tricovcir", "sqcovcir"):
                continue  # Covering is a different problem.
            upper = verify(kind,n,data.pop(f"{kind}_{n}"))
            if upper != record["verified_upper"]:
                raise ValueError(f"{kind} {n}: unexpected bound {upper}")
            if record["previous_side"]:
                if F(upper) >= F(record["previous_side"]):
                    raise ValueError(f"{kind} {n}: not an improvement")
                improvements += 1
            count += 1
            pairs += n*(n-1)//2
            print(f"{kind} {n:2d}   s < {upper}")
    if data or count!=64 or improvements!=24:
        raise ValueError("Unexpected number of cases")
    print(f"{count} packings, {pairs} separated pairs, {improvements} improvements.")


if __name__=="__main__":
    main()

"""Vérifie la conformité entre la police, le manifeste des fonds et la doc (lecture seule).

Usage (Python ordinaire) :
    python -I S/conformite.py [<grehartker>]      dossier du dépôt grehartker (défaut : $GREHARTKER)

Contrôles :
- doc (doc/grehartker.tex) : chaque glyphe encodé de la police a sa ligne et inversement ; pas de
  doublon ; ordre des lignes (tri par codes de caractères) ; le code NABC de \\hneume correspond
  au nom (- pour N, > pour B, ! pour E, ~ pour T) ;
- manifeste (fonds.tsv) : glyphe présent dans la police, pas de doublon, champs numériques ;
  source cohérente avec le commentaire « Hartker … boite … » du glyphe s'il y en a un ;
- doc et manifeste : une source « SG<ms> p. <page> » de la doc correspond au fond du manifeste
  (même manuscrit, même page) ; un glyphe « Composed synthetically » ou « Carried over from
  gregall » n'a pas de fond ; un glyphe sourcé dans la doc sans fond est signalé.
Code de sortie 1 s'il y a au moins une erreur.
"""
import csv
import os
import re
import sys

CHAR = re.compile(r"^StartChar: (\S+)\r?\nEncoding: (-?\d+) (-?\d+) .*?^EndChar", re.S | re.M)
SRC = re.compile(r"Hartker (csg-\d+) p\. (\d+), boite (\d+),(\d+),(\d+),(\d+)")
ROW = re.compile(r"^\\texttt\{([^}]*)\} & \\hneume\{([^}]*)\} & (.*?)\\\\\s*$")
SG = re.compile(r"^SG(\d+) p\. (\d+)")
SANS_FOND = ("Composed synthetically", "Carried over from gregall", "Manual ligature", "Original design", "Not yet drawn")
NUM = ["x", "y", "w", "h", "gauche", "haut", "echelle"]


def police(path):
    """Glyphes encodés (point de code Unicode ou zone privée) -> commentaire."""
    with open(path, encoding="latin-1") as fh:
        text = fh.read()
    out = {}
    for m in CHAR.finditer(text):
        if int(m.group(3)) < 0 or m.group(1) == "space":   # glyphes techniques non codés (orpi…)
            continue
        src = SRC.findall(m.group(0))
        out[m.group(1)] = src[-1] if src else None
    return out


def code_vers_nom(code):
    return code.replace("~", "T").replace("-", "N").replace(">", "B").replace("!", "E")


def main(root):
    err, att = [], []
    glyphes = police(os.path.join(root, "grehartker.sfd"))

    doc, ordre = {}, []
    with open(os.path.join(root, "doc", "grehartker.tex"), encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            m = ROW.match(line)
            if not m:
                if line.startswith("\\texttt{") and "\\hneume" in line:
                    err.append("doc l.%d : ligne illisible : %s" % (n, line.strip()))
                continue
            nom, code, src = m.groups()
            if nom in doc:
                err.append("doc l.%d : %s en double" % (n, nom))
            doc[nom] = (n, src.strip())
            ordre.append(nom)
            if code_vers_nom(code) != nom:
                err.append("doc l.%d : %s, code NABC %s (attendu pour ce nom : %s)" % (n, nom, code, nom))
    for a, b in zip(ordre, ordre[1:]):
        if a > b:
            att.append("doc : ordre, %s (l.%d) avant %s (l.%d)" % (a, doc[a][0], b, doc[b][0]))
    for g in sorted(set(glyphes) - set(doc)):
        err.append("doc : %s est dans la police mais pas dans la doc" % g)
    for g in sorted(set(doc) - set(glyphes)):
        err.append("doc l.%d : %s n'est pas dans la police" % (doc[g][0], g))

    fonds = {}
    with open(os.path.join(root, "fonds.tsv"), encoding="utf-8") as fh:
        for n, r in enumerate(csv.DictReader(fh, delimiter="\t"), 2):
            g = r["glyphe"]
            if g in fonds:
                err.append("fonds l.%d : %s en double" % (n, g))
            fonds[g] = (n, r)
            try:
                [float(r[k]) for k in NUM]
            except (TypeError, ValueError):
                err.append("fonds l.%d : %s, champ numérique manquant ou invalide" % (n, g))
            if g not in glyphes:
                err.append("fonds l.%d : %s n'est pas dans la police" % (n, g))
                continue
            c = glyphes[g]
            if c and c != (r["manuscript"], r["page"], r["x"], r["y"], r["w"], r["h"]):
                att.append("fonds l.%d : %s, %s p. %s boîte %s,%s,%s,%s ; commentaire de la police : "
                           "%s p. %s boîte %s,%s,%s,%s" % ((n, g, r["manuscript"], r["page"], r["x"], r["y"],
                                                            r["w"], r["h"]) + c))

    for g, (n, src) in sorted(doc.items()):
        f = fonds.get(g)
        m = SG.match(src)
        if src.startswith(SANS_FOND):
            if f:
                att.append("doc l.%d : %s « %s » mais fond dans le manifeste (l.%d)" % (n, g, src, f[0]))
        elif m:
            if not f:
                att.append("doc l.%d : %s sourcé (%s) mais sans fond dans le manifeste" % (n, g, src))
            else:
                r = f[1]
                if (int(m.group(1)), int(m.group(2))) != (int(r["manuscript"][4:]), int(r["page"])):
                    err.append("doc l.%d : %s, source %s ; manifeste l.%d : %s p. %s"
                               % (n, g, src, f[0], r["manuscript"], r["page"]))
        else:
            att.append("doc l.%d : %s, source non reconnue : %s" % (n, g, src))

    for s in err:
        print("ERREUR    " + s)
    for s in att:
        print("ATTENTION " + s)
    print("%d glyphes encodés, %d lignes de doc, %d fonds : %d erreur(s), %d attention(s)"
          % (len(glyphes), len(doc), len(fonds), len(err), len(att)))
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GREHARTKER", ".")))

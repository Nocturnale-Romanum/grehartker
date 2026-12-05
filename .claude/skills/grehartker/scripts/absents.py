"""Glyphes composés (base + pp/su/ls) demandés par les gabc NR mais absents de grehartker, par
fréquence : gregoriotex-nabc.lua les remplace alors par un glyphe plus court et pose à côté les
pp, su ou lettres restants (ou ne compose rien : ERR).

Usage (avec le Python de FontForge, sans -I) :
    ffpython S/absents.py <grehartker.sfd> <sortie.tsv> [--auteur marteo] [--n 40]

1. table des glyphes de la police (nom, point de code, chasse, haut, bas), au format de
   gregall_metrics.lua, écrite dans cache/grehartker_metrics.lua : nabc_occurrences.lua
   charge ainsi grehartker et non gregall (alias de gregoriotex-nabc.lua compris) ;
2. texlua S/nabc_occurrences.lua sur les gabc NR (<code>_<auteur>.gabc, auteur filtré) ;
3. pour chaque neume, la résolution « demandé=retenu+pp+su+lettres » : si le glyphe demandé
   n'est pas celui retenu, il manque à la police. La hauteur (h[a-np]) n'entre pas dans le
   nom demandé : gregoriotex l'ignore pour choisir le glyphe.
Sortie : glyphe (nom de police : - N, > B, ! E, ~ T), nabc, occurrences, pièces, repli
(glyphe retenu et éléments posés à côté, le plus fréquent), exemple (pièce, syllabe, fragment).
"""
import collections
import csv
import glob
import os
import subprocess
import sys

import fontforge

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hartker as H  # noqa: E402

nom = lambda s: s.replace("-", "N").replace(">", "B").replace("!", "E").replace("~", "T")


def metriques(sfd, out):
    f = fontforge.open(sfd)
    rows = []
    for g in f.glyphs():
        if 0xE400 <= g.unicode < 0xF000:
            b = g.boundingBox()
            rows.append('{"%s",%d,%d,%.1f,%.1f}' % (g.glyphname, g.unicode, g.width, b[3], -b[1]))
    f.close()
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("return {\n" + ",\n".join(rows) + "\n}\n")
    return len(rows)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opt = dict(zip(sys.argv[1::1], sys.argv[2::1]))
    auteur, n = opt.get("--auteur", "marteo"), int(opt.get("--n", 40))
    sfd, sortie = args[0], args[1]
    os.makedirs(H.CACHE, exist_ok=True)
    lua = os.path.join(H.CACHE, "grehartker_metrics.lua")
    occ = os.path.join(H.CACHE, "nabc_occurrences_grehartker.tsv")
    print("glyphes de la police :", metriques(sfd, lua))
    nr = H.repo("NR_REPO", "nocturnale-romanum")
    gabc = sorted(glob.glob(os.path.join(nr, "gabc", "*_%s.gabc" % auteur)))
    subprocess.run(["texlua", os.path.join(HERE, "nabc_occurrences.lua"),
                    os.path.join(H.repo("GREGORIO_PATCH", "gregorio-patch"), "gregoriotex-nabc.lua"),
                    lua, occ] + gabc, check=True)
    occs, pieces, repli, ex = collections.Counter(), collections.defaultdict(set), \
        collections.defaultdict(collections.Counter), {}
    with open(occ, encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            for res in r["resolution"].split():
                full, rest = res.split("=", 1)
                retenu, pp, su, ls = rest.split("+")
                if retenu == full and not (pp or su or ls):
                    continue
                occs[full] += 1
                pieces[full].add(r["code"])
                repli[full][" + ".join(x for x in (retenu, pp, su, ls) if x)] += 1
                ex.setdefault(full, "%s, %s, %s" % (r["code"], r["syllabe"], r["nabc"]))
    with open(sortie, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["glyphe", "nabc", "occurrences", "pieces", "repli", "exemple"])
        for full, c in occs.most_common():
            w.writerow([nom(full), full, c, len(pieces[full]), repli[full].most_common(1)[0][0], ex[full]])
    print("%d glyphes composés absents, %d occurrences ; les %d plus fréquents :"
          % (len(occs), sum(occs.values()), min(n, len(occs))))
    for full, c in occs.most_common(n):
        print("  %-16s %5d occ. %4d pièces   repli : %s" % (nom(full), c, len(pieces[full]),
                                                            repli[full].most_common(1)[0][0]))


if __name__ == "__main__":
    main()

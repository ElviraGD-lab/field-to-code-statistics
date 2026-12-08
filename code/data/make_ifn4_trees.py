"""Make the tree table of the book from the open IFN4 field database of Asturias.

Input : Ifn4p33-asturias.accdb (MITECO, Cuarto Inventario Forestal Nacional,
        open field database of the province of Asturias), table PCMayores.
Output: ifn4_asturias_trees.csv

What changes: column names are translated to English; the three plot codes
(Estadillo, Cla, Subclase) are joined into one plot_id, e.g. "0005-A1".
Heights are rounded to 0.1 m: the Access file stores them as single-precision
numbers, so 7.9 would otherwise be read as 7.900000095. All other values are
copied unchanged. Columns not used in the book are left out.

Needs the package access-parser (pip install access-parser).
Usage: python make_ifn4_trees.py Ifn4p33-asturias.accdb ifn4_asturias_trees.csv
"""
import sys

import pandas as pd
from access_parser import AccessParser

source, target = sys.argv[1], sys.argv[2]
trees = pd.DataFrame(AccessParser(source).parse_table("PCMayores"))

out = pd.DataFrame({
    "plot_id": trees["Estadillo"] + "-" + trees["Cla"] + trees["Subclase"],
    "tree_number": trees["nArbol"],
    "ifn3_tree": trees["OrdenIf3"],
    "ifn4_tree": trees["OrdenIf4"],
    "species_code": trees["Especie"],
    "diameter1_mm": trees["Dn1"],
    "diameter2_mm": trees["Dn2"],
    "height_m": trees["Ht"].round(1),
    "quality": trees["Calidad"],
    "form": trees["Forma"],
})
out = out.sort_values(["plot_id", "tree_number"], kind="stable")
out.to_csv(target, index=False)
print(target, out.shape)

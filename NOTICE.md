# Notices for data and fonts

## Brown's bond valence parameters (bvparm2020.cif)

Alin's bond valence tables include parameter values, reference codes and notes from I. D. Brown's compilation, bvparm2020.cif, distributed by the International Union of Crystallography at https://www.iucr.org/resources/data/datasets/bond-valence-parameters. Its copyright notice and disclaimer, as the file gives them:

```
# COPYRIGHT NOTICE
# This table may be used and distributed without fee for
# non-profit purposes providing 
# 1) that this copyright notice is included and 
# 2) no fee is charged for the table and 
# 3) details of any changes made in this list by anyone other than
# the copyright owner are suitably noted in the _audit_update record
# Please consult the copyright owner regarding any other uses.
#
# The copyright is owned by I. David Brown, Brockhouse Institute for
# Materials Research, McMaster University, Hamilton, Ontario Canada.
# idbrown@mcmaster.ca
#
#*****************************DISCLAIMER************************
#
# The values reported here are taken from the literature and
# other sources and the author does not warrant their correctness
# nor accept any responsibility for errors.  Users are advised to
# consult the primary sources. 
```

**Changes made in Alin:**

- The second Pm³⁺–Cl row from Zachariasen (1978), R₀ 2.82 Å, b 0.40, is read as Pm³⁺–I. It sits where I comes in Zachariasen's F, Cl, Br, I order for each lanthanide, and its R₀ lies between his Nd³⁺–I (2.84 Å) and Sm³⁺–I (2.80 Å). This is inferred from the file; his paper has not been checked. Eir makes the same correction (SuperBladesman/Eir#85).
- Only rows at each anion's usual charge are kept (O²⁻, N³⁻, the halides, S²⁻, Se²⁻, Te²⁻, P³⁻, As³⁻, H⁻ and C⁴⁻).
- Brown's notes are reworded for reading (for example "7 A cut-off" becomes "7 Å cut-off"), and short source names are derived from his citations, with obvious misspellings of authors' names corrected.
- Alin is free and charges no fee.

## Other data

Shannon's radii (1976), Gagné's measured bond lengths and parameters, Hawthorne and Gagné's (2024) table and Chen and Adams's (2017) parameters are published values, cited on the page where they are used. The raw bond lengths behind the corrected means are not redistributed: they are in the supporting information of the original papers.

## Hazard, cost and supply data

The extracts in `data/sources/` and the flags built from them (`data/alin-flags.json`, `data/flags.csv`) draw on:

- U.S. Geological Survey, Mineral Commodity Summaries 2026 and its data release (doi:10.5066/P1WKQ63T), a work of the US Government in the public domain (CC0 1.0). Prices and production are copied from it; prices are converted to US dollars per kilogram of the element, as `tools/flags.py` records.
- Regulation (EC) No 1272/2008, Annex VI, Table 3, as amended to its 23rd adaptation to technical progress. Index numbers, names and hazard classes are the text of the Regulation; the binding version is the one published in the Official Journal of the European Union. The entries were found with ECHA's unofficial table of Annex VI (ATP23), which is not redistributed here.
- The IARC Monographs list of classifications (monographs.iarc.who.int, read 7th December 2026): group numbers and agent names only.
- Directive 2011/65/EU (RoHS), Annex II as amended by Commission Delegated Directive (EU) 2015/863.
- Regulation (EU) 2024/1252 (Critical Raw Materials Act), Annex II.
- G. Mudd et al., UK 2024 Criticality Assessment, British Geological Survey Open Report OR/24/047: membership of the UK critical minerals list only, with acknowledgement to the British Geological Survey.
- Isotope data from NUBASE2020 (Kondev et al., Chin. Phys. C 45 (2021) 030001) and crustal abundances from the CRC Handbook of Chemistry and Physics, 95th edition, both as given in the mendeleev Python package (MIT licence).

These flags are a screen, not a risk assessment or a safety data sheet, and come with no warranty.

## Visit counter

`js/count.js` is GoatCounter's counting script (https://github.com/arp242/goatcounter, `public/count.js`), released under the ISC licence, copied unchanged.

## Fonts

Atkinson Hyperlegible, copyright 2020 Braille Institute of America, Inc., is served from `fonts/` under the SIL Open Font License 1.1 (`fonts/OFL.txt`).

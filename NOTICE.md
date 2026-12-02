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

## Visit counter

`js/count.js` is GoatCounter's counting script (https://github.com/arp242/goatcounter, `public/count.js`), released under the ISC licence, copied unchanged.

## Fonts

Atkinson Hyperlegible, copyright 2020 Braille Institute of America, Inc., is served from `fonts/` under the SIL Open Font License 1.1 (`fonts/OFL.txt`).

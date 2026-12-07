"""Curated choices behind Alin's cost, supply, hazard and radioactivity flags.

Everything here is a decision someone might question, so each carries its reason.
tools/extract_sources.py and tools/flags.py read it.
"""

# ---------------------------------------------------------------- prices (USGS MCS 2026)
# One series per element. basis says what the price is for. 'formula' converts a compound
# price to a price per kg of the element by mass fraction; 'contained' prices are already per kg
# of the element (or its oxide, then converted); 'gross' prices are per kg of ore or alloy and are
# not converted, so they understate the element's price.
# Preference: the element or metal where USGS prices it; rare earths, Sc and Y as oxides (USGS
# prices most of them only that way); otherwise the purest stated compound.
PRICE = {
    'Al': dict(chapter='ALUMINUM', detail='ingot, average U.S. market', basis='metal (ingot, US spot)'),
    'Sb': dict(chapter='ANTIMONY', detail='Price, metal, average', basis='metal'),
    'As': dict(chapter='ARSENIC', detail='Price, metal', basis='metal, at least 99% As'),
    'Ba': dict(chapter='BARITE', detail='ground, ex-works', basis='baryte, ground (converted as BaSO4)', formula='BaSO4'),
    'Be': dict(chapter='BERYLLIUM', detail='beryllium-copper master alloy', basis='Be–Cu master alloy, per kg of contained Be'),
    'Bi': dict(chapter='BISMUTH', detail='Price, average, dollars per pound', basis='metal'),
    'B': dict(chapter='BORON', detail='combined imports', basis='boron imports, gross weight', gross=True),
    'Br': dict(chapter='BROMINE', detail='bromine content', basis='per kg of contained bromine'),
    'Cd': dict(chapter='CADMIUM', detail='Price, metal', basis='metal'),
    'Cs': dict(chapter='CESIUM', detail='cesium carbonate', basis='caesium carbonate, 99.9%, in 50 g lots (laboratory price; converted as Cs2CO3)', formula='Cs2CO3', lab=True),
    'Cr': dict(chapter='CHROMIUM', detail='Chromium metal', basis='metal'),
    'Co': dict(chapter='COBALT', detail='U.S. spot, cathode', basis='metal (cathode, US spot)'),
    'Cu': dict(chapter='COPPER', detail='U.S. producer, cathode', basis='metal (cathode)'),
    'F': dict(chapter='FLUORSPAR', detail='dollars per metric ton: Aci', basis='acid-grade fluorspar (converted as CaF2)', formula='CaF2'),
    'Ga': dict(chapter='GALLIUM', detail='average unit value of imports', basis='metal (US import value)'),
    'Ge': dict(chapter='GERMANIUM', detail='Germanium metal', basis='metal'),
    'Au': dict(chapter='GOLD', detail='Price, dollars per troy ounce', basis='metal'),
    'C': dict(chapter='GRAPHITE (NATURAL)', detail='foreign ports: Flake', basis='natural flake graphite (import value)'),
    'In': dict(chapter='INDIUM', detail='U.S. warehouse', basis='metal'),
    'I': dict(chapter='IODINE', detail='crude iodine', basis='crude iodine (import value)'),
    'Fe': dict(chapter='IRON AND STEEL SCRAP', detail='heavy melting', basis='steel scrap (No. 1 heavy melting), mostly iron'),
    'Pb': dict(chapter='LEAD', detail='North American', basis='metal'),
    'Li': dict(chapter='LITHIUM', detail='battery-grade lithium carbonate', basis='battery-grade lithium carbonate (converted as Li2CO3)', formula='Li2CO3'),
    'Mg': dict(chapter='MAGNESIUM METAL', detail='U.S. spot Western', basis='metal (US spot)'),
    'Mn': dict(chapter='MANGANESE', detail='manganese content', basis='ore, per kg of contained Mn', per_mtu=True),
    'Hg': dict(chapter='MERCURY', detail='average unit value of imports', basis='metal (US import value)'),
    'Mo': dict(chapter='MOLYBDENUM', detail='Price, average, dollars per kilogram', basis='molybdic oxide, per kg of contained Mo'),
    'Ni': dict(chapter='NICKEL', detail='cash: Dollars per metric ton', basis='metal (LME cash)'),
    'Nb': dict(chapter='NIOBIUM (COLUMBIUM)', detail='ferroniobium', basis='ferroniobium, gross weight', gross=True),
    'N': dict(chapter='NITROGEN (FIXED)—AMMONIA', detail='Gulf Coast', basis='ammonia (converted as NH3)', formula='NH3'),
    'P': dict(chapter='PHOSPHATE ROCK', detail='f.o.b. mine', basis='phosphate rock, gross weight', gross=True),
    'Pd': dict(chapter='PLATINUM-GROUP METALS', detail='troy ounce: Palladium', basis='metal'),
    'Pt': dict(chapter='PLATINUM-GROUP METALS', detail='troy ounce: Platinum', basis='metal'),
    'Ir': dict(chapter='PLATINUM-GROUP METALS', detail='troy ounce: Iridium', basis='metal'),
    'Rh': dict(chapter='PLATINUM-GROUP METALS', detail='troy ounce: Rhodium', basis='metal'),
    'Ru': dict(chapter='PLATINUM-GROUP METALS', detail='troy ounce: Ruthenium', basis='metal'),
    'K': dict(chapter='POTASH', detail='K2O equivalent: All products', basis='potash, per tonne of K2O equivalent (converted as K2O)', formula='K2O'),
    'La': dict(chapter='RARE EARTHS', detail='Lanthanum oxide', basis='oxide, 99.5% (converted as La2O3)', formula='La2O3'),
    'Ce': dict(chapter='RARE EARTHS', detail='Cerium oxide', basis='oxide, 99.5% (converted as CeO2)', formula='CeO2'),
    'Pr': dict(chapter='RARE EARTHS', detail='Praseodymium oxide', basis='oxide, 99.99% (converted as Pr6O11)', formula='Pr6O11'),
    'Nd': dict(chapter='RARE EARTHS', detail='Neodymium oxide', basis='oxide, 99.5% (converted as Nd2O3)', formula='Nd2O3'),
    'Sm': dict(chapter='RARE EARTHS', detail='Samarium oxide', basis='oxide, 99.5% (converted as Sm2O3)', formula='Sm2O3'),
    'Eu': dict(chapter='RARE EARTHS', detail='Europium oxide', basis='oxide, 99.99% (converted as Eu2O3)', formula='Eu2O3'),
    'Gd': dict(chapter='RARE EARTHS', detail='Gadolinium oxide', basis='oxide, 99.99% (converted as Gd2O3)', formula='Gd2O3'),
    'Tb': dict(chapter='RARE EARTHS (Heavy)', detail='Terbium oxide', basis='oxide, 99.99% (converted as Tb4O7)', formula='Tb4O7'),
    'Dy': dict(chapter='RARE EARTHS (Heavy)', detail='Dysprosium oxide', basis='oxide, 99.5% (converted as Dy2O3)', formula='Dy2O3'),
    'Ho': dict(chapter='RARE EARTHS (Heavy)', detail='Holmium oxide', basis='oxide, 99.5% (converted as Ho2O3)', formula='Ho2O3'),
    'Er': dict(chapter='RARE EARTHS (Heavy)', detail='Erbium oxide', basis='oxide, 99.5% (converted as Er2O3)', formula='Er2O3'),
    'Yb': dict(chapter='RARE EARTHS (Heavy)', detail='Ytterbium oxide', basis='oxide, 99.99% (converted as Yb2O3)', formula='Yb2O3'),
    'Lu': dict(chapter='RARE EARTHS (Heavy)', detail='Lutetium oxide', basis='oxide, 99.99% (converted as Lu2O3)', formula='Lu2O3'),
    'Re': dict(chapter='RHENIUM', detail='Metal, 99.99%', basis='metal'),
    'Rb': dict(chapter='RUBIDIUM', detail='rubidium carbonate', basis='rubidium carbonate, 99.8%, in 10 g lots (laboratory price; converted as Rb2CO3)', formula='Rb2CO3', lab=True),
    'Sc': dict(chapter='SCANDIUM', detail='Scandium oxide', basis='oxide, 99.99% (converted as Sc2O3)', formula='Sc2O3'),
    'Se': dict(chapter='SELENIUM', detail='dollars per kilogram: United States', basis='element'),
    'Si': dict(chapter='SILICON', detail='of silicon: Silicon metal', basis='metal'),
    'Ag': dict(chapter='SILVER', detail='bullion', basis='metal'),
    'Na': dict(chapter='SODA ASH', detail='plant: Dollars per metric ton', basis='soda ash (converted as Na2CO3)', formula='Na2CO3'),
    'Sr': dict(chapter='STRONTIUM', detail='celestite imports', basis='celestine (converted as SrSO4)', formula='SrSO4'),
    'S': dict(chapter='SULFUR', detail='dollars per metric ton of elemen', basis='element'),
    'Ta': dict(chapter='TANTALUM', detail='tantalite', basis='tantalite, per kg of contained Ta2O5 (converted as Ta2O5)', formula='Ta2O5'),
    'Te': dict(chapter='TELLURIUM', detail='dollars per kilogram: United States', basis='element'),
    'Tl': dict(chapter='THALLIUM', detail='Price, metal', basis='metal, 99.99% granules in 100 g lots (retail price)', lab=True),
    'Th': dict(chapter='THORIUM', detail='dollars per kilogram: France', basis='thorium compounds, gross weight (US import value)', gross=True),
    'Sn': dict(chapter='TIN', detail='New York dealer', basis='metal'),
    'Ti': dict(chapter='TITANIUM AND TITANIUM DIOXIDE', detail='Price, dollars per kilogram', basis='titanium sponge (US import value)'),
    'W': dict(chapter='TUNGSTEN', detail='concentrate, average in-warehouse', basis='concentrate, per kg of contained W', per_mtu_wo3=True),
    'V': dict(chapter='VANADIUM', detail='vanadium pentoxide', basis='vanadium pentoxide (converted as V2O5)', formula='V2O5'),
    'Y': dict(chapter='YTTRIUM', detail='Y2O3, minimum 99.999%', basis='oxide, 99.999% (converted as Y2O3)', formula='Y2O3'),
    'Zn': dict(chapter='ZINC', detail='cents per pound: North American', basis='metal'),
    'Zr': dict(chapter='ZIRCONIUM AND HAFNIUM', detail='Zirconium, sponge', basis='zirconium sponge'),
    'Hf': dict(chapter='ZIRCONIUM AND HAFNIUM', detail='Hafnium, unwrought', basis='metal, unwrought'),
    'Ca': dict(chapter='LIME', detail='at plant: Quicklime', basis='quicklime (converted as CaO)', formula='CaO'),
}

# ---------------------------------------------------------------- world production (USGS MCS 2026)
# Supply concentration: the Herfindahl–Hirschman index of country shares of world production,
# 2025 estimates. Key: series name; 'elements': which Alin elements it stands for.
PRODUCTION = {
    'aluminium smelter production': dict(chapter='ALUMINUM', detail='Smelter production', elements=['Al']),
    'antimony mine production': dict(chapter='ANTIMONY', detail='Mine production', elements=['Sb']),
    'arsenic trioxide production': dict(chapter='ARSENIC', detail='Production (arsenic trioxide, gross weight)', elements=['As']),
    'barite mine production': dict(chapter='BARITE', detail='Mine production', elements=['Ba']),
    'beryllium mine production': dict(chapter='BERYLLIUM', detail='Mine production', elements=['Be']),
    'bismuth refinery production': dict(chapter='BISMUTH', detail='Refinery production', elements=['Bi']),
    'bromine production': dict(chapter='BROMINE', detail='Production', elements=['Br']),
    'cadmium refinery production': dict(chapter='CADMIUM', detail='Refinery production', elements=['Cd']),
    'chromite mine production': dict(chapter='CHROMIUM', detail='Mine production', elements=['Cr']),
    'cobalt mine production': dict(chapter='COBALT', detail='Mine production', elements=['Co']),
    'copper mine production': dict(chapter='COPPER', detail='Mine production', elements=['Cu']),
    'fluorspar mine production': dict(chapter='FLUORSPAR', detail='Mine production', elements=['F']),
    'primary gallium production': dict(chapter='GALLIUM', detail='Primary production', elements=['Ga']),
    'gold mine production': dict(chapter='GOLD', detail='Mine production', elements=['Au']),
    'natural graphite production': dict(chapter='GRAPHITE (NATURAL)', detail='Mine production', elements=['C']),
    'indium refinery production': dict(chapter='INDIUM', detail='Refinery production', elements=['In']),
    'iodine production': dict(chapter='IODINE', detail='Mine production', elements=['I']),
    'iron ore production (iron content)': dict(chapter='IRON ORE', detail='Mine production: Iron content', elements=['Fe']),
    'lead mine production': dict(chapter='LEAD', detail='Mine production', elements=['Pb']),
    'lime production': dict(chapter='LIME', detail='Production', elements=['Ca']),
    'lithium mine production': dict(chapter='LITHIUM', detail='Mine production', elements=['Li']),
    'magnesium metal production': dict(chapter='MAGNESIUM METAL', detail='Smelter production', elements=['Mg']),
    'manganese mine production': dict(chapter='MANGANESE', detail='Mine production', elements=['Mn']),
    'mercury mine production': dict(chapter='MERCURY', detail='Mine production', elements=['Hg']),
    'molybdenum mine production': dict(chapter='MOLYBDENUM', detail='Mine production', elements=['Mo']),
    'nickel mine production': dict(chapter='NICKEL', detail='Mine production', elements=['Ni']),
    'niobium mine production': dict(chapter='NIOBIUM (COLUMBIUM)', detail='Mine production', elements=['Nb']),
    'ammonia production': dict(chapter='NITROGEN (FIXED)—AMMONIA', detail='Plant production', elements=['N']),
    'phosphate rock production': dict(chapter='PHOSPHATE ROCK', detail='Mine production', elements=['P']),
    'palladium mine production': dict(chapter='PLATINUM-GROUP METALS', detail='Mine production: Palladium', elements=['Pd']),
    # USGS gives country figures only for Pt and Pd; Rh, Ru, Ir and Os come from the same platinum mining.
    'platinum mine production': dict(chapter='PLATINUM-GROUP METALS', detail='Mine production: Platinum', elements=['Pt', 'Rh', 'Ru', 'Ir', 'Os']),
    'potash production': dict(chapter='POTASH', detail='Mine production', elements=['K']),
    # USGS reports rare earths as one group; it stands for Y and the lanthanides (not Pm).
    'rare earth mine production': dict(chapter='RARE EARTHS', detail='Mine production',
                             elements=['Y', 'La', 'Ce', 'Pr', 'Nd', 'Sm', 'Eu', 'Gd', 'Tb', 'Dy', 'Ho', 'Er', 'Tm', 'Yb', 'Lu']),
    'rhenium production': dict(chapter='RHENIUM', detail='Mine production', elements=['Re']),
    'salt production': dict(chapter='SALT', detail='Mine production', elements=['Na']),
    'selenium refinery production': dict(chapter='SELENIUM', detail='Refinery production', elements=['Se']),
    'silicon metal production': dict(chapter='SILICON', detail='Silicon metal', elements=['Si']),
    'silver mine production': dict(chapter='SILVER', detail='Mine production', elements=['Ag']),
    'strontium mineral production': dict(chapter='STRONTIUM', detail='Mine production', elements=['Sr']),
    'sulfur production': dict(chapter='SULFUR', detail='Production, all forms', elements=['S']),
    'tantalum mine production': dict(chapter='TANTALUM', detail='Mine production', elements=['Ta']),
    'tellurium refinery production': dict(chapter='TELLURIUM', detail='Refinery production', elements=['Te']),
    'tin mine production': dict(chapter='TIN', detail='Mine production', elements=['Sn']),
    'ilmenite production': dict(chapter='TITANIUM MINERAL CONCENTRATES', detail='Mine production: Ilmenite', elements=['Ti']),
    'tungsten mine production': dict(chapter='TUNGSTEN', detail='Mine production', elements=['W']),
    'vanadium mine production': dict(chapter='VANADIUM', detail='Mine production', elements=['V']),
    'zinc mine production': dict(chapter='ZINC', detail='Mine production', elements=['Zn']),
    # Hafnium is a by-product of zirconium refining, so it follows zircon supply.
    'zircon production': dict(chapter='ZIRCONIUM AND HAFNIUM',
                        detail='Zirconium mineral concentrates, mine production (thousand metric tons, gross weight)',
                        elements=['Zr', 'Hf']),
}

# ---------------------------------------------------------------- critical lists
# UK: Critical Minerals Intelligence Centre (BGS), UK 2024 criticality assessment, Table 1.
# Its rare earth elements are the lanthanoids plus Sc and Y, treated as one entry; Pm is left
# out here because it has no stable isotope and is not mined.
REE = ['Sc', 'Y', 'La', 'Ce', 'Pr', 'Nd', 'Sm', 'Eu', 'Gd', 'Tb', 'Dy', 'Ho', 'Er', 'Tm', 'Yb', 'Lu']
UK_2024 = {
    'Al': 'aluminium', 'Sb': 'antimony', 'Bi': 'bismuth', 'B': 'borates', 'Co': 'cobalt', 'Ga': 'gallium',
    'Ge': 'germanium', 'C': 'natural graphite', 'Hf': 'hafnium', 'He': 'helium', 'In': 'indium', 'Ir': 'iridium',
    'Fe': 'iron', 'Li': 'lithium', 'Mg': 'magnesium and magnesite', 'Mn': 'manganese', 'Nb': 'niobium',
    'Ni': 'nickel', 'P': 'phosphorus', 'Pt': 'platinum', 'Re': 'rhenium', 'Rh': 'rhodium', 'Ru': 'ruthenium',
    'Si': 'silicon', 'Na': 'sodium (compounds)', 'Ta': 'tantalum', 'Te': 'tellurium', 'Sn': 'tin',
    'Ti': 'titanium', 'W': 'tungsten', 'V': 'vanadium', 'Zn': 'zinc',
    **{e: 'rare earth elements' for e in REE},
}
# EU: Regulation (EU) 2024/1252 (Critical Raw Materials Act), Annex II Section 1, items (a)-(ah).
# Light and heavy rare earths are not split by element there; together they are taken as Y and
# the lanthanides except Pm. Scandium is listed separately. Platinum group metals: Ru Rh Pd Os Ir Pt.
EU_2024 = {
    'Sb': 'antimony', 'As': 'arsenic', 'Al': 'bauxite/alumina/aluminium', 'Ba': 'baryte', 'Be': 'beryllium',
    'Bi': 'bismuth', 'B': 'boron', 'Co': 'cobalt', 'Cu': 'copper', 'F': 'fluorspar', 'Ga': 'gallium',
    'Ge': 'germanium', 'Hf': 'hafnium', 'He': 'helium', 'Li': 'lithium', 'Mg': 'magnesium', 'Mn': 'manganese',
    'C': 'graphite', 'Ni': 'nickel (battery grade)', 'Nb': 'niobium', 'P': 'phosphate rock and phosphorus',
    'Sc': 'scandium', 'Si': 'silicon metal', 'Sr': 'strontium', 'Ta': 'tantalum', 'Ti': 'titanium metal',
    'W': 'tungsten', 'V': 'vanadium',
    **{e: 'platinum group metals' for e in ['Ru', 'Rh', 'Pd', 'Os', 'Ir', 'Pt']},
    **{e: 'rare earth elements (light or heavy)' for e in REE if e != 'Sc'},
}

# ---------------------------------------------------------------- IARC (Groups 1 and 2A)
# IARC Monographs, list of classifications (monographs.iarc.who.int, read 7 December 2026).
# Only agents defined by an element or one of its oxidation states; single compounds (InP,
# CoO) and radionuclides (covered by the radioactivity flag) are left out.
IARC = [
    (['As3', 'As5'], '1', 'Arsenic and inorganic arsenic compounds', 'Vol. 23, Sup 7, 100C; 2009'),
    (['Be2'], '1', 'Beryllium and beryllium compounds', 'Sup 7, Vol. 58, 100C; 2009'),
    (['Cd2'], '1', 'Cadmium and cadmium compounds', 'Vol. 58, 100C; 2009'),
    (['Cr6'], '1', 'Chromium (VI) compounds', 'Sup 7, Vol. 49, 100C; 2009'),
    (['Ni2', 'Ni3', 'Ni4'], '1', 'Nickel compounds', 'Sup 7, Vol. 49, 100C; 2009'),
    (['Sb3'], '2A', 'Trivalent antimony', 'Vol. 47, 131; 2022'),
    (['Co2'], '2A', 'Soluble cobalt(II) salts', 'Vol. 52, 86, 131; 2022', 'compound'),
    (['Pb2', 'Pb4'], '2A', 'Lead compounds, inorganic', 'Sup 7, Vol. 87; 2004'),
]

# ---------------------------------------------------------------- RoHS
# Directive 2011/65/EU, Annex II as amended by Directive (EU) 2015/863: Pb 0.1%, Hg 0.1%,
# Cd 0.01%, Cr(VI) 0.1% by weight in homogeneous materials of electrical and electronic equipment.
ROHS = {'Pb2': 'lead, 0.1%', 'Pb4': 'lead, 0.1%', 'Hg1': 'mercury, 0.1%', 'Hg2': 'mercury, 0.1%',
        'Cd2': 'cadmium, 0.01%', 'Cr6': 'hexavalent chromium, 0.1%'}

# ---------------------------------------------------------------- CLP Annex VI (ATP23)
# Every Annex VI entry with Carc./Muta./Repr. 1A or 1B, or Acute Tox. 1 or 2, under an element
# Alin lists is either used (CLP_USE: the ions it is applied to, and which of its classes) or
# skipped (CLP_SKIP: why). Annex VI files an entry under the element that drives its
# classification, so the index number's first three digits are that element's atomic number.
# Rule: apply an entry to an ion when it is a group entry for the element (or one of its
# oxidation states) or a simple inorganic compound of it whose classification comes from that
# cation; skip metals and alloys (not ions), organic and organometallic compounds, volatile
# molecular halides and hydrides, and entries classified for their anion or form.
_CMR_ALL = ['carc', 'muta', 'repr', 'acute']


def _u(ions, why, classes=None):
    return dict(ions=ions, why=why, classes=classes or _CMR_ALL)


CLP_USE = {
    '004-002-00-2': _u(['Be2'], 'group entry: beryllium compounds'),
    '004-003-00-8': _u(['Be2'], 'beryllium oxide'),
    '005-007-00-2': _u(['B3'], 'boric acid'),
    '005-008-00-8': _u(['B3'], 'diboron trioxide'),
    '005-011-00-4': _u(['B3'], 'sodium tetraborates (borax); classified for the borate'),
    '005-020-00-3': _u(['B3'], 'disodium octaborate; classified for the borate'),
    '005-022-00-4': _u(['B3'], 'sodium perborate; classified for the borate'),
    '005-023-00-X': _u(['B3'], 'sodium perborate hydrates; classified for the borate'),
    '005-024-00-5': _u(['B3'], 'sodium peroxometaborate; classified for the borate'),
    '023-001-00-8': _u(['V5'], 'vanadium pentoxide'),
    '024-001-00-0': _u(['Cr6'], 'chromium(VI) trioxide'),
    '024-002-00-6': _u(['Cr6'], 'potassium dichromate'),
    '024-003-00-1': _u(['Cr6'], 'ammonium dichromate'),
    '024-004-00-7': _u(['Cr6'], 'sodium dichromate'),
    '024-005-00-2': _u(['Cr6'], 'chromyl dichloride, a Cr(VI) compound'),
    '024-006-00-8': _u(['Cr6'], 'potassium chromate'),
    '024-007-00-3': _u(['Cr6'], 'zinc chromates'),
    '024-008-00-9': _u(['Cr6'], 'calcium chromate'),
    '024-009-00-4': _u(['Cr6'], 'strontium chromate'),
    '024-010-00-X': _u(['Cr6'], 'chromium(III) chromate; applied to the chromate, Cr(VI), only'),
    '024-017-00-8': _u(['Cr6'], 'group entry: chromium(VI) compounds'),
    '024-018-00-3': _u(['Cr6'], 'sodium chromate'),
    '027-004-00-5': _u(['Co2'], 'cobalt dichloride'),
    '027-005-00-0': _u(['Co2'], 'cobalt sulfate'),
    '027-006-00-6': _u(['Co2'], 'cobalt di(acetate)'),
    '027-009-00-2': _u(['Co2'], 'cobalt dinitrate'),
    '027-010-00-8': _u(['Co2'], 'cobalt carbonate'),
    '028-003-00-2': _u(['Ni2'], 'nickel monoxide'),
    '028-004-00-8': _u(['Ni4'], 'nickel dioxide'),
    '028-005-00-3': _u(['Ni3'], 'dinickel trioxide'),
    '028-006-00-9': _u(['Ni2'], 'nickel(II) sulfide'),
    '028-008-00-X': _u(['Ni2'], 'nickel dihydroxide'),
    '028-009-00-5': _u(['Ni2'], 'nickel sulfate'),
    '028-010-00-0': _u(['Ni2'], 'nickel carbonate'),
    '028-011-00-6': _u(['Ni2'], 'nickel dichloride'),
    '028-012-00-1': _u(['Ni2'], 'nickel dinitrate'),
    '028-016-00-3': _u(['Ni2'], 'nickel diperchlorate'),
    '028-017-00-9': _u(['Ni2'], 'nickel double sulfates'),
    '028-018-00-4': _u(['Ni2'], 'nickel sulfamate'),
    '028-019-00-X': _u(['Ni2'], 'nickel bis(tetrafluoroborate)'),
    '028-021-00-0': _u(['Ni2'], 'nickel formates'),
    '028-022-00-6': _u(['Ni2'], 'nickel acetate'),
    '028-029-00-4': _u(['Ni2'], 'nickel(II) halides'),
    '028-030-00-X': _u(['Ni2'], 'nickel hexafluorosilicate'),
    '028-031-00-5': _u(['Ni2'], 'nickel selenate'),
    '028-032-00-0': _u(['Ni2'], 'nickel phosphates'),
    '028-036-00-2': _u(['Ni2'], 'nickel(II) silicates'),
    '028-039-00-9': _u(['Ni2'], 'nickel oxalate'),
    '028-043-00-0': _u(['Ni2'], 'cobalt nickel gray periclase, (Co,Ni)O'),
    '028-044-00-6': _u(['Ni2'], 'nickel stannate, NiSnO3'),
    '028-055-00-6': _u(['Ni2'], 'nickel sulfite and nickel tellurium oxides'),
    '028-057-00-7': _u(['Ni2'], 'NiAl2O4, NiTiO3 and related mixed oxides'),
    '028-058-00-2': _u(['Ni3'], 'cobalt lithium nickel oxide, Li(Ni,Co)O2'),
    '029-021-00-3': _u(['Cu2'], 'copper(II) hydroxide'),
    '033-003-00-0': _u(['As3'], 'diarsenic trioxide'),
    '033-004-00-6': _u(['As5'], 'diarsenic pentaoxide'),
    '033-005-00-1': _u(['As5'], 'arsenic acid and its salts'),
    '034-003-00-3': _u(['Se4'], 'sodium selenite; classified for the selenite'),
    '035-003-00-6': _u(['Br5'], 'potassium bromate; classified for the bromate'),
    '048-002-00-0': _u(['Cd2'], 'cadmium oxide (the entry also covers the metal)'),
    '048-006-00-2': _u(['Cd2'], 'cadmium fluoride'),
    '048-008-00-3': _u(['Cd2'], 'cadmium chloride'),
    '048-009-00-9': _u(['Cd2'], 'cadmium sulphate'),
    '048-010-00-4': _u(['Cd2'], 'cadmium sulphide'),
    '048-012-00-5': _u(['Cd2'], 'cadmium carbonate'),
    '048-013-00-0': _u(['Cd2'], 'cadmium hydroxide'),
    '048-014-00-6': _u(['Cd2'], 'cadmium nitrate'),
    '052-002-00-6': _u(['Te4'], 'tellurium dioxide'),
    '076-001-00-5': _u(['Os8'], 'osmium tetraoxide'),
    '080-002-00-6': _u(['Hg1', 'Hg2'], 'group entry: inorganic compounds of mercury (except HgS)'),
    '080-010-00-X': _u(['Hg2'], 'mercury dichloride'),
    '081-002-00-9': _u(['Tl1', 'Tl3'], 'group entry: thallium compounds'),
    '081-003-00-4': _u(['Tl1'], 'dithallium sulphate'),
    '082-001-00-6': _u(['Pb2', 'Pb4'], 'group entry: lead compounds'),
    '082-003-00-7': _u(['Pb2'], 'lead diazide; its reproductive toxicity is from the lead', ['repr']),
    '082-003-01-4': _u(['Pb2'], 'lead diazide, phlegmatised; its reproductive toxicity is from the lead', ['repr']),
    '082-004-00-2': _u(['Pb2'], 'lead chromate; only its reproductive toxicity, which is from the lead', ['repr']),
    '082-005-00-8': _u(['Pb2'], 'lead di(acetate)'),
    '082-006-00-3': _u(['Pb2'], 'trilead bis(orthophosphate)'),
    '082-007-00-9': _u(['Pb2'], 'basic lead acetate'),
    '082-008-00-4': _u(['Pb2'], 'lead(II) methanesulphonate'),
    '082-009-00-X': _u(['Pb2'], 'lead sulfochromate pigment; only its reproductive toxicity', ['repr']),
    '082-010-00-5': _u(['Pb2'], 'lead chromate molybdate sulfate pigment; only its reproductive toxicity', ['repr']),
    '082-011-00-0': _u(['Pb2'], 'lead hydrogen arsenate; only its reproductive toxicity', ['repr']),
    '092-002-00-3': _u(['U3', 'U4', 'U5', 'U6'], 'group entry: uranium compounds'),
}

CLP_SKIP = {
    '004-001-00-7': 'the metal, not an ion',
    '005-001-00-X': 'volatile molecular halide; the gas and its hydrolysis products drive the classification',
    '005-002-00-5': 'volatile molecular halide; the gas and its hydrolysis products drive the classification',
    '005-003-00-0': 'volatile molecular halide; the gas and its hydrolysis products drive the classification',
    '005-005-00-1': 'organic ester (trimethyl borate)',
    '005-006-00-7': 'organotin compound',
    '009-001-00-0': 'fluorine gas; Alin lists fluorine only as a high-valent cation',
    '009-002-00-6': 'hydrogen fluoride; the anion, not a cation',
    '009-003-00-1': 'hydrofluoric acid; the anion, not a cation',
    '009-014-00-1': 'lead hexafluorosilicate; its lead is covered by the lead entries',
    '011-004-00-7': 'sodium azide; classified for the azide',
    '014-014-00-X': 'organosilicon compound',
    '014-017-00-6': 'organosilicon compound',
    '014-019-00-7': 'organosilicon compound',
    '014-030-00-7': 'organometallic hafnium compound',
    '014-036-00-X': 'organosilicon compound',
    '014-046-00-4': 'glass fibres; classified for their form',
    '014-048-00-5': 'silicon carbide fibres; classified for their form',
    '014-050-00-6': 'organosilicon compound',
    '016-001-00-4': 'hydrogen sulfide; the anion, not a cation',
    '016-023-00-4': 'organic sulfate ester',
    '016-027-00-6': 'organic sulfate ester',
    '016-032-00-3': 'organic sultone',
    '016-033-00-9': 'organic sulfamoyl chloride',
    '017-026-00-3': 'chlorine dioxide gas',
    '020-002-00-5': 'calcium cyanide; classified for the cyanide',
    '027-001-00-9': 'the metal, not an ion',
    '028-001-00-1': 'nickel tetracarbonyl, a volatile Ni(0) compound',
    '028-007-00-4': 'nickel subsulfide; no single oxidation state',
    '028-013-00-7': 'nickel matte, a smelting intermediate',
    '028-014-00-2': 'refining slimes, a mixture',
    '028-015-00-8': 'refining slimes, a mixture',
    '028-024-00-7': 'organic nickel salt; Ni2+ is already flagged by the inorganic entries',
    '028-025-00-2': 'organic nickel salt; Ni2+ is already flagged by the inorganic entries',
    '028-026-00-8': 'organic nickel salt; Ni2+ is already flagged by the inorganic entries',
    '028-027-00-3': 'organic nickel salt; Ni2+ is already flagged by the inorganic entries',
    '028-028-00-9': 'organic nickel salt; Ni2+ is already flagged by the inorganic entries',
    '028-033-00-6': 'cyanoferrate; Ni2+ is already flagged by simpler entries',
    '028-034-00-1': 'nickel dicyanide; Ni2+ is already flagged by simpler entries',
    '028-035-00-7': 'nickel chromate; Ni2+ and Cr6+ are already flagged by simpler entries',
    '028-037-00-8': 'cyanoferrate; Ni2+ is already flagged by simpler entries',
    '028-038-00-3': 'nickel arsenate; Ni2+ and As5+ are already flagged by simpler entries',
    '028-040-00-4': 'nickel telluride; Ni2+ is already flagged by simpler entries',
    '028-041-00-X': 'trinickel tetrasulfide; no single oxidation state',
    '028-042-00-5': 'nickel arsenite; Ni2+ and As3+ are already flagged by simpler entries',
    '028-045-00-1': 'nickel triuranium decaoxide; Ni2+ is already flagged by simpler entries',
    '028-046-00-7': 'nickel dithiocyanate; Ni2+ is already flagged by simpler entries',
    '028-047-00-2': 'nickel dichromate; Ni2+ and Cr6+ are already flagged by simpler entries',
    '028-048-00-8': 'nickel selenite; Ni2+ is already flagged by simpler entries',
    '028-049-00-3': 'nickel selenide; Ni2+ is already flagged by simpler entries',
    '028-050-00-9': 'lead nickel silicate; both cations are already flagged by simpler entries',
    '028-051-00-4': 'nickel arsenides; no single oxidation state',
    '028-052-00-X': 'nickel barium titanium pigment; Ni2+ is already flagged by simpler entries',
    '028-053-00-5': 'nickel chlorate and related salts; Ni2+ is already flagged by simpler entries',
    '028-054-00-0': 'organic nickel salts; Ni2+ is already flagged by the inorganic entries',
    '028-056-00-1': 'nickel borides; metallic, no single oxidation state',
    '031-001-00-4': 'gallium arsenide; classified for the arsenic',
    '033-006-00-7': 'arsine; the As(3-) hydride gas',
    '033-007-00-2': 'organoarsenic compound',
    '035-001-00-5': 'bromine; the element',
    '035-005-00-7': 'ammonium bromide; the bromide anion',
    '048-004-00-1': 'cadmium cyanide; its acute toxicity is from the cyanide, and Cd2+ is flagged by simpler entries',
    '048-011-00-X': 'the metal, not an ion',
    '050-003-00-6': 'organotin compound', '050-004-00-1': 'organotin compound', '050-005-00-7': 'organotin compounds',
    '050-006-00-2': 'organotin compounds', '050-008-00-3': 'organotin compounds', '050-017-00-2': 'organotin compound',
    '050-019-00-3': 'organotin compound', '050-021-00-4': 'organotin compound', '050-022-00-X': 'organotin compound',
    '050-027-00-7': 'organotin compound', '050-029-00-8': 'organotin compound', '050-030-00-3': 'organotin compound',
    '050-031-00-9': 'organotin compounds', '050-032-00-4': 'organotin compound', '050-033-00-X': 'organotin compound',
    '050-034-00-5': 'organotin compound', '050-035-00-0': 'organotin compound',
    '052-001-00-0': 'the element, not an ion',
    '056-005-00-3': 'barium diboron tetraoxide; classified for the borate, which is flagged on B3+',
    '056-006-00-9': 'barium chromate; classified for the chromate, which is flagged on Cr6+',
    '080-001-00-0': 'the metal, not an ion',
    '080-004-00-7': 'organic mercury compounds', '080-007-00-3': 'organic mercury compounds',
    '080-012-00-0': 'organic mercury compound',
    '081-001-00-3': 'the metal, not an ion',
    '082-002-00-1': 'lead alkyls, organometallic',
    '082-013-00-1': 'the metal, not an ion', '082-014-00-7': 'the metal, not an ion',
    '092-001-00-8': 'the metal, not an ion',
}
CLP_SKIP.update({
    '015-001-00-1': 'white phosphorus; the element',
    '015-003-00-2': 'calcium phosphide; classified for the phosphine it releases',
    '015-004-00-8': 'aluminium phosphide; classified for the phosphine it releases',
    '015-005-00-3': 'magnesium phosphide; classified for the phosphine it releases',
    '015-006-00-9': 'zinc phosphide; classified for the phosphine it releases',
    '015-007-00-4': 'volatile molecular halide; the liquid and its hydrolysis products drive the classification',
    '015-008-00-X': 'volatile molecular halide; its hydrolysis products drive the classification',
    '015-181-00-1': 'phosphine; the P(3-) hydride gas',
    '015-200-00-3': 'indium phosphide; a single compound (IARC also classifies it alone, Group 2A)',
})
# Index groups made up of molecules rather than salts of a cation; any entry not listed above
# is skipped with this reason.
CLP_DEFAULT_SKIP = {
    '001': 'hydrogen compound',
    '006': 'carbon compound (cyanides, carbon monoxide, phosgene and similar)',
    '007': 'nitrogen compound (hydrazines, nitrogen oxides and similar molecules)',
    '008': 'oxygen compound',
    '015': 'organophosphorus compound',
}

# When an element's supply index is borrowed from another series, the ion panel says so.
HHI_PROXY = {**{e: 'follows platinum, whose mining yields it' for e in ['Rh', 'Ru', 'Ir', 'Os']},
             'Hf': 'follows zircon, its source',
             **{e: 'the rare earths as a group' for e in ['Y', 'La', 'Ce', 'Pr', 'Nd', 'Sm', 'Eu', 'Gd', 'Tb', 'Dy', 'Ho', 'Er', 'Tm', 'Yb', 'Lu']}}
# Elements USGS covers without a usable split by country.
HHI_NONE = {'B': 'USGS reports boron production by country in forms that cannot be added together (refined borates, ulexite, boric oxide equivalent), so there is no index',
            'Ge': 'USGS gives no production by country for germanium',
            'Sc': 'USGS gives only a world total for scandium',
            'He': 'not used: Alin lists no helium cation'}

# How far each Annex VI entry reaches: 'group' covers the ion's compounds as a group, 'oxide' is the
# ion's own oxide (or boric acid, the hydrated oxide), anything else is a single compound or a few.
CLP_GROUP = {'004-002-00-2', '024-017-00-8', '033-005-00-1', '080-002-00-6', '081-002-00-9', '082-001-00-6', '092-002-00-3'}
CLP_OXIDE = {'004-003-00-8', '005-007-00-2', '005-008-00-8', '023-001-00-8', '024-001-00-0', '028-003-00-2', '028-004-00-8',
             '028-005-00-3', '033-003-00-0', '033-004-00-6', '048-002-00-0', '052-002-00-6', '076-001-00-5'}
for _k, _v in CLP_USE.items():
    _v['scope'] = 'group' if _k in CLP_GROUP else 'oxide' if _k in CLP_OXIDE else 'compound'

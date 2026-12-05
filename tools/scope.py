"""Which parts of the map become Shattered World nations, and which become barren.

Edit VARIANTS and re-run generate.py --variant <name>. Names are keys from map_data/definitions.txt.
Order of checks: EXCLUDE > IN_SCOPE > BARREN. Anything matching nothing is left vanilla.
"""

LAND_CONTINENTS = ['europe', 'africa', 'asia', 'america', 'oceania']
NEAR_EAST = {
    'region': ['egypt_region', 'maghreb_region', 'macaronesia_region', 'anatolia_region',
               'arabia_region', 'crescent_region', 'persia_region', 'khorasan_region'],
    'area': ['levant_area'],
}

# One entry per mod. IN_SCOPE: every settled province becomes a nation.
# BARREN: countries removed, land turned into wasteland (uncolonisable).
VARIANTS = {
    # base mod: the whole settled world shattered
    'base': dict(IN_SCOPE={'continent': LAND_CONTINENTS}, BARREN={}),
    # submod: Europe and surroundings + Africa + New World; rest of Asia barren
    'europe': dict(IN_SCOPE={'continent': ['europe', 'africa', 'america', 'oceania'], **NEAR_EAST},
                   BARREN={'continent': ['asia']}),
    # submod: Asia + Africa + New World; Europe barren (Urals, Bosporus, Gibraltar).
    # The Caucasus is in EU5's europe continent but geographically Asian, so it stays in.
    'asia': dict(IN_SCOPE={'continent': ['asia', 'africa', 'america', 'oceania'], 'region': ['caucasus_region']},
                 BARREN={'continent': ['europe']}),
}

IN_SCOPE, BARREN = {}, {}


def set_variant(name):
    global IN_SCOPE, BARREN, SETTLED_ONLY
    IN_SCOPE, BARREN = VARIANTS[name]['IN_SCOPE'], VARIANTS[name]['BARREN']
    # Only land held by a real state in 1337 is used (August: applies everywhere).
    # Land held by tribes (pop-type countries) or nobody stays as it is, and those tribes are kept.
    SETTLED_ONLY = IN_SCOPE


set_variant('base')

# Never touched, even if matched above.
EXCLUDE = {
    'area': [],
    'province': [],
}

# Location topographies that are not settleable land.
NON_LAND_TOPOGRAPHY = {
    'coastal_ocean', 'deep_ocean', 'inland_sea', 'lakes', 'high_lakes', 'narrows', 'ocean',
    'salt_pans',
}


def _match(rule, d, prov):
    return (d['continent'] in rule.get('continent', ()) or d['subcontinent'] in rule.get('subcontinent', ())
            or d['region'] in rule.get('region', ()) or d['area'] in rule.get('area', ())
            or prov in rule.get('province', ()))


def settled_only(prov, d):
    return _match(SETTLED_ONLY, d, prov)


def classify(prov, d):
    """'scope', 'barren' or None (vanilla)."""
    if _match(EXCLUDE, d, prov):
        return None
    if _match(IN_SCOPE, d, prov):
        return 'scope'
    if _match(BARREN, d, prov):
        return 'barren'
    return None

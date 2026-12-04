"""Which parts of the map become Shattered World nations, and which become barren.

Edit these lists and re-run generate.py. Names are keys from map_data/definitions.txt.
Order of checks: EXCLUDE > IN_SCOPE > BARREN. Anything matching nothing is left vanilla.
"""

# Every province in these becomes an independent nation.
IN_SCOPE = {
    'continent': ['europe'],
    'region': ['egypt_region', 'maghreb_region', 'macaronesia_region', 'anatolia_region'],
    'area': ['levant_area'],
}

# Countries here are removed and the land left empty (barren mechanism: see PLAN.md).
BARREN = {
    'continent': ['asia'],
    'region': ['crescent_region'],  # what of the crescent is not Levant (Iraq, Jazira)
}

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


def classify(prov, d):
    """'scope', 'barren' or None (vanilla)."""
    if _match(EXCLUDE, d, prov):
        return None
    if _match(IN_SCOPE, d, prov):
        return 'scope'
    if _match(BARREN, d, prov):
        return 'barren'
    return None

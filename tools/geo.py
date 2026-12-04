"""Map hierarchy from definitions.txt: continent > subcontinent > region > area > province > locations."""
import pdx


def blocks(b):
    return [(k, v) for k, op, v in b if isinstance(v, list) and k]


def load(path):
    provinces = {}  # province -> dict(continent, subcontinent, region, area, locations)
    for cont, cb in blocks(pdx.read(path)):
        for sub, sb in blocks(cb):
            for reg, rb in blocks(sb):
                for area, ab in blocks(rb):
                    for prov, pb in blocks(ab):
                        provinces[prov] = dict(continent=cont, subcontinent=sub, region=reg,
                                               area=area, locations=pdx.values(pb))
    return provinces

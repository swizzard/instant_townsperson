from csv import DictReader

def get_reader(pth):
    with open(pth) as f:
        txt = f.readlines()
    return DictReader(txt)


def _long_enough(v):
    return len(v) >= 2 and v not in {'mrs', 'ms', 'mr'}

def _split_name(n):
    splt = [v.rstrip('.') for v in n.lower().split(' ')]
    out = [[], []]
    match splt:
        case [''] | []:
            pass
        case [f]:
            if _long_enough(f):
                out[0].append(f)
        case [f, l]:
            if _long_enough(f):
                out[0].append(f)
            if _long_enough(l):
                out[1].append(l)
        case [f, m, l]:
            if _long_enough(f):
                out[0].append(f)
                if _long_enough(m):
                    out[0].append(f'{f} {m}')
            if _long_enough(l):
                out[1].append(l)
        case [f, *ms, l]:
            if _long_enough(f):
                out[0].append(f)
            a = ''
            for m in ms:
                if _long_enough(m):
                    out[0].append(m)
                    if a:
                        a = f'{a} {m}'
                        out[0].append(a)
                    else:
                        a = m
            if _long_enough(l):
                out[1].append(l)
    return out


def _extract_names(row):
    fn = row['fullName']
    if fn is None:
        return
    m = set()
    f = set()
    l = set()
    sex = row['sex']
    mother = row['motherFullName']
    father = row['fatherFullName']
    spouse = row['spouseFullName']
    [fs, ls] = _split_name(fn)
    if mother:
        [mf, ml] = _split_name(mother)
        f.update(mf)
        l.update(ml)
    if father:
        [ff, fl] = _split_name(father)
        m.update(ff)
        l.update(fl)
    if spouse:
        [sf, sl] = _split_name(spouse)
        l.update(sl)
    else:
        sf = None
    l.update(ls)
    if row['sex'] == 'Female':
        f.update(fs)
        if sf:
            m.update(sf)
    elif row['sex'] == 'Male':
        m.update(fs)
        if sf:
            f.update(sf)
    return {'men': m, 'women': f, 'last': l}


def extract_names(reader):
    men_first = set()
    women_first = set()
    last = set()
    for row in reader:
        if (names := _extract_names(row)) is not None:
            men_first.update(names['men'])
            women_first.update(names['women'])
            last.update(names['last'])
    return {'men': men_first, 'women': women_first, 'last': last}

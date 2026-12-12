"""ETABSAgent: writes the designed building as an ETABS text model (.e2k), ready to import and analyse.

What goes into the model (units kN, m):
  * stories    : one per full floor (floor_height) + a MUMTY story over the stair bay
  * grids      : the same A, B, C ... / 1, 2, 3 ... lines as the drawings (origin at grid A-1)
  * columns    : at every corner of a built bay (L / T / stepped footprints included), fixed at the base
  * beams      : on every edge of a built bay at every floor level (depth from span / 12, min 350 mm)
  * slabs      : one per bay, with openings at the stair bay, light wells and the double-height bay (level 1)
  * loads      : Dead (self weight), SDL (floor finish, roof finish, false ceiling, brick walls drawn on each
                 floor as beam line loads minus windows/doors, half-bay partitions as slab loads, parapets),
                 Live / LiveStorage / LiveRoof (by room use, NBC 103),
                 EQX / EQY for the ultimate and serviceability limit states: NBC 105 user coefficients
                 (nepali_house/seismic.py) with +/- 0.1 b accidental eccentricity (cl. 5.7)
  * stiffness  : cracked-section property modifiers, NBC 105 cl. 3.4 Table 3-1 (beams 0.35, columns 0.70,
                 shear 0.40)
  * mass       : self weight + SDL + 0.3 live + 0.6 storage live, roof live nil (NBC 105 cl. 5.2, Table 5-1)
  * combos     : NBC 105 cl. 3.6.1 - 1.2DL + 1.5LL and DL + lambda LL +/- E, ULS and SLS
  * diaphragm  : rigid, one per floor level
  Keywords follow e2k files exported by ETABS 21 (materials, sections, SEISMIC, MASSSOURCELOAD, ...).
The model is a starting point for analysis: check sections, loads and seismic parameters before design.
"""
import datetime
import math

from .base import Agent

GAMMA_BRICK = 19.0                 # kN/m3 brick masonry with plaster (NBC 102 order of magnitude)
GAMMA_RCC = 25.0
FLOOR_FINISH = 1.0                 # kN/m2 screed + tiles
ROOF_FINISH = 1.5                  # kN/m2 waterproofing + screed + tiles
CEILING = {"none": 0.0, "pvc": 0.10, "gypsum": 0.20, "wooden": 0.30}
LIVE = {                           # kN/m2, NBC 103 style values for residential buildings
    "default": 2.0, "stair": 3.0, "lobby": 3.0, "passage": 3.0, "balcony": 3.0, "verandah": 3.0,
    "shop": 4.0, "godown": 5.0, "store": 2.5, "parking": 2.5, "open_terrace": 1.5, "roof": 1.5,
}
OPEN_TYPES = {"verandah", "balcony", "open_terrace", "light_well"}
DOOR_H, WIN_H = 2.1, 1.5


def _ft(x):
    return f"{x:.4f}".rstrip("0").rstrip(".") if abs(x) > 1e-9 else "0"


# ETABS versions the .e2k can be written for. Each profile was checked against .e2k files exported by that
# version (public examples on GitHub and the user's own ETABS 21 exports):
#   legacy        ETABS 9.x text format (MATERIAL M/W, SHAPE "Rectangular", LOADCASE ... "QUAKE", "USER_COEFF",
#                 MASSOPTIONS, COMBO ... "ADD"), checked on a 9.7.3 export
#   grade         MATERIAL ... GRADE "..."                       (18.1 and later)
#   area_diaph    AREAASSIGN ... DIAPH "D1"                      (19.1 and later)
#   add_restraint AREAASSIGN ... ADDRESTRAINT "No"               (20.3 and later)
#   frame_mesh    LINEASSIGN ... MINNUMSTA / MAXSTASPC AUTOMESH  (18.1 and later)
#   combo_design  COMBO ... DESIGN "Concrete" COMBOTYPE "Strength" (19.1 and later)
#   pref          CONCRETEPREFERENCE line: "old" (16.2 layout) or "new" (18.1 and later); IS 456:2000 as in 21.0
# All modern versions export a "Modal - Eigen" case and ACTIVEDOF; ETABS 9 uses DYNAMICS ... "EIGEN".
# The diaphragm is also assigned on every joint (POINTASSIGN ... DIAPH), which all versions read.
ETABS_VERSIONS = {
    "9.7": {"version": "9.7.4", "legacy": True, "checked": "9.7.3"},
    "16": {"version": "16.2.1", "grade": False, "area_diaph": False, "add_restraint": False, "frame_mesh": False,
           "combo_design": False, "pref": "old", "checked": "16.2.0, 16.2.1"},
    "17": {"version": "17.0.1", "grade": False, "area_diaph": False, "add_restraint": False, "frame_mesh": False,
           "combo_design": False, "pref": "old", "checked": ""},
    "18": {"version": "18.1.1", "grade": True, "area_diaph": False, "add_restraint": False, "frame_mesh": True,
           "combo_design": False, "pref": "new", "checked": "18.1.1"},
    "19": {"version": "19.1.0", "grade": True, "area_diaph": True, "add_restraint": False, "frame_mesh": True,
           "combo_design": True, "pref": "new", "checked": "19.1.0"},
    "20": {"version": "20.3.0", "grade": True, "area_diaph": True, "add_restraint": True, "frame_mesh": True,
           "combo_design": True, "pref": "new", "checked": "20.1.0, 20.3.0"},
    "21": {"version": "21.0.0", "grade": True, "area_diaph": True, "add_restraint": True, "frame_mesh": True,
           "combo_design": True, "pref": "new", "checked": "21.0.0"},
    "22": {"version": "22.6.0", "grade": True, "area_diaph": True, "add_restraint": True, "frame_mesh": True,
           "combo_design": True, "pref": "new", "checked": "22.6.0"},
}
DEFAULT_ETABS_VERSION = "21"


def etabs_profile(version):
    v = str(version or DEFAULT_ETABS_VERSION).strip()
    key = v if v in ETABS_VERSIONS else v.split(".")[0]
    if key not in ETABS_VERSIONS:
        raise ValueError(f"ETABS version {version} is not supported - use one of {', '.join(ETABS_VERSIONS)}")
    return key, ETABS_VERSIONS[key]


class ETABSAgent(Agent):
    name = "ETABSAgent"

    def write(self, b, path, version=None):
        from ..footprint import cells as built_cells
        R, br, g = b.rules, b.brief, b.grid
        vkey, V = etabs_profile(version or getattr(br, "etabs_version", "") or DEFAULT_ETABS_VERSION)
        legacy = V.get("legacy", False)
        from ..seismic import nbc105
        seis = nbc105(b)                                   # NBC 105:2020 coefficients (None without rules)
        fh = R["floor_height"]
        nfl = br.floors
        built = built_cells(b)
        ox, oy = g.xs[0], g.ys[0]
        X = lambda x: x - ox
        Y = lambda y: y - oy
        st = next((r for r in b.rooms if r.type == "stair" and r.cell), None)
        stair_cell = st.cell if st else None
        wells = set(b.light_wells)
        dh_cell = b.double_height["cell"] if b.double_height else None
        ext_t = R["structure"]["wall_thickness"]
        int_t = R["structure"].get("internal_wall_thickness", ext_t)
        col = R["structure"]["column_size"] if nfl <= 3 else (0.35 if nfl == 4 else 0.40)
        slab_t = R.get("slab_depth", 0.125)
        top_level = nfl                                   # roof (terrace) level
        mumty = br.terrace_floor and stair_cell is not None
        L = []
        w = L.append

        # ---------------------------------------------------------------- header, controls
        w(f"$ File {path} written {datetime.date.today():%m/%d/%Y} by Nepali House Drawing System")
        w("")
        w("$ PROGRAM INFORMATION")
        w(f'  PROGRAM  "ETABS"  VERSION "{V["version"]}"')
        w(f'$ Format for ETABS {vkey}' + (f' (checked against exports of {V["checked"]})' if V["checked"]
                                         else ' (no example export found: written in the ETABS 16 format)'))
        w("")
        w("$ CONTROLS")
        w('  UNITS  "KN"  "M"' if legacy else '  UNITS  "KN"  "M"  "C"')
        w(f'  TITLE1  "{br.name}"' if legacy else f'  TITLE2  "{br.name}"')   # what each version exports
        w(f'$ Concept model - {br.use_type}, {nfl} floor(s), owner {br.owner or "-"}')
        w("")

        # ---------------------------------------------------------------- stories
        names = {k: f"Story{k}" for k in range(1, nfl + 1)}
        w("$ STORIES - IN SEQUENCE FROM TOP")
        if mumty:
            w(f'  STORY "MUMTY"  HEIGHT {_ft(R.get("mumty_height", 2.7))}')
        for k in range(nfl, 0, -1):
            sim = ' MASTERSTORY "Yes"' if k == nfl else f' SIMILARTO "{names[nfl]}"'   # spacing as ETABS writes it
            w(f'  STORY "{names[k]}"  HEIGHT {_ft(fh)}{sim}')
        w('  STORY "Base"  ELEV 0')
        w("")

        # ---------------------------------------------------------------- grids
        w("$ GRIDS")
        if legacy:
            w('  COORDSYSTEM "GLOBAL"  TYPE "CARTESIAN"  BUBBLESIZE 1.25')
            for i, x in enumerate(g.xs):
                w(f'  GRID "GLOBAL"  LABEL "{chr(65 + i)}"  DIR "X"  COORD {_ft(X(x))}  GRIDTYPE  "PRIMARY"    '
                  'BUBBLELOC "DEFAULT"  GRIDHIDE "NO"')
            for j, y in enumerate(g.ys):
                w(f'  GRID "GLOBAL"  LABEL "{j + 1}"  DIR "Y"  COORD {_ft(Y(y))}  GRIDTYPE  "PRIMARY"    '
                  'BUBBLELOC "SWITCHED"  GRIDHIDE "NO"')
        else:
            w('  GRIDSYSTEM "G1"  TYPE "CARTESIAN"  BUBBLESIZE 1.25')
            for i, x in enumerate(g.xs):
                w(f'  GRID "G1"  LABEL "{chr(65 + i)}"  DIR "X"  COORD {_ft(X(x))} VISIBLE "Yes"  BUBBLELOC "End"')
            for j, y in enumerate(g.ys):
                w(f'  GRID "G1"  LABEL "{j + 1}"  DIR "Y"  COORD {_ft(Y(y))} VISIBLE "Yes"  BUBBLELOC "Start"')
        w("")

        # ---------------------------------------------------------------- materials
        fck = 20.0
        E = 5000 * math.sqrt(fck) * 1000
        w("$ MATERIAL PROPERTIES")
        if legacy:      # ETABS 9: mass and weight per volume; rebar yield on the concrete material
            w(f'  MATERIAL  "M20"  M {GAMMA_RCC / 9.80665:.6f}  W {_ft(GAMMA_RCC)}  TYPE "ISOTROPIC"  E {E:.0f}  '
              'U 0.2  A 1E-05')
            w(f'  MATERIAL  "M20"  DESIGNTYPE "CONCRETE"  FY 500000  FC {fck * 1000:.0f}  FYS 500000')
        else:
            gr = (lambda t: f'GRADE "{t}"    ') if V["grade"] else (lambda t: "")
            w(f'  MATERIAL  "M20"    TYPE "Concrete"    {gr("M20")}WEIGHTPERVOLUME {_ft(GAMMA_RCC)}')
            w(f'  MATERIAL  "M20"    SYMTYPE "Isotropic"  E {E:.0f}  U 0.2  A 1E-05')
            w(f'  MATERIAL  "M20"    FC {fck * 1000:.0f}')
            w(f'  MATERIAL  "Fe500"    TYPE "Rebar"    {gr("HYSD Grade 500")}WEIGHTPERVOLUME 76.9729')
            w('  MATERIAL  "Fe500"    SYMTYPE "Uniaxial"  E 200000000  A 1.17E-05')
            w('  MATERIAL  "Fe500"  FY 500000  FU 545000 FYE 550000  FUE 599500')
        w("")

        # ---------------------------------------------------------------- sections
        def beam_depth(span):
            # rounded: 14 * 0.025 is 0.35000000000000003, which made a second "B230X350" section
            return round(max(0.35, math.ceil(span / 12 / 0.025 - 1e-9) * 0.025), 3)
        spans = [g.xs[i + 1] - g.xs[i] for i in range(g.nx)] + [g.ys[j + 1] - g.ys[j] for j in range(g.ny)]
        depths = sorted({beam_depth(s) for s in spans})
        bsec = lambda d: f"B230X{round(d * 1000)}"
        csec = f"C{round(col * 1000)}X{round(col * 1000)}"
        ck = seis["cracked"] if seis else {"beam": 0.35, "column": 0.70, "shear": 0.40}
        shape = "Rectangular" if legacy else "Concrete Rectangular"
        w("$ FRAME SECTIONS")
        w(f'  FRAMESECTION  "{csec}"  MATERIAL "M20"  SHAPE "{shape}"  D {_ft(col)} B {_ft(col)} ')
        for d in depths:
            w(f'  FRAMESECTION  "{bsec(d)}"  MATERIAL "M20"  SHAPE "{shape}"  D {_ft(d)} B 0.23 ')
        # cracked-section stiffness, NBC 105 cl. 3.4 Table 3-1 (flexure EcIg x factor, shear 0.40 EcAw).
        # ETABS 9 exports show only JMOD / I2MOD / I3MOD, so the shear-area factor is left to the user there.
        mods = (lambda f: f'I2MOD {_ft(f)}  I3MOD {_ft(f)}') if legacy else \
            (lambda f: f'A2MOD {_ft(ck["shear"])} A3MOD {_ft(ck["shear"])} I2MOD {_ft(f)} I3MOD {_ft(f)} ')
        w(f'  FRAMESECTION  "{csec}"  {mods(ck["column"])}')
        for d in depths:
            w(f'  FRAMESECTION  "{bsec(d)}"  {mods(ck["beam"])}')
        w("")
        if legacy:
            w("$ REBAR DEFINITIONS")
            w('  REBARDEFINITION  "16d"  AREA  2.011E-04  DIA  0.016')
            w('  REBARDEFINITION  "8d"  AREA  5.03E-05  DIA  0.008')
            w("")
            w("$ CONCRETE SECTIONS")
            w(f'  CONCRETESECTION  "{csec}"  TYPE "COLUMN"  PATTERN "R-3-3"  TRANSREINF "TIES"  COVER 0.04  '
              'REBAR "16d"  DESIGNCHECK "DESIGN"')
            for d in depths:
                w(f'  CONCRETESECTION  "{bsec(d)}"  TYPE "BEAM"  COVERTOP 0.04  COVERBOTTOM 0.04  ATI 0  ABI 0  '
                  'ATJ 0  ABJ 0')
        else:
            w("$ CONCRETE SECTIONS")
            w(f'  CONCRETESECTION  "{csec}"  LONGBARMATERIAL "Fe500"  CONFINEBARMATERIAL "Fe500"  TYPE "Column"  '
              f'PATTERN "R-5-3"  TRANSREINF "TIES"  DESIGNCHECK "DESIGN"  COVER 0.04 LONGBARAREA 0.0002011 '
              f'CONFINEBARAREA 5.03E-05 CONFINEBARSPACING 0.15 NUMCONFINEBARS3 3 NUMCONFINEBARS2 3 ')
            for d in depths:
                w(f'  CONCRETESECTION  "{bsec(d)}"  LONGBARMATERIAL "Fe500"  CONFINEBARMATERIAL "Fe500"  TYPE "Beam"  '
                  f'COVERTOP 0.04 COVERBOTTOM 0.04 ATI 0 ABI 0 ATJ 0 ABJ 0 ')
        w("")
        w("$ WALL/SLAB/DECK PROPERTIES" if legacy else "$ SLAB PROPERTIES")
        slab_props = [(f"S{round(slab_t * 1000)}", slab_t)] + ([("S100", 0.1)] if mumty else [])
        for nm, t in slab_props:
            if legacy:
                w(f'  SHELLPROP  "{nm}"  MATERIAL "M20"  PROPTYPE "SLAB"  TYPE "SHELL"  PLATETYPE "THIN"  '
                  f'TM {_ft(t)}  TB {_ft(t)}')
            else:
                w(f'  SHELLPROP  "{nm}"  PROPTYPE  "Slab"  MATERIAL "M20"  MODELINGTYPE "ShellThin"  '
                  f'SLABTYPE "Slab"  SLABTHICKNESS {_ft(t)}')
        w("")
        w("$ DIAPHRAGM NAMES")
        w('  DIAPHRAGM "D1"    TYPE RIGID')
        w("")

        # ---------------------------------------------------------------- geometry (plan objects)
        pid = {}

        def P(i, j):
            if (i, j) not in pid:
                pid[(i, j)] = str(len(pid) + 1)
            return pid[(i, j)]
        nodes = sorted({(i + di, j + dj) for (i, j) in built for di in (0, 1) for dj in (0, 1)})
        for n in nodes:
            P(*n)
        segs = set()
        for (i, j) in built:
            segs |= {((i, j), (i + 1, j)), ((i, j + 1), (i + 1, j + 1)), ((i, j), (i, j + 1)), ((i + 1, j), (i + 1, j + 1))}
        segs = sorted(segs)
        mumty_nodes, mumty_segs = set(), set()
        if mumty:
            i, j = stair_cell
            mumty_nodes = {(i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1)}
            mumty_segs = {((i, j), (i + 1, j)), ((i, j + 1), (i + 1, j + 1)), ((i, j), (i, j + 1)), ((i + 1, j), (i + 1, j + 1))}

        w("$ POINT COORDINATES")
        for (i, j), p in sorted(pid.items(), key=lambda kv: int(kv[1])):
            w(f'  POINT "{p}"  {_ft(X(g.xs[i]))} {_ft(Y(g.ys[j]))}')
        w("")
        cid = {n: f"C{k + 1}" for k, n in enumerate(nodes)}
        bid = {s: f"B{k + 1}" for k, s in enumerate(segs)}
        cells_sorted = sorted(built)
        fid = {c: f"F{k + 1}" for k, c in enumerate(cells_sorted)}
        w("$ LINE CONNECTIVITIES")
        for n in nodes:
            w(f'  LINE  "{cid[n]}"  COLUMN  "{P(*n)}"  "{P(*n)}"  1')
        for s in segs:
            w(f'  LINE  "{bid[s]}"  BEAM  "{P(*s[0])}"  "{P(*s[1])}"  0')
        w("")
        w("$ AREA CONNECTIVITIES")
        for c in cells_sorted:
            i, j = c
            w(f'  AREA "{fid[c]}"  FLOOR  4  "{P(i, j)}"  "{P(i + 1, j)}"  "{P(i + 1, j + 1)}"  "{P(i, j + 1)}"  0  0  0  0')
        w("")

        # ---------------------------------------------------------------- assigns
        w("$ POINT ASSIGNS")
        for n in nodes:
            w(f'  POINTASSIGN  "{P(*n)}"  "Base"  RESTRAINT "UX UY UZ RX RY RZ"')
        for k in range(1, nfl + 1):                 # rigid diaphragm on every joint of each floor (all versions)
            for n in nodes:
                w(f'  POINTASSIGN  "{P(*n)}"  "{names[k]}"  DIAPH "D1"')
        if mumty:
            for n in sorted(mumty_nodes):
                w(f'  POINTASSIGN  "{P(*n)}"  "MUMTY"  DIAPH "D1"')
        w("")
        span_of = lambda s: abs(g.xs[s[1][0]] - g.xs[s[0][0]]) + abs(g.ys[s[1][1]] - g.ys[s[0][1]])
        mesh = not legacy and V["frame_mesh"]
        col_x = '  MINNUMSTA 3 AUTOMESH "YES"  MESHATINTERSECTIONS "YES"' if mesh else ""
        beam_x = '  MAXSTASPC 0.5 AUTOMESH "YES"  MESHATINTERSECTIONS "YES"' if mesh else ""
        w("$ LINE ASSIGNS")
        for k in range(1, nfl + 1):
            for n in nodes:
                w(f'  LINEASSIGN  "{cid[n]}"  "{names[k]}"  SECTION "{csec}"{col_x}')
            for s in segs:
                w(f'  LINEASSIGN  "{bid[s]}"  "{names[k]}"  SECTION "{bsec(beam_depth(span_of(s)))}"  CARDINALPT 8{beam_x}')
        if mumty:
            for n in sorted(mumty_nodes):
                w(f'  LINEASSIGN  "{cid[n]}"  "MUMTY"  SECTION "{csec}"{col_x}')
            for s in sorted(mumty_segs):
                w(f'  LINEASSIGN  "{bid[s]}"  "MUMTY"  SECTION "{bsec(beam_depth(span_of(s)))}"  CARDINALPT 8{beam_x}')
        w("")

        def has_slab(c, k):
            if c in wells or c == stair_cell:
                return False
            if k == 1 and c == dh_cell:
                return False
            return True
        def area_assign(a, story, sec):
            if legacy:
                return f'  AREAASSIGN  "{a}"  "{story}"  SECTION "{sec}"  OBJMESHTYPE "DEFAULT"'
            extra = ('DIAPH  "D1"  ' if V["area_diaph"] else 'OBJMESHTYPE "DEFAULT"  ') + \
                    ('ADDRESTRAINT "No"  ' if V["add_restraint"] else "")
            return (f'  AREAASSIGN  "{a}"  "{story}"  SECTION "{sec}"  {extra}CARDINALPOINT "TOP"  '
                    'TRANSFORMSTIFFNESSFOROFFSETS "No"')
        w("$ AREA ASSIGNS")
        slabs = {}
        for k in range(1, nfl + 1):
            for c in cells_sorted:
                if has_slab(c, k):
                    slabs.setdefault(k, []).append(c)
                    w(area_assign(fid[c], names[k], f"S{round(slab_t * 1000)}"))
        if mumty:
            w(area_assign(fid[stair_cell], "MUMTY", "S100"))
        w("")

        # ---------------------------------------------------------------- loads
        top_story = "MUMTY" if mumty else names[nfl]
        LIVES = ["Live", "LiveStorage", "LiveRoof"]        # lambda 0.3 / 0.6 / roof (nil in seismic weight)
        cd_of = lambda ls: (seis["Cd_uls"] if ls == "ULS" else seis["Cd_sls"]) if seis else 0.0
        if legacy:
            # ETABS 9: static load cases (no patterns); one seismic case per eccentricity side
            EQ = [(f"EQ{d}{sd}-{ls}", d, ls, f"{d}{'+' if sd == 'P' else '-'}ECC")
                  for ls in ("ULS", "SLS") for d in ("X", "Y") for sd in ("P", "N")]
            w("$ STATIC LOADS")
            w('  LOADCASE "Dead"  TYPE  "DEAD"  SELFWEIGHT  1')
            w('  LOADCASE "SDL"  TYPE  "DEAD"  SELFWEIGHT  0')
            for lv in LIVES:
                w(f'  LOADCASE "{lv}"  TYPE  "LIVE"  SELFWEIGHT  0')
            for nm, d, ls, dr in EQ:
                w(f'  LOADCASE "{nm}"  TYPE  "QUAKE"  SELFWEIGHT  0')
            if seis:
                for nm, d, ls, dr in EQ:
                    w(f'  SEISMIC "{nm}"  "USER_COEFF"    DIR "{dr}"  ECC {_ft(seis["ecc"])}  TOPSTORY "{top_story}"    '
                      f'BOTTOMSTORY "Base"    SHEARCOEFF {cd_of(ls):.4f}  HEIGHTEXPONENT {seis["k"]:.3f}')
        else:
            EQ = [(f"EQ{d}-{ls}", d, ls, f"{d} {d}+ECC {d}-ECC") for ls in ("ULS", "SLS") for d in ("X", "Y")]
            w("$ LOAD PATTERNS")
            w('  LOADPATTERN "Dead"  TYPE  "Dead"  SELFWEIGHT  1')
            w('  LOADPATTERN "SDL"  TYPE  "Dead"  SELFWEIGHT  0')
            for lv in LIVES:
                w(f'  LOADPATTERN "{lv}"  TYPE  "Live"  SELFWEIGHT  0')
            for nm, d, ls, dr in EQ:
                w(f'  LOADPATTERN "{nm}"  TYPE  "Seismic"  SELFWEIGHT  0')
            if seis:
                # NBC 105 Equivalent Static Method as an ETABS "User Coefficient" load (as ETABS 16-22 export it)
                for nm, d, ls, dr in EQ:
                    w(f'  SEISMIC "{nm}"  "User Coefficient"    DIR "{dr}"  ECC {_ft(seis["ecc"])}  '
                      f'TOPSTORY "{top_story}"    BOTTOMSTORY "Base"    SHEARCOEFF {cd_of(ls):.4f}  '
                      f'HEIGHTEXPONENT {seis["k"]:.3f}')
        w("")

        def rooms_at(f, x, y):
            return [r for r in b.rooms_on(f) if r.rect and r.rect[0] - 1e-6 <= x <= r.rect[2] + 1e-6
                    and r.rect[1] - 1e-6 <= y <= r.rect[3] + 1e-6]

        def room_at(f, x, y):
            rs = rooms_at(f, x, y)
            return min(rs, key=lambda r: (r.rect[2] - r.rect[0]) * (r.rect[3] - r.rect[1])) if rs else None

        terrace_f = nfl if br.terrace_floor else None    # floor index of the terrace floor (mumty level rooms)

        # line loads: walls standing on the beams of level k are the walls of floor k
        line_loads = []
        tot_wall = 0.0
        for k in range(1, nfl + 1):
            f = k                                  # floor whose walls sit on level-k beams
            on_roof = (k == nfl)
            for s in segs:
                (i0, j0), (i1, j1) = s
                x0, y0, x1, y1 = g.xs[i0], g.ys[j0], g.xs[i1], g.ys[j1]
                mx, my = (x0 + x1) / 2, (y0 + y1) / 2
                vert = abs(x0 - x1) < 1e-9
                d = 0.05
                pa = (mx - d, my) if vert else (mx, my - d)
                pb = (mx + d, my) if vert else (mx, my + d)
                # bays on either side (built or outside)
                ca = (i0 - 1, j0) if vert else (i0, j0 - 1)
                cb = (i0, j0) if vert else (i0, j0)
                ina, inb = ca in built, cb in built
                depth = beam_depth(span_of(s))
                Lseg = span_of(s)
                if on_roof:
                    ra = room_at(f, *pa) if (ina and br.terrace_floor) else None
                    rb = room_at(f, *pb) if (inb and br.terrace_floor) else None
                    enclosed = lambda r: r is not None and r.type not in OPEN_TYPES and r.type != "open_terrace"
                    if enclosed(ra) or enclosed(rb):
                        h = R.get("mumty_height", 2.7) - depth
                        t = ext_t if (not ina or not inb or not (enclosed(ra) and enclosed(rb))) else int_t
                    elif ina != inb:
                        h, t = R.get("parapet", 1.0), 0.115       # parapet on the roof edge
                    else:
                        continue
                    q = GAMMA_BRICK * t * h
                else:
                    ra = room_at(f, *pa) if ina else None
                    rb = room_at(f, *pb) if inb else None
                    if ina and inb:
                        if ra is None or rb is None or ra.id == rb.id:
                            continue
                        if any(o["floor"] == f and set(o["rooms"]) == {ra.id, rb.id} for o in getattr(b, "open_edges", [])):
                            continue
                        if ra.type in OPEN_TYPES and rb.type in OPEN_TYPES:
                            continue
                        t = int_t
                    else:
                        r_in = ra or rb
                        if r_in is None or r_in.type in ("verandah", "balcony"):
                            if r_in is not None and r_in.type == "balcony":
                                h, t = 1.0, 0.115             # balcony railing / parapet
                                line_loads.append((bid[s], names[k], GAMMA_BRICK * t * h))
                            continue
                        if r_in.type == "shop":
                            continue                          # shutter front
                        t = ext_t
                    h = fh - depth
                    # openings on this segment
                    opening = 0.0
                    for wd in b.windows:
                        if wd["floor"] == f and self._on(wd["p0"], wd["p1"], (x0, y0), (x1, y1)):
                            opening += wd["width"] * (WIN_H if wd["kind"] == "window" else 0.6)
                    for dd in list(getattr(b, "doors", [])) + ([b.entrance] if f == 0 and b.entrance else []):
                        if dd.get("floor", 0) == f and "p0" in dd and self._on(dd["p0"], dd["p1"], (x0, y0), (x1, y1)):
                            opening += math.dist(dd["p0"], dd["p1"]) * DOOR_H
                    q = GAMMA_BRICK * t * max(0.0, h * Lseg - opening) / Lseg
                if q > 0.05:
                    line_loads.append((bid[s], names[k], q))
                    tot_wall += q * Lseg
        if mumty:
            for s in sorted(mumty_segs):
                line_loads.append((bid[s], "MUMTY", GAMMA_BRICK * 0.115 * 0.3))   # small parapet on mumty roof

        # area loads per slab
        area_sdl, area_live = [], []                       # area_live: (area, story, kN/m2, pattern)
        for k, cs in slabs.items():
            f = k
            for c in cs:
                x0, y0, x1, y1 = g.cell_rect(c)
                A = (x1 - x0) * (y1 - y0)
                is_roof = (k == nfl)
                sdl = ROOF_FINISH if is_roof else FLOOR_FINISH
                live = LIVE["roof"] if is_roof else LIVE["default"]
                pat = "LiveRoof" if is_roof else "Live"
                rs = [r for r in b.rooms_on(f) if r.cell == c] if not (is_roof and not br.terrace_floor) else []
                if rs:
                    live = max(LIVE.get(r.type, LIVE["default"]) for r in rs)
                    if any(r.type == "godown" for r in rs):
                        pat = "LiveStorage"                 # storage: lambda 0.6 (NBC 105 Table 5-1)
                    elif is_roof and all(r.type in ("open_terrace",) for r in rs):
                        pat = "LiveRoof"                    # open roof: nil in the seismic weight
                    else:
                        pat = "Live"
                    if br.ceiling != "none" and any(r.type not in OPEN_TYPES for r in rs) and not is_roof:
                        sdl += CEILING.get(br.ceiling, 0.0)
                    halves = [r for r in rs if r.size == "half"]
                    if len({r.id for r in halves}) >= 2 or (len(halves) == 1 and len(rs) >= 2):
                        # partition between the two halves of the bay (no beam under it) -> equivalent UDL
                        Lp = (x1 - x0) if (y1 - y0) >= (x1 - x0) else (y1 - y0)
                        hp = (R.get("mumty_height", 2.7) if is_roof else fh) - slab_t
                        sdl += GAMMA_BRICK * int_t * hp * Lp / A
                area_sdl.append((fid[c], names[k], sdl))
                area_live.append((fid[c], names[k], live, pat))
        if mumty:
            area_sdl.append((fid[stair_cell], "MUMTY", ROOF_FINISH))
            area_live.append((fid[stair_cell], "MUMTY", 0.75, "LiveRoof"))

        w("$ FRAME OBJECT LOADS")
        for lbl, story, q in line_loads:
            w(f'  LINELOAD  "{lbl}"  "{story}"  TYPE "UNIFF"  DIR "GRAV"  LC "SDL"  FVAL {q:.3f}')
        w("")
        w("$ SHELL OBJECT LOADS")
        for lbl, story, q in area_sdl:
            w(f'  AREALOAD  "{lbl}"  "{story}"  TYPE "UNIFF"  DIR "GRAV"  LC "SDL"  FVAL {q:.3f}')
        for lbl, story, q, pat in area_live:
            w(f'  AREALOAD  "{lbl}"  "{story}"  TYPE "UNIFF"  DIR "GRAV"  LC "{pat}"  FVAL {q:.3f}')
        w("")

        # ---------------------------------------------------------------- cases, mass, combos
        if not legacy:
            w("$ ANALYSIS OPTIONS")
            w('  ACTIVEDOF "UX UY UZ RX RY RZ"')
            w("")
            w("$ LOAD CASES")                    # modal: periods / mode shapes (NBC 105 cl. 5.1, torsion cl. 5.5.2.1)
            w('  LOADCASE "Modal"  TYPE  "Modal - Eigen"  INITCOND  "PRESET"')
            w('  LOADCASE "Modal"  MAXMODES  12 MINMODES  1 EIGENSHIFTFREQ  0 EIGENCUTOFF  0 EIGENTOL  1E-09')
            for pat in ["Dead", "SDL"] + LIVES + [e[0] for e in EQ]:
                w(f'  LOADCASE "{pat}"  TYPE  "Linear Static"  INITCOND  "PRESET"')
                w(f'  LOADCASE "{pat}"  LOADPAT  "{pat}"  SF  1')
            w("")
        lam = seis["live"] if seis else 0.3
        lam_s = seis["live_storage"] if seis else 0.6
        lam_r = seis["roof_live_in_weight"] if seis else 0.0
        mass = [("SDL", 1), ("Live", lam), ("LiveStorage", lam_s), ("LiveRoof", lam_r)]
        if legacy:   # ETABS 9: mass from the loads; self weight comes in through the Dead case
            w("$ ANALYSIS OPTIONS")
            w('  ACTIVEDOF "UX UY UZ RX RY RZ"')
            w('  DYNAMICS  MODES 12  MODETYPE "EIGEN"  TOL 0.0000001')
            w('  MASSOPTIONS  GRAVITY 9.80665  SOURCE "LOADS"  LATERALONLY "YES"    STORYLEVELONLY "YES"')
            for pat, sf in [("Dead", 1)] + mass:
                if sf:
                    w(f'  MASSOPTIONS  LOAD "{pat}"  FACTOR {_ft(sf)}')
        else:
            w("$ MASS SOURCE")                   # NBC 105 cl. 5.2 / Table 5-1: DL + lambda LL, roof live nil
            w('  MASSSOURCE  "MsSrc1"    INCLUDEELEMENTS "Yes"    INCLUDEADDEDMASS "Yes"    INCLUDELOADS "Yes"    '
              'INCLUDEMOVE "No"    INCLUDELATERALMASS "Yes"    INCLUDEVERTICALMASS "No"    LUMPATSTORIES "Yes"    '
              'ISDEFAULT "Yes"')
            for pat, sf in mass:
                if sf:
                    w(f'  MASSSOURCELOAD  "MsSrc1"  "{pat}"  {_ft(sf)}')
        w("")
        w("$ LOAD COMBINATIONS")                 # NBC 105 cl. 3.6.1: 1.2DL + 1.5LL and DL + lambda LL + E
        dead = [("Dead", 1), ("SDL", 1)]
        live_l = [("Live", lam), ("LiveStorage", lam_s), ("LiveRoof", lam)]
        combos = [("1.2DL+1.5LL", [("Dead", 1.2), ("SDL", 1.2)] + [(lv, 1.5) for lv in LIVES])]
        for nm_eq, d, ls, dr in EQ:
            for sg, sn in ((1, "+"), (-1, "-")):
                combos.append((f"{ls}: DL+LL{sn}{nm_eq.rsplit('-', 1)[0]}", dead + live_l + [(nm_eq, sg)]))
        for nm, parts in combos:
            strength = not nm.startswith("SLS")          # ultimate combinations are the design (strength) ones
            if legacy:
                w(f'  COMBO "{nm}"  TYPE "ADD"' + ('  DESIGN "CONCRETE"' if strength else ""))
            else:
                w(f'  COMBO "{nm}"  TYPE "Linear Add"')
                if strength and V["combo_design"]:
                    w(f'  COMBO "{nm}"  DESIGN "Concrete"  COMBOTYPE "Strength"')
            for case, sf in parts:
                w(f'  COMBO "{nm}"  LOAD "{case}"  SF {_ft(sf)}' if legacy else
                  f'  COMBO "{nm}"  LOADCASE "{case}"  SF {_ft(sf)}')
        w("")
        code = R["structure"].get("concrete_design_code", "IS 456:2000")
        if not legacy:                            # concrete design code (ETABS 9 code names not verified: set it there)
            w("$ CONCRETE DESIGN PREFERENCES")
            if V["pref"] == "new":
                w(f'  CONCRETEPREFERENCE  CODE "{code}" THDESIGN "EVERYSTEP-ALL"    CONSIDERMINECCENTRICITY "YES"    '
                  'DESIGNFORBCCR "YES"')
            else:
                w(f'  CONCRETEPREFERENCE  CODE "{code}"THDESIGN "EVERYSTEP"    CONSIDERMINECCENTRICITY "YES"')
            w("")
        w("$ END OF MODEL FILE")
        with open(path, "w", encoding="utf-8", newline="\r\n") as fh_:
            fh_.write("\n".join(L) + "\n")

        n_cols = len(nodes) * nfl + (len(mumty_nodes) if mumty else 0)
        n_beams = len(segs) * nfl + (len(mumty_segs) if mumty else 0)
        n_slabs = sum(len(v) for v in slabs.values()) + (1 if mumty else 0)
        self.say(b, f"ETABS model written: {path} - {nfl} storey(s){' + mumty' if mumty else ''}, "
                    f"{n_cols} columns ({csec}), {n_beams} beams ({', '.join(bsec(d) for d in depths)}), "
                    f"{n_slabs} slab panels, {len(line_loads)} wall/parapet line loads"
                    + (f"; {seis['code']} seismic Cd {seis['Cd_uls']:.3f} (ULS) / {seis['Cd_sls']:.3f} (SLS), "
                       f"k {seis['k']:.2f}, ecc {seis['ecc']}, cracked sections (beams {ck['beam']}, columns "
                       f"{ck['column']})." if seis else "."))
        self.say(b, f"ETABS file format: ETABS {vkey} (VERSION {V['version']})"
                    + ("" if V["checked"] else " - no example export of this version was available; written in "
                                               "the ETABS 16 format, check the import"))
        b.etabs = {"path": str(path), "version": vkey, "columns": n_cols, "beams": n_beams, "slabs": n_slabs, "column": csec,
                   "beams_sections": [bsec(d) for d in depths], "line_loads": len(line_loads), "seismic": seis}
        return path

    @staticmethod
    def _on(q0, q1, a, c, eps=1e-4):
        """opening q0-q1 lies on segment a-c (collinear and inside)"""
        (ax, ay), (cx, cy) = a, c
        if abs(ax - cx) < eps:
            if abs(q0[0] - ax) > eps or abs(q1[0] - ax) > eps:
                return False
            lo, hi = sorted((ay, cy))
            return lo - eps <= min(q0[1], q1[1]) and max(q0[1], q1[1]) <= hi + eps
        if abs(q0[1] - ay) > eps or abs(q1[1] - ay) > eps:
            return False
        lo, hi = sorted((ax, cx))
        return lo - eps <= min(q0[0], q1[0]) and max(q0[0], q1[0]) <= hi + eps

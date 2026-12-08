# Bajracharya Niwas

- Plot: 16.31 x 18.17 m (7.91 aana), **S-facing**, use: **residential**, 2 floors + terrace/mumty
- Setbacks: bottom 1.50 m (road, S), top 1.50 m (neighbour, N), left 1.50 m (neighbour, W), right 1.50 m (neighbour, E)
- House shape: rectangle
- Windows allowed on: bottom, left, right, top; inner bays lit by: double-height living room in bay (1, 0) (tall windows, lights bays [(1, 1)])
- Finish basic, false ceiling gypsum, kitchen open, Vastu prefer
- Design level: **standard**

## Open land, parking and garden

- Open land outside the house and the road right-of-way: 113.4 m2 (road widening strip 13.9 m2 kept free)
- Parking: none

## Cost estimate (planning level, NPR)

| Item | NPR |
|---|---:|
| structure finish | 10,035,653 |
| false ceiling | 179,959 |
| modular kitchen | 150,000 |
| open terrace | 605,815 |
| light wells | 0 |
| contingency | 1,097,143 |
| total | 12,068,571 |

Built-up: 2,867 sq ft; budget NPR 16,000,000

## Finish x false-ceiling options (NPR lakh, same plan)

| Finish \ Ceiling | none | PVC | gypsum | wooden |
|---|---:|---:|---:|---:|
| basic | 118.7 ✓ | 120.3 ✓ | **120.7** ✓ | 125.5 ✓ |
| standard | 160.3 | 161.9 | 162.3 | 167.2 |
| premium | 227.8 | 229.4 | 229.8 | 234.6 |

## Rooms

| Floor | Room | Size | Zone | Vastu |
|---|---|---|---|---|
| GROUND FLOOR | dining1_F0 | 11'-11" x 26'-0" | E | 2 |
| GROUND FLOOR | guest_bed1_F0 | 11'-11" x 14'-6" | NW | 3 |
| GROUND FLOOR | kitchen1_F0 | 11'-11" x 11'-5" | SE | 4 |
| GROUND FLOOR | living1_F0 | 23'-10" x 11'-5" | S | 0 |
| GROUND FLOOR | passage3_F0 | 17'-11" x 11'-5" | C |  |
| GROUND FLOOR | stair_F0 | 11'-11" x 14'-6" | N | 0 |
| GROUND FLOOR | toilet1_F0 | 6'-0" x 11'-5" | W | 2 |
| FIRST FLOOR | bed1_F1 | 11'-11" x 11'-5" | SE | 0 |
| FIRST FLOOR | double_height1_F1 | 11'-11" x 11'-5" | S | 0 |
| FIRST FLOOR | family1_F1 | 11'-11" x 14'-6" | NE | 2 |
| FIRST FLOOR | lobby1_F1 | 11'-11" x 14'-6" | NW | 0 |
| FIRST FLOOR | master_bed1_F1 | 11'-11" x 11'-5" | SW | 4 |
| FIRST FLOOR | passage1_F1 | 6'-0" x 11'-5" | W |  |
| FIRST FLOOR | passage3_F1 | 11'-11" x 11'-5" | C |  |
| FIRST FLOOR | passage4_F1 | 6'-0" x 11'-5" | E |  |
| FIRST FLOOR | stair_F1 | 11'-11" x 14'-6" | N | 0 |
| FIRST FLOOR | toilet1_F1 | 6'-0" x 11'-5" | W | 2 |
| FIRST FLOOR | toilet2_F1 | 6'-0" x 11'-5" | E | 0 |
| TERRACE FLOOR | open_terrace1_F2 | 6'-0" x 11'-5" | SW |  |
| TERRACE FLOOR | open_terrace2_F2 | 11'-11" x 11'-5" | W |  |
| TERRACE FLOOR | open_terrace3_F2 | 11'-11" x 14'-6" | NW |  |
| TERRACE FLOOR | open_terrace4_F2 | 11'-11" x 11'-5" | S |  |
| TERRACE FLOOR | open_terrace5_F2 | 11'-11" x 11'-5" | C |  |
| TERRACE FLOOR | open_terrace6_F2 | 11'-11" x 11'-5" | SE |  |
| TERRACE FLOOR | open_terrace7_F2 | 11'-11" x 11'-5" | E |  |
| TERRACE FLOOR | open_terrace8_F2 | 11'-11" x 7'-3" | E |  |
| TERRACE FLOOR | puja1_F2 | 11'-11" x 7'-3" | NE | 5 |
| TERRACE FLOOR | stair_F2 | 11'-11" x 14'-6" | N | 0 |
| TERRACE FLOOR | store1_F2 | 6'-0" x 11'-5" | SW | 3 |

## Issues

- **warning** (DaylightAgent): toilet1_F1 (FIRST FLOOR) has no outside wall or light well - no daylight.
- **warning** (DaylightAgent): toilet2_F1 (FIRST FLOOR) has no outside wall or light well - no daylight.
- **info** (StructureAgent): Double-height room in bay (1, 0): first-floor slab left out there - keep the beams on all four sides at first-floor level (they tie the columns and edge the opening) and check the slab opening in the NBC 105 model.

## Agent log (all rounds)

```
===== design round 1 =====
[SiteAgent] Polygon plot: 5 sides, 251.6 m2. Edge setbacks: E1 road 2.50 m, E2 neighbour 1.50 m, E3 neighbour 1.50 m, E4 neighbour 1.50 m, E5 neighbour 1.50 m.
[SiteAgent] Buildable polygon 156.6 m2. Best house frame aligned to edge E1 (main road): 10.90 x 11.40 m = 124.3 m2 (79% of buildable, ground coverage 49% of max 60%).
[SiteAgent] Leftover open land 32.3 m2 - largest piece 32.3 m2 kept as parking / garden.
[SiteAgent] House faces the main road on its bottom side -> S-facing. Plot 251.6 m2 = 7.91 aana.
[SiteAgent] Windows allowed on house walls: top (N, 1.50 m to neighbour), right (E, 1.50 m to neighbour), bottom (S, 1.50 m to road), left (W, 1.50 m to neighbour). Blank: none.
[StructureAgent] Stair bay: equal bays were too short for a dog-legged stair -> one row of bays made 4.43 m for the stair, the others 3.48 m.
[StructureAgent] Column grid 4 x 4 lines, bays 3.63 x 3.48/4.43 m, 16 columns of 300 mm min. Same grid on every floor (no floating columns).
[DaylightAgent] 1 bay(s) can't have windows. Living room in bay (1, 0) made DOUBLE HEIGHT (open to the first floor) with tall windows up to 5.42 m: they light about 10.8 m deep, so bay(s) [(1, 1)] get daylight through internal glazed openings.
[ProgramAgent] Residential house.
[ProgramAgent] GROUND FLOOR: stair_F0, living1_F0, kitchen1_F0, dining1_F0, toilet1_F0, guest_bed1_F0
[ProgramAgent] FIRST FLOOR: master_bed1_F1, toilet1_F1, bed1_F1, toilet2_F1, lobby1_F1, family1_F1, stair_F1, double_height1_F1
[ProgramAgent] TERRACE FLOOR: puja1_F2, store1_F2, stair_F2
[LayoutAgent] 4 leftover bay(s) merged into living/dining/family spaces (open plan).
[LayoutAgent] Layout solved (optimal, objective 404). Stair bay (1, 2) on all floors.
[VastuAgent] Main door on S-facing road wall, toward E end (avoid SW).
[VastuAgent] Vastu: 9/15 rooms in a preferred zone.
[AccessAgent] 11 doors placed with clash-free swings; stair entered at its floor-level end on 5 floor(s) through an opening (no door onto the flights).
[DaylightAgent] WARNING: toilet1_F1 (FIRST FLOOR) has no outside wall or light well - no daylight.
[DaylightAgent] WARNING: toilet2_F1 (FIRST FLOOR) has no outside wall or light well - no daylight.
[DaylightAgent] Placed 16 windows (20% of floor area target, plus extra windows on every other allowed outside wall) and 1 toilet ventilators; north/east walls preferred, west avoided. 1 tall window(s) 4.52 m high in the double-height living room; 1 internal glazed opening(s) borrow its light.
[OutdoorAgent] Parking share: 113.4 m2 of open / setback land outside the right-of-way >= 20% of the plot (50.3 m2) OK.
[CodeCheckAgent] Ground coverage 49% (max 60%) OK.
[CodeCheckAgent] FAR 1.06 (max 1.75) OK. Built-up 266.4 m2.
[CodeCheckAgent] Light plane: 6.0 m <= 18.0 m OK.
[CodeCheckAgent] All bylaw / NBC 206 checks passed.
[StructureAgent] INFO: Double-height room in bay (1, 0): first-floor slab left out there - keep the beams on all four sides at first-floor level (they tie the columns and edge the opening) and check the slab opening in the NBC 105 model.
[StructureAgent] Frame check done (preliminary, not a substitute for analysis).
[CostAgent] Estimate: 2,867 sq ft built-up, standard finish, gypsum ceiling -> NPR 162.3 lakh (incl. contingency).
[CostAgent] Over budget with standard + gypsum ceiling. Best fit: basic finish + gypsum ceiling = NPR 120.7 lakh.
[CostAgent] Within budget (NPR 160.0 lakh), margin NPR 39.3 lakh.
[Orchestrator] Design accepted in round 1.
```
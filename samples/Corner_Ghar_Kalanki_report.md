# Corner Ghar Kalanki

- Plot: 19.31 x 14.23 m (7.71 aana), **S-facing**, use: **residential**, 3 floors + terrace/mumty
- Setbacks: bottom 2.52 m (road, E), top 1.07 m (attached, W), left 2.41 m (road, S), right 1.50 m (neighbour, N)
- House shape: rectangle
- Windows allowed on: bottom, left, right; inner bays lit by: double-height living room in bay (0, 1) (tall windows, lights bays [(1, 1)])
- Finish standard, false ceiling pvc, kitchen open, Vastu prefer
- Design level: **standard**

## Open land, parking and garden

- Open land outside the house and the road right-of-way: 90.1 m2 (road widening strip 29.7 m2 kept free)
- Parking: none

## Cost estimate (planning level, NPR)

| Item | NPR |
|---|---:|
| structure finish | 20,093,111 |
| false ceiling | 225,310 |
| modular kitchen | 350,000 |
| open terrace | 619,152 |
| light wells | 0 |
| contingency | 2,128,757 |
| total | 23,416,330 |

Built-up: 4,230 sq ft; budget NPR 25,000,000

## Finish x false-ceiling options (NPR lakh, same plan)

| Finish \ Ceiling | none | PVC | gypsum | wooden |
|---|---:|---:|---:|---:|
| basic | 171.3 ✓ | 173.8 ✓ | 174.4 ✓ | 181.9 ✓ |
| standard | 231.7 ✓ | **234.2** ✓ | 234.7 ✓ | 242.3 ✓ |
| premium | 329.1 | 331.6 | 332.2 | 339.8 |

## Rooms

| Floor | Room | Size | Zone | Vastu |
|---|---|---|---|---|
| GROUND FLOOR | dining1_F0 | 12'-6" x 22'-9" | E | 2 |
| GROUND FLOOR | guest_bed1_F0 | 14'-6" x 11'-4" | N | 1 |
| GROUND FLOOR | kitchen1_F0 | 12'-6" x 11'-4" | SE | 4 |
| GROUND FLOOR | living1_F0 | 12'-6" x 22'-9" | S | 0 |
| GROUND FLOOR | passage3_F0 | 6'-3" x 11'-4" | W |  |
| GROUND FLOOR | passage4_F0 | 14'-6" x 11'-4" | NE |  |
| GROUND FLOOR | stair_F0 | 14'-6" x 11'-4" | NW | 0 |
| GROUND FLOOR | toilet1_F0 | 6'-3" x 11'-4" | W | 2 |
| FIRST FLOOR | bed1_F1 | 12'-6" x 11'-4" | SE | 0 |
| FIRST FLOOR | double_height1_F1 | 12'-6" x 11'-4" | S | 0 |
| FIRST FLOOR | family1_F1 | 14'-6" x 11'-4" | NE | 2 |
| FIRST FLOOR | lobby1_F1 | 27'-1" x 11'-4" | N | 0 |
| FIRST FLOOR | master_bed1_F1 | 12'-6" x 11'-4" | S | 2 |
| FIRST FLOOR | passage1_F1 | 6'-3" x 11'-4" | E |  |
| FIRST FLOOR | passage3_F1 | 6'-3" x 11'-4" | W |  |
| FIRST FLOOR | stair_F1 | 14'-6" x 11'-4" | NW | 0 |
| FIRST FLOOR | toilet1_F1 | 6'-3" x 11'-4" | W | 2 |
| FIRST FLOOR | toilet2_F1 | 6'-3" x 11'-4" | E | 0 |
| SECOND FLOOR | bed1_F2 | 12'-6" x 11'-4" | S | 2 |
| SECOND FLOOR | family1_F2 | 27'-1" x 22'-9" | NE | 2 |
| SECOND FLOOR | lobby1_F2 | 6'-3" x 11'-4" | W | 0 |
| SECOND FLOOR | passage2_F2 | 12'-6" x 22'-9" | S |  |
| SECOND FLOOR | stair_F2 | 14'-6" x 11'-4" | NW | 0 |
| SECOND FLOOR | toilet1_F2 | 6'-3" x 11'-4" | W | 2 |
| TERRACE FLOOR | open_terrace1_F3 | 12'-6" x 11'-4" | SE |  |
| TERRACE FLOOR | open_terrace2_F3 | 12'-6" x 11'-4" | S |  |
| TERRACE FLOOR | open_terrace3_F3 | 6'-3" x 11'-4" | S |  |
| TERRACE FLOOR | open_terrace4_F3 | 12'-6" x 11'-4" | E |  |
| TERRACE FLOOR | open_terrace5_F3 | 12'-6" x 11'-4" | C |  |
| TERRACE FLOOR | open_terrace6_F3 | 12'-6" x 11'-4" | W |  |
| TERRACE FLOOR | open_terrace7_F3 | 7'-3" x 11'-4" | N |  |
| TERRACE FLOOR | open_terrace8_F3 | 14'-6" x 11'-4" | N |  |
| TERRACE FLOOR | puja1_F3 | 7'-3" x 11'-4" | NE | 5 |
| TERRACE FLOOR | stair_F3 | 14'-6" x 11'-4" | NW | 0 |
| TERRACE FLOOR | store1_F3 | 6'-3" x 11'-4" | SW | 3 |

## Issues

- **warning** (DaylightAgent): toilet1_F0 (GROUND FLOOR) has no outside wall or light well - no daylight.
- **warning** (DaylightAgent): toilet1_F1 (FIRST FLOOR) has no outside wall or light well - no daylight.
- **warning** (DaylightAgent): toilet1_F2 (SECOND FLOOR) has no outside wall or light well - no daylight.
- **warning** (DaylightAgent): family1_F2: window 4.80 m wide is short of the 7.63 m target for a well-lit room.
- **info** (StructureAgent): Stair core sits in a corner bay: if the stair walls are RCC, check torsional irregularity.
- **info** (StructureAgent): Double-height room in bay (0, 1): first-floor slab left out there - keep the beams on all four sides at first-floor level (they tie the columns and edge the opening) and check the slab opening in the NBC 105 model.

## Agent log (all rounds)

```
===== design round 1 =====
[SiteAgent] Polygon plot: 4 sides, 245.3 m2. Edge setbacks: E1 road 2.41 m, E2 road 2.52 m, E3 neighbour 1.50 m, E4 neighbour 1.00 m.
[SiteAgent] Buildable polygon 142.4 m2. Best house frame aligned to edge E2: 12.07 x 10.40 m = 125.5 m2 (88% of buildable, ground coverage 51% of max 70%).
[SiteAgent] Leftover open land 16.9 m2 - largest piece 16.9 m2 kept as parking / garden.
[SiteAgent] House faces the main road on its left side -> S-facing. Plot 245.3 m2 = 7.71 aana.
[SiteAgent] Windows allowed on house walls: right (N, 1.50 m to neighbour), bottom (E, 2.52 m to road), left (S, 2.41 m to road). Blank: top (1.07 m).
[StructureAgent] Stair bay: equal bays were too short for a dog-legged stair -> one column of bays made 4.43 m for the stair, the others 3.82 m.
[StructureAgent] Column grid 4 x 4 lines, bays 3.82/4.43 x 3.47 m, 16 columns of 300 mm min. Same grid on every floor (no floating columns).
[DaylightAgent] 2 bay(s) can't have windows. Living room in bay (0, 1) made DOUBLE HEIGHT (open to the first floor) with tall windows up to 5.42 m: they light about 10.8 m deep, so bay(s) [(1, 1)] get daylight through internal glazed openings. Bay(s) [(1, 2)] stay dark: stair / toilet / store only.
[ProgramAgent] Residential house.
[ProgramAgent] GROUND FLOOR: stair_F0, living1_F0, kitchen1_F0, dining1_F0, toilet1_F0, guest_bed1_F0
[ProgramAgent] FIRST FLOOR: master_bed1_F1, toilet1_F1, bed1_F1, toilet2_F1, lobby1_F1, family1_F1, stair_F1, double_height1_F1
[ProgramAgent] SECOND FLOOR: bed1_F2, toilet1_F2, lobby1_F2, family1_F2, stair_F2
[ProgramAgent] TERRACE FLOOR: puja1_F3, store1_F3, stair_F3
[LayoutAgent] 8 leftover bay(s) merged into living/dining/family spaces (open plan).
[LayoutAgent] Layout solved (optimal, objective 474). Stair bay (2, 2) on all floors.
[VastuAgent] Main door on S-facing road wall, toward E end (avoid SW).
[VastuAgent] Vastu: 12/19 rooms in a preferred zone.
[AccessAgent] 14 doors placed with clash-free swings; stair entered at its floor-level end on 4 floor(s) through an opening (no door onto the flights).
[DaylightAgent] WARNING: toilet1_F0 (GROUND FLOOR) has no outside wall or light well - no daylight.
[DaylightAgent] WARNING: toilet1_F1 (FIRST FLOOR) has no outside wall or light well - no daylight.
[DaylightAgent] WARNING: toilet1_F2 (SECOND FLOOR) has no outside wall or light well - no daylight.
[DaylightAgent] WARNING: family1_F2: window 4.80 m wide is short of the 7.63 m target for a well-lit room.
[DaylightAgent] Placed 16 windows (20% of floor area target, plus extra windows on every other allowed outside wall) and 1 toilet ventilators; north/east walls preferred, west avoided. 1 tall window(s) 4.52 m high in the double-height living room; 2 internal glazed opening(s) borrow its light.
[OutdoorAgent] Parking share: 90.1 m2 of open / setback land outside the right-of-way >= 20% of the plot (49.1 m2) OK.
[CodeCheckAgent] Ground coverage 51% (max 70%) OK.
[CodeCheckAgent] FAR 1.60 (max 1.75) OK. Built-up 393.0 m2.
[CodeCheckAgent] Light plane: 9.0 m <= 21.8 m OK.
[CodeCheckAgent] All bylaw / NBC 206 checks passed.
[StructureAgent] INFO: Stair core sits in a corner bay: if the stair walls are RCC, check torsional irregularity.
[StructureAgent] INFO: Double-height room in bay (0, 1): first-floor slab left out there - keep the beams on all four sides at first-floor level (they tie the columns and edge the opening) and check the slab opening in the NBC 105 model.
[StructureAgent] Frame check done (preliminary, not a substitute for analysis).
[CostAgent] Estimate: 4,230 sq ft built-up, standard finish, pvc ceiling -> NPR 234.2 lakh (incl. contingency).
[CostAgent] Within budget (NPR 250.0 lakh), margin NPR 15.8 lakh.
[Orchestrator] Design accepted in round 1.
```
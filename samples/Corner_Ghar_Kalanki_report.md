# Corner Ghar Kalanki

- Plot: 19.31 x 14.23 m (7.71 aana), **S-facing**, use: **residential**, 3 floors + terrace/mumty
- Setbacks: bottom 2.52 m (road, E), top 1.07 m (attached, W), left 2.41 m (road, S), right 1.50 m (neighbour, N)
- Windows allowed on: bottom, left, right; light wells: [(1, 1)]
- Finish standard, false ceiling pvc, kitchen open, Vastu prefer

## Cost estimate (planning level, NPR)

| Item | NPR |
|---|---:|
| structure finish | 18,540,738 |
| false ceiling | 171,145 |
| modular kitchen | 350,000 |
| open terrace | 540,459 |
| light wells | 120,000 |
| contingency | 1,972,234 |
| total | 21,694,576 |

Built-up: 3,903 sq ft; budget NPR 25,000,000

## Finish x false-ceiling options (NPR lakh, same plan)

| Finish \ Ceiling | none | PVC | gypsum | wooden |
|---|---:|---:|---:|---:|
| basic | 159.2 ✓ | 161.1 ✓ | 161.5 ✓ | 166.9 ✓ |
| standard | 215.1 ✓ | **216.9** ✓ | 217.4 ✓ | 222.8 ✓ |
| premium | 305.3 | 307.2 | 307.6 | 313.1 |

## Rooms

| Floor | Room | Size | Zone | Vastu |
|---|---|---|---|---|
| GROUND FLOOR | dining1_F0 | 13'-2" x 11'-4" | W | 3 |
| GROUND FLOOR | guest_bed1_F0 | 13'-2" x 11'-4" | N | 1 |
| GROUND FLOOR | kitchen1_F0 | 13'-2" x 11'-4" | NW | 2 |
| GROUND FLOOR | living1_F0 | 13'-2" x 11'-4" | SW | 0 |
| GROUND FLOOR | passage2_F0 | 26'-5" x 11'-4" | E |  |
| GROUND FLOOR | passage3_F0 | 6'-7" x 11'-4" | NE |  |
| GROUND FLOOR | stair_F0 | 13'-2" x 11'-4" | S | 2 |
| GROUND FLOOR | toilet1_F0 | 6'-7" x 11'-4" | N | 0 |
| FIRST FLOOR | bed1_F1 | 13'-2" x 11'-4" | W | 2 |
| FIRST FLOOR | family1_F1 | 13'-2" x 11'-4" | NE | 2 |
| FIRST FLOOR | lobby1_F1 | 13'-2" x 11'-4" | SW | 0 |
| FIRST FLOOR | master_bed1_F1 | 13'-2" x 11'-4" | N | 0 |
| FIRST FLOOR | passage3_F1 | 26'-5" x 11'-4" | E |  |
| FIRST FLOOR | stair_F1 | 13'-2" x 11'-4" | S | 2 |
| FIRST FLOOR | toilet1_F1 | 6'-7" x 11'-4" | NW | 3 |
| FIRST FLOOR | toilet2_F1 | 6'-7" x 11'-4" | W | 2 |
| SECOND FLOOR | bed1_F2 | 13'-2" x 11'-4" | W | 2 |
| SECOND FLOOR | family1_F2 | 26'-5" x 11'-4" | NE | 2 |
| SECOND FLOOR | lobby1_F2 | 13'-2" x 11'-4" | E | 0 |
| SECOND FLOOR | passage2_F2 | 13'-2" x 11'-4" | SW |  |
| SECOND FLOOR | passage4_F2 | 13'-2" x 11'-4" | N |  |
| SECOND FLOOR | stair_F2 | 13'-2" x 11'-4" | S | 2 |
| SECOND FLOOR | passage5_F2 | 6'-7" x 11'-4" | W |  |
| SECOND FLOOR | toilet1_F2 | 6'-7" x 11'-4" | NW | 3 |
| TERRACE FLOOR | open_terrace1_F3 | 13'-2" x 11'-4" | SE |  |
| TERRACE FLOOR | open_terrace2_F3 | 6'-7" x 11'-4" | SW |  |
| TERRACE FLOOR | open_terrace3_F3 | 13'-2" x 11'-4" | E |  |
| TERRACE FLOOR | open_terrace4_F3 | 13'-2" x 11'-4" | W |  |
| TERRACE FLOOR | open_terrace5_F3 | 6'-7" x 11'-4" | N |  |
| TERRACE FLOOR | open_terrace6_F3 | 13'-2" x 11'-4" | N |  |
| TERRACE FLOOR | open_terrace7_F3 | 13'-2" x 11'-4" | NW |  |
| TERRACE FLOOR | puja1_F3 | 6'-7" x 11'-4" | NE | 5 |
| TERRACE FLOOR | stair_F3 | 13'-2" x 11'-4" | S | 2 |
| TERRACE FLOOR | store1_F3 | 6'-7" x 11'-4" | S | 2 |

## Issues

- **warning** (DaylightAgent): living1_F0: window 1.22 m wide is short of the 1.86 m target for a well-lit room.
- **warning** (DaylightAgent): toilet2_F1 (FIRST FLOOR) has no outside wall or light well - no daylight.
- **warning** (CodeCheckAgent): stair_F0: stair bay 3.79 m long, a comfortable dog-legged stair needs 4.20 m - risers will be steeper or use a winder.

## Agent log (all rounds)

```
===== design round 1 =====
[SiteAgent] Polygon plot: 4 sides, 245.3 m2. Edge setbacks: E1 road 2.41 m, E2 road 2.52 m, E3 neighbour 1.50 m, E4 neighbour 1.00 m.
[SiteAgent] Buildable polygon 142.4 m2. Best house frame aligned to edge E2: 12.07 x 10.40 m = 125.5 m2 (88% of buildable, ground coverage 51% of max 70%).
[SiteAgent] Leftover open land 16.9 m2 - largest piece 16.9 m2 kept as parking / garden.
[SiteAgent] House faces the main road on its left side -> S-facing. Plot 245.3 m2 = 7.71 aana.
[SiteAgent] Windows allowed on house walls: right (N, 1.50 m to neighbour), bottom (E, 2.52 m to road), left (S, 2.41 m to road). Blank: top (1.07 m).
[StructureAgent] Column grid 4 x 4 lines, bays ~4.02 x 3.47 m, 16 columns of 300 mm min. Same grid on every floor (no floating columns).
[DaylightAgent] 2 bay(s) can't have windows (interior or blank neighbour wall). Reserving bay (1, 1) as a light well (skylight / courtyard) through all floors.
[ProgramAgent] Residential house.
[ProgramAgent] GROUND FLOOR: stair_F0, living1_F0, kitchen1_F0, dining1_F0, toilet1_F0, guest_bed1_F0
[ProgramAgent] FIRST FLOOR: master_bed1_F1, toilet1_F1, bed1_F1, toilet2_F1, lobby1_F1, family1_F1, stair_F1
[ProgramAgent] SECOND FLOOR: bed1_F2, toilet1_F2, lobby1_F2, family1_F2, stair_F2
[ProgramAgent] TERRACE FLOOR: puja1_F3, store1_F3, stair_F3
[LayoutAgent] 5 leftover bay(s) merged into living/dining/family spaces (open plan).
[LayoutAgent] Layout solved (optimal, objective 554). Stair bay (0, 1) on all floors.
[VastuAgent] Main door on S-facing road wall, toward E end (avoid SW).
[VastuAgent] Vastu: 16/19 rooms in a preferred zone.
[AccessAgent] 14 doors placed with clash-free swings; stair entered at its floor-level end on 8 floor(s) through an opening (no door onto the flights).
[AccessAgent] 1 unused passage bay(s) turned into shop godown / study / store rooms.
[AccessAgent] 15 doors placed with clash-free swings; stair entered at its floor-level end on 8 floor(s) through an opening (no door onto the flights).
[DaylightAgent] WARNING: living1_F0: window 1.22 m wide is short of the 1.86 m target for a well-lit room.
[DaylightAgent] WARNING: toilet2_F1 (FIRST FLOOR) has no outside wall or light well - no daylight.
[DaylightAgent] Placed 10 windows (20% of floor area target) and 3 toilet ventilators; north/east walls preferred, west avoided.
[CodeCheckAgent] WARNING: stair_F0: stair bay 3.79 m long, a comfortable dog-legged stair needs 4.20 m - risers will be steeper or use a winder.
[CodeCheckAgent] Ground coverage 51% (max 70%) OK.
[CodeCheckAgent] FAR 1.48 (max 1.75) OK. Built-up 362.6 m2.
[CodeCheckAgent] Light plane: 9.0 m <= 18.2 m OK.
[CodeCheckAgent] All bylaw / NBC 206 checks passed.
[StructureAgent] Frame check done (preliminary, not a substitute for analysis).
[CostAgent] Estimate: 3,903 sq ft built-up, standard finish, pvc ceiling -> NPR 216.9 lakh (incl. contingency).
[CostAgent] Within budget (NPR 250.0 lakh), margin NPR 33.1 lakh.
[Orchestrator] Design accepted in round 1.
```
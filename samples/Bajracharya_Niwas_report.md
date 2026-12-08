# Bajracharya Niwas

- Plot: 16.31 x 18.17 m (7.91 aana), **S-facing**, use: **residential**, 2 floors + terrace/mumty
- Setbacks: bottom 1.50 m (road, S), top 1.50 m (neighbour, N), left 1.50 m (neighbour, W), right 1.50 m (neighbour, E)
- Windows allowed on: bottom, left, right, top; light wells: [(1, 1)]
- Finish standard, false ceiling gypsum, kitchen open, Vastu prefer

## Cost estimate (planning level, NPR)

| Item | NPR |
|---|---:|
| structure finish | 12,972,292 |
| false ceiling | 172,844 |
| modular kitchen | 350,000 |
| open terrace | 524,023 |
| light wells | 120,000 |
| contingency | 1,413,916 |
| total | 15,553,074 |

Built-up: 2,731 sq ft; budget NPR 16,000,000

## Finish x false-ceiling options (NPR lakh, same plan)

| Finish \ Ceiling | none | PVC | gypsum | wooden |
|---|---:|---:|---:|---:|
| basic | 113.9 ✓ | 115.4 ✓ | 115.8 ✓ | 120.4 ✓ |
| standard | 153.6 ✓ | 155.2 ✓ | **155.5** ✓ | 160.1 |
| premium | 218.1 | 219.7 | 220.0 | 224.6 |

## Rooms

| Floor | Room | Size | Zone | Vastu |
|---|---|---|---|---|
| GROUND FLOOR | dining1_F0 | 11'-11" x 11'-5" | S | 0 |
| GROUND FLOOR | guest_bed1_F0 | 11'-11" x 11'-5" | E | 0 |
| GROUND FLOOR | kitchen1_F0 | 11'-11" x 11'-5" | SE | 4 |
| GROUND FLOOR | living1_F0 | 11'-11" x 22'-10" | SW | 0 |
| GROUND FLOOR | passage2_F0 | 11'-11" x 7'-3" | NW |  |
| GROUND FLOOR | passage3_F0 | 11'-11" x 14'-6" | NE |  |
| GROUND FLOOR | stair_F0 | 11'-11" x 14'-6" | N | 0 |
| GROUND FLOOR | toilet1_F0 | 11'-11" x 7'-3" | NW | 3 |
| FIRST FLOOR | bed1_F1 | 11'-11" x 11'-5" | S | 2 |
| FIRST FLOOR | family1_F1 | 11'-11" x 26'-0" | NE | 2 |
| FIRST FLOOR | lobby1_F1 | 11'-11" x 14'-6" | NW | 0 |
| FIRST FLOOR | master_bed1_F1 | 11'-11" x 11'-5" | SW | 4 |
| FIRST FLOOR | passage1_F1 | 6'-0" x 11'-5" | W |  |
| FIRST FLOOR | passage3_F1 | 6'-0" x 11'-5" | SE |  |
| FIRST FLOOR | stair_F1 | 11'-11" x 14'-6" | N | 0 |
| FIRST FLOOR | toilet1_F1 | 6'-0" x 11'-5" | W | 2 |
| FIRST FLOOR | toilet2_F1 | 6'-0" x 11'-5" | SE | 0 |
| TERRACE FLOOR | open_terrace1_F2 | 6'-0" x 11'-5" | SW |  |
| TERRACE FLOOR | open_terrace2_F2 | 11'-11" x 11'-5" | W |  |
| TERRACE FLOOR | open_terrace3_F2 | 11'-11" x 14'-6" | NW |  |
| TERRACE FLOOR | open_terrace4_F2 | 11'-11" x 11'-5" | S |  |
| TERRACE FLOOR | open_terrace5_F2 | 11'-11" x 11'-5" | SE |  |
| TERRACE FLOOR | open_terrace6_F2 | 11'-11" x 11'-5" | E |  |
| TERRACE FLOOR | open_terrace7_F2 | 11'-11" x 7'-3" | E |  |
| TERRACE FLOOR | puja1_F2 | 11'-11" x 7'-3" | NE | 5 |
| TERRACE FLOOR | stair_F2 | 11'-11" x 14'-6" | N | 0 |
| TERRACE FLOOR | store1_F2 | 6'-0" x 11'-5" | SW | 3 |

## Issues

- none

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
[DaylightAgent] 1 bay(s) can't have windows (interior or blank neighbour wall). Reserving bay (1, 1) as a light well (skylight / courtyard) through all floors.
[ProgramAgent] Residential house.
[ProgramAgent] GROUND FLOOR: stair_F0, living1_F0, kitchen1_F0, dining1_F0, toilet1_F0, guest_bed1_F0
[ProgramAgent] FIRST FLOOR: master_bed1_F1, toilet1_F1, bed1_F1, toilet2_F1, lobby1_F1, family1_F1, stair_F1
[ProgramAgent] TERRACE FLOOR: puja1_F2, store1_F2, stair_F2
[LayoutAgent] 3 leftover bay(s) merged into living/dining/family spaces (open plan).
[LayoutAgent] Layout solved (optimal, objective 394). Stair bay (1, 2) on all floors.
[VastuAgent] Main door on S-facing road wall, toward E end (avoid SW).
[VastuAgent] Vastu: 8/15 rooms in a preferred zone.
[AccessAgent] 11 doors placed with clash-free swings; stair entered at its floor-level end on 5 floor(s) through an opening (no door onto the flights).
[DaylightAgent] Placed 9 windows (20% of floor area target) and 3 toilet ventilators; north/east walls preferred, west avoided.
[CodeCheckAgent] Ground coverage 49% (max 60%) OK.
[CodeCheckAgent] FAR 1.01 (max 1.75) OK. Built-up 253.7 m2.
[CodeCheckAgent] Light plane: 6.0 m <= 18.0 m OK.
[CodeCheckAgent] All bylaw / NBC 206 checks passed.
[StructureAgent] Frame check done (preliminary, not a substitute for analysis).
[CostAgent] Estimate: 2,731 sq ft built-up, standard finish, gypsum ceiling -> NPR 155.5 lakh (incl. contingency).
[CostAgent] Within budget (NPR 160.0 lakh), margin NPR 4.5 lakh.
[Orchestrator] Design accepted in round 1.
```
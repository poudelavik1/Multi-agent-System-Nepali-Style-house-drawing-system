# Bajracharya Niwas

- Plot: 16.31 x 18.17 m (7.91 aana), **S-facing**, use: **residential**, 2 floors + terrace/mumty
- Setbacks: bottom 1.50 m (road, S), top 1.50 m (neighbour, N), left 1.50 m (neighbour, W), right 1.50 m (neighbour, E)
- Windows allowed on: bottom, left, right, top; light wells: [(1, 1)]
- Finish standard, false ceiling gypsum, kitchen open, Vastu prefer

## Cost estimate (planning level, NPR)

| Item | NPR |
|---|---:|
| structure finish | 12,708,917 |
| false ceiling | 163,878 |
| modular kitchen | 350,000 |
| open terrace | 535,112 |
| light wells | 120,000 |
| contingency | 1,387,791 |
| total | 15,265,698 |

Built-up: 2,676 sq ft; budget NPR 16,000,000

## Finish x false-ceiling options (NPR lakh, same plan)

| Finish \ Ceiling | none | PVC | gypsum | wooden |
|---|---:|---:|---:|---:|
| basic | 111.9 ✓ | 113.3 ✓ | 113.7 ✓ | 118.0 ✓ |
| standard | 150.9 ✓ | 152.3 ✓ | **152.7** ✓ | 157.0 ✓ |
| premium | 214.1 | 215.6 | 215.9 | 220.2 |

## Rooms

| Floor | Room | Size | Zone | Vastu |
|---|---|---|---|---|
| GROUND FLOOR | dining1_F0 | 11'-11" x 12'-6" | W | 3 |
| GROUND FLOOR | guest_bed1_F0 | 11'-11" x 12'-6" | N | 1 |
| GROUND FLOOR | kitchen1_F0 | 11'-11" x 12'-6" | NW | 2 |
| GROUND FLOOR | living1_F0 | 11'-11" x 12'-6" | SW | 0 |
| GROUND FLOOR | passage2_F0 | 11'-11" x 18'-8" | E |  |
| GROUND FLOOR | passage3_F0 | 11'-11" x 12'-6" | NE |  |
| GROUND FLOOR | stair_F0 | 11'-11" x 12'-6" | S | 2 |
| GROUND FLOOR | toilet1_F0 | 11'-11" x 6'-3" | SE | 0 |
| FIRST FLOOR | bed1_F1 | 11'-11" x 12'-6" | N | 0 |
| FIRST FLOOR | family1_F1 | 11'-11" x 24'-11" | NE | 2 |
| FIRST FLOOR | lobby1_F1 | 11'-11" x 12'-6" | SE | 0 |
| FIRST FLOOR | master_bed1_F1 | 11'-11" x 12'-6" | W | 2 |
| FIRST FLOOR | passage1_F1 | 11'-11" x 12'-6" | SW |  |
| FIRST FLOOR | stair_F1 | 11'-11" x 12'-6" | S | 2 |
| FIRST FLOOR | toilet1_F1 | 11'-11" x 6'-3" | NW | 3 |
| FIRST FLOOR | toilet2_F1 | 11'-11" x 6'-3" | NW | 3 |
| TERRACE FLOOR | open_terrace1_F2 | 11'-11" x 6'-3" | SW |  |
| TERRACE FLOOR | open_terrace2_F2 | 11'-11" x 12'-6" | W |  |
| TERRACE FLOOR | open_terrace3_F2 | 11'-11" x 12'-6" | NW |  |
| TERRACE FLOOR | open_terrace4_F2 | 11'-11" x 12'-6" | N |  |
| TERRACE FLOOR | open_terrace5_F2 | 11'-11" x 12'-6" | SE |  |
| TERRACE FLOOR | open_terrace6_F2 | 11'-11" x 12'-6" | E |  |
| TERRACE FLOOR | open_terrace7_F2 | 11'-11" x 6'-3" | NE |  |
| TERRACE FLOOR | puja1_F2 | 11'-11" x 6'-3" | NE | 5 |
| TERRACE FLOOR | stair_F2 | 11'-11" x 12'-6" | S | 2 |
| TERRACE FLOOR | store1_F2 | 11'-11" x 6'-3" | SW | 3 |

## Issues

- **warning** (DaylightAgent): living1_F0: window 1.38 m wide is short of the 1.84 m target for a well-lit room.
- **warning** (CodeCheckAgent): stair_F0: stair bay 3.57 m long, a comfortable dog-legged stair needs 4.20 m - risers will be steeper or use a winder.

## Agent log (all rounds)

```
===== design round 1 =====
[SiteAgent] Polygon plot: 5 sides, 251.6 m2. Edge setbacks: E1 road 2.50 m, E2 neighbour 1.50 m, E3 neighbour 1.50 m, E4 neighbour 1.50 m, E5 neighbour 1.50 m.
[SiteAgent] Buildable polygon 156.6 m2. Best house frame aligned to edge E1 (main road): 10.90 x 11.40 m = 124.3 m2 (79% of buildable, ground coverage 49% of max 60%).
[SiteAgent] Leftover open land 32.3 m2 - largest piece 32.3 m2 kept as parking / garden.
[SiteAgent] House faces the main road on its bottom side -> S-facing. Plot 251.6 m2 = 7.91 aana.
[SiteAgent] Windows allowed on house walls: top (N, 1.50 m to neighbour), right (E, 1.50 m to neighbour), bottom (S, 1.50 m to road), left (W, 1.50 m to neighbour). Blank: none.
[StructureAgent] Column grid 4 x 4 lines, bays ~3.63 x 3.80 m, 16 columns of 300 mm min. Same grid on every floor (no floating columns).
[DaylightAgent] 1 bay(s) can't have windows (interior or blank neighbour wall). Reserving bay (1, 1) as a light well (skylight / courtyard) through all floors.
[ProgramAgent] Residential house.
[ProgramAgent] GROUND FLOOR: stair_F0, living1_F0, kitchen1_F0, dining1_F0, toilet1_F0, guest_bed1_F0
[ProgramAgent] FIRST FLOOR: master_bed1_F1, toilet1_F1, bed1_F1, toilet2_F1, lobby1_F1, family1_F1, stair_F1
[ProgramAgent] TERRACE FLOOR: puja1_F2, store1_F2, stair_F2
[LayoutAgent] 3 leftover bay(s) merged into living/dining/family spaces (open plan).
[LayoutAgent] Layout solved (optimal, objective 440). Stair bay (1, 0) on all floors.
[VastuAgent] Main door on S-facing road wall, toward E end (avoid SW).
[VastuAgent] Vastu: 12/15 rooms in a preferred zone.
[AccessAgent] 11 doors placed with clash-free swings; stair entered at its floor-level end on 6 floor(s) through an opening (no door onto the flights).
[DaylightAgent] WARNING: living1_F0: window 1.38 m wide is short of the 1.84 m target for a well-lit room.
[DaylightAgent] Placed 8 windows (20% of floor area target) and 3 toilet ventilators; north/east walls preferred, west avoided.
[CodeCheckAgent] WARNING: stair_F0: stair bay 3.57 m long, a comfortable dog-legged stair needs 4.20 m - risers will be steeper or use a winder.
[CodeCheckAgent] Ground coverage 49% (max 60%) OK.
[CodeCheckAgent] FAR 0.99 (max 1.75) OK. Built-up 248.6 m2.
[CodeCheckAgent] Light plane: 6.0 m <= 18.0 m OK.
[CodeCheckAgent] All bylaw / NBC 206 checks passed.
[StructureAgent] Frame check done (preliminary, not a substitute for analysis).
[CostAgent] Estimate: 2,676 sq ft built-up, standard finish, gypsum ceiling -> NPR 152.7 lakh (incl. contingency).
[CostAgent] Within budget (NPR 160.0 lakh), margin NPR 7.3 lakh.
[Orchestrator] Design accepted in round 1.
```
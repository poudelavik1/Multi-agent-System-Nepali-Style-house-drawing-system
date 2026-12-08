# Sharma Niwas

- Plot: 11.60 x 16.45 m (6.00 aana), **E-facing**, use: **residential**, 2 floors + terrace/mumty
- Setbacks: top 1.50 m (neighbour, N), right 2.50 m (road, E), bottom 1.00 m (attached, S), left 1.50 m (neighbour, W)
- Windows allowed on: left, right, top; light wells: none
- Finish basic, false ceiling gypsum, kitchen open, Vastu strict

## Cost estimate (planning level, NPR)

| Item | NPR |
|---|---:|
| structure finish | 8,986,861 |
| false ceiling | 165,829 |
| modular kitchen | 150,000 |
| open terrace | 513,535 |
| light wells | 0 |
| contingency | 981,622 |
| total | 10,797,847 |

Built-up: 2,568 sq ft; budget NPR 14,000,000

## Finish x false-ceiling options (NPR lakh, same plan)

| Finish \ Ceiling | none | PVC | gypsum | wooden |
|---|---:|---:|---:|---:|
| basic | 106.2 ✓ | 107.6 ✓ | **108.0** ✓ | 112.4 ✓ |
| standard | 143.7 | 145.2 | 145.5 | 149.9 |
| premium | 204.5 | 206.0 | 206.4 | 210.8 |

## Rooms

| Floor | Room | Size | Zone | Vastu |
|---|---|---|---|---|
| GROUND FLOOR | dining1_F0 | 24'-11" x 11'-5" | E | 2 |
| GROUND FLOOR | guest_bed1_F0 | 12'-6" x 11'-5" | NW | 3 |
| GROUND FLOOR | kitchen1_F0 | 12'-6" x 11'-5" | SE | 4 |
| GROUND FLOOR | living1_F0 | 18'-8" x 11'-5" | E | 3 |
| GROUND FLOOR | passage3_F0 | 12'-6" x 11'-5" | NE |  |
| GROUND FLOOR | stair_F0 | 12'-6" x 11'-5" | SW | 3 |
| GROUND FLOOR | toilet1_F0 | 6'-3" x 11'-5" | W | 2 |
| FIRST FLOOR | bed1_F1 | 12'-6" x 11'-5" | NW | 2 |
| FIRST FLOOR | family1_F1 | 12'-6" x 11'-5" | NE | 2 |
| FIRST FLOOR | lobby1_F1 | 12'-6" x 11'-5" | SE | 0 |
| FIRST FLOOR | master_bed1_F1 | 12'-6" x 11'-5" | W | 2 |
| FIRST FLOOR | passage3_F1 | 6'-3" x 11'-5" | C |  |
| FIRST FLOOR | passage4_F1 | 18'-8" x 11'-5" | E |  |
| FIRST FLOOR | stair_F1 | 12'-6" x 11'-5" | SW | 3 |
| FIRST FLOOR | toilet1_F1 | 6'-3" x 11'-5" | E | 0 |
| FIRST FLOOR | toilet2_F1 | 6'-3" x 11'-5" | W | 2 |
| TERRACE FLOOR | open_terrace1_F2 | 6'-3" x 11'-5" | C |  |
| TERRACE FLOOR | open_terrace2_F2 | 12'-6" x 11'-5" | W |  |
| TERRACE FLOOR | open_terrace3_F2 | 12'-6" x 11'-5" | NW |  |
| TERRACE FLOOR | open_terrace4_F2 | 12'-6" x 11'-5" | SE |  |
| TERRACE FLOOR | open_terrace5_F2 | 12'-6" x 11'-5" | E |  |
| TERRACE FLOOR | open_terrace6_F2 | 12'-6" x 11'-5" | E |  |
| TERRACE FLOOR | open_terrace7_F2 | 6'-3" x 11'-5" | N |  |
| TERRACE FLOOR | puja1_F2 | 6'-3" x 11'-5" | NE | 5 |
| TERRACE FLOOR | stair_F2 | 12'-6" x 11'-5" | SW | 3 |
| TERRACE FLOOR | store1_F2 | 6'-3" x 11'-5" | W | 2 |

## Issues

- **warning** (DaylightAgent): living1_F0: window 1.24 m wide is short of the 2.65 m target for a well-lit room.
- **warning** (CodeCheckAgent): stair_F0: stair bay 3.57 m long, a comfortable dog-legged stair needs 4.20 m - risers will be steeper or use a winder.
- **info** (StructureAgent): Stair core sits in a corner bay: if the stair walls are RCC, check torsional irregularity.

## Agent log (all rounds)

```
===== design round 1 =====
[SiteAgent] Road on: right (E, 4.0 m). Plot is E-facing.
[SiteAgent] Plot 11.60 x 16.45 m = 190.8 m2 = 6.00 aana.
[SiteAgent] Building height ~6.0 m (2 floors + mumty) -> neighbour setback 1.5 m (residential).
[SiteAgent] right road 4.0 m < 6.0 m right-of-way: 1.00 m of plot left for road widening + 1.5 m setback.
[SiteAgent] bottom (S) side towards neighbour built close: columns 1.0 m inside boundary, BLANK wall (no windows, < 1.5 m).
[SiteAgent] Windows allowed on: top (N, neighbour), right (E, road), left (W, neighbour). Blank walls: bottom (S)
[SiteAgent] Buildable area after setbacks: 7.60 x 13.95 m.
[StructureAgent] Column grid 3 x 5 lines, bays ~3.80 x 3.49 m, 15 columns of 300 mm min. Same grid on every floor (no floating columns).
[DaylightAgent] Every bay has an outside wall where windows are allowed.
[ProgramAgent] Residential house.
[ProgramAgent] GROUND FLOOR: stair_F0, living1_F0, kitchen1_F0, dining1_F0, toilet1_F0, guest_bed1_F0
[ProgramAgent] FIRST FLOOR: master_bed1_F1, toilet1_F1, bed1_F1, toilet2_F1, lobby1_F1, family1_F1, stair_F1
[ProgramAgent] TERRACE FLOOR: puja1_F2, store1_F2, stair_F2
[LayoutAgent] 4 leftover bay(s) merged into living/dining/family spaces (open plan).
[LayoutAgent] Layout solved (optimal, objective 526). Stair bay (0, 0) on all floors.
[VastuAgent] Main door on E-facing road wall, toward N end (avoid SE).
[VastuAgent] Vastu: 14/15 rooms in a preferred zone.
[AccessAgent] 11 doors placed with clash-free swings; stair entered at its floor-level end on 4 floor(s) through an opening (no door onto the flights).
[DaylightAgent] WARNING: living1_F0: window 1.24 m wide is short of the 2.65 m target for a well-lit room.
[DaylightAgent] Placed 8 windows (20% of floor area target) and 3 toilet ventilators; north/east walls preferred, west avoided.
[CodeCheckAgent] WARNING: stair_F0: stair bay 3.57 m long, a comfortable dog-legged stair needs 4.20 m - risers will be steeper or use a winder.
[CodeCheckAgent] Ground coverage 56% (max 70%) OK.
[CodeCheckAgent] FAR 1.25 (max 1.75) OK. Built-up 238.5 m2.
[CodeCheckAgent] Light plane: 6.0 m <= 18.0 m OK.
[CodeCheckAgent] All bylaw / NBC 206 checks passed.
[StructureAgent] INFO: Stair core sits in a corner bay: if the stair walls are RCC, check torsional irregularity.
[StructureAgent] Frame check done (preliminary, not a substitute for analysis).
[CostAgent] Estimate: 2,568 sq ft built-up, standard finish, gypsum ceiling -> NPR 145.5 lakh (incl. contingency).
[CostAgent] Over budget with standard + gypsum ceiling. Best fit: basic finish + gypsum ceiling = NPR 108.0 lakh.
[CostAgent] Within budget (NPR 140.0 lakh), margin NPR 32.0 lakh.
[Orchestrator] Design accepted in round 1.
```
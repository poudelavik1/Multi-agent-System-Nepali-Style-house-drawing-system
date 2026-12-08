# Sharma Niwas

- Plot: 11.60 x 16.45 m (6.00 aana), **E-facing**, use: **residential**, 2 floors + terrace/mumty
- Setbacks: top 1.50 m (neighbour, N), right 2.50 m (road, E), bottom 1.00 m (attached, S), left 1.50 m (neighbour, W)
- House shape: rectangle
- Windows allowed on: left, right, top; inner bays lit by: none needed
- Finish basic, false ceiling gypsum, kitchen open, Vastu strict
- Design level: **standard**

## Open land, parking and garden

- Open land outside the house and the road right-of-way: 68.3 m2 (road widening strip 16.4 m2 kept free)
- Parking: none

## Cost estimate (planning level, NPR)

| Item | NPR |
|---|---:|
| structure finish | 9,076,813 |
| false ceiling | 164,847 |
| modular kitchen | 150,000 |
| open terrace | 498,115 |
| light wells | 0 |
| contingency | 988,977 |
| total | 10,878,751 |

Built-up: 2,593 sq ft; budget NPR 14,000,000

## Finish x false-ceiling options (NPR lakh, same plan)

| Finish \ Ceiling | none | PVC | gypsum | wooden |
|---|---:|---:|---:|---:|
| basic | 107.0 ✓ | 108.5 ✓ | **108.8** ✓ | 113.2 ✓ |
| standard | 144.8 | 146.3 | 146.6 | 151.1 |
| premium | 206.3 | 207.8 | 208.1 | 212.5 |

## Rooms

| Floor | Room | Size | Zone | Vastu |
|---|---|---|---|---|
| GROUND FLOOR | dining1_F0 | 18'-8" x 10'-5" | E | 2 |
| GROUND FLOOR | guest_bed1_F0 | 12'-6" x 10'-5" | NW | 3 |
| GROUND FLOOR | kitchen1_F0 | 12'-6" x 14'-6" | SE | 4 |
| GROUND FLOOR | living1_F0 | 24'-11" x 10'-5" | E | 3 |
| GROUND FLOOR | passage3_F0 | 12'-6" x 10'-5" | NE |  |
| GROUND FLOOR | stair_F0 | 12'-6" x 14'-6" | SW | 3 |
| GROUND FLOOR | toilet1_F0 | 6'-3" x 10'-5" | W | 2 |
| FIRST FLOOR | bed1_F1 | 12'-6" x 10'-5" | W | 2 |
| FIRST FLOOR | family1_F1 | 18'-8" x 10'-5" | NE | 2 |
| FIRST FLOOR | lobby1_F1 | 12'-6" x 14'-6" | SE | 0 |
| FIRST FLOOR | master_bed1_F1 | 12'-6" x 10'-5" | W | 2 |
| FIRST FLOOR | passage3_F1 | 6'-3" x 10'-5" | C |  |
| FIRST FLOOR | passage4_F1 | 12'-6" x 10'-5" | E |  |
| FIRST FLOOR | stair_F1 | 12'-6" x 14'-6" | SW | 3 |
| FIRST FLOOR | toilet1_F1 | 6'-3" x 10'-5" | E | 0 |
| FIRST FLOOR | toilet2_F1 | 6'-3" x 10'-5" | NW | 3 |
| TERRACE FLOOR | open_terrace1_F2 | 12'-6" x 10'-5" | W |  |
| TERRACE FLOOR | open_terrace2_F2 | 6'-3" x 10'-5" | C |  |
| TERRACE FLOOR | open_terrace3_F2 | 12'-6" x 10'-5" | NW |  |
| TERRACE FLOOR | open_terrace4_F2 | 12'-6" x 14'-6" | SE |  |
| TERRACE FLOOR | open_terrace5_F2 | 12'-6" x 10'-5" | E |  |
| TERRACE FLOOR | open_terrace6_F2 | 12'-6" x 10'-5" | E |  |
| TERRACE FLOOR | open_terrace7_F2 | 6'-3" x 10'-5" | N |  |
| TERRACE FLOOR | puja1_F2 | 6'-3" x 10'-5" | NE | 5 |
| TERRACE FLOOR | stair_F2 | 12'-6" x 14'-6" | SW | 3 |
| TERRACE FLOOR | store1_F2 | 6'-3" x 10'-5" | W | 2 |

## Issues

- **warning** (DaylightAgent): dining1_F0: window 2.27 m wide is short of the 2.41 m target for a well-lit room.
- **info** (StructureAgent): Stair core sits in a corner bay: if the stair walls are RCC, check torsional irregularity.

## Agent log (all rounds)

```
===== design round 1 =====
[SiteAgent] Road on: right (E, 4.0 m). Plot is E-facing.
[SiteAgent] Plot 11.60 x 16.45 m = 190.8 m2 = 6.00 aana.
[SiteAgent] Building height ~6.0 m (2 floors + mumty) -> neighbour setback 1.5 m (residential).
[SiteAgent] right main road 4.0 m < 6.0 m right-of-way: 1.00 m of plot left for road widening + 1.5 m setback = 2.50 m.
[SiteAgent] bottom (S) side towards neighbour built close: columns 1.0 m inside boundary, BLANK wall (no windows, < 1.5 m).
[SiteAgent] Windows allowed on: top (N, neighbour), right (E, road), left (W, neighbour). Blank walls: bottom (S)
[SiteAgent] Buildable area after setbacks: 7.60 x 13.95 m.
[StructureAgent] Stair bay: equal bays were too short for a dog-legged stair -> one row of bays made 4.43 m for the stair, the others 3.17 m.
[StructureAgent] Column grid 3 x 5 lines, bays 3.80 x 3.17/4.43 m, 15 columns of 300 mm min. Same grid on every floor (no floating columns).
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
[DaylightAgent] WARNING: dining1_F0: window 2.27 m wide is short of the 2.41 m target for a well-lit room.
[DaylightAgent] Placed 9 windows (20% of floor area target, plus extra windows on every other allowed outside wall) and 3 toilet ventilators; north/east walls preferred, west avoided.
[OutdoorAgent] Parking share: 68.3 m2 of open / setback land outside the right-of-way >= 20% of the plot (38.2 m2) OK.
[CodeCheckAgent] Ground coverage 56% (max 70%) OK.
[CodeCheckAgent] FAR 1.26 (max 1.75) OK. Built-up 240.9 m2.
[CodeCheckAgent] Light plane: 6.0 m <= 18.0 m OK.
[CodeCheckAgent] All bylaw / NBC 206 checks passed.
[StructureAgent] INFO: Stair core sits in a corner bay: if the stair walls are RCC, check torsional irregularity.
[StructureAgent] Frame check done (preliminary, not a substitute for analysis).
[CostAgent] Estimate: 2,593 sq ft built-up, standard finish, gypsum ceiling -> NPR 146.6 lakh (incl. contingency).
[CostAgent] Over budget with standard + gypsum ceiling. Best fit: basic finish + gypsum ceiling = NPR 108.8 lakh.
[CostAgent] Within budget (NPR 140.0 lakh), margin NPR 31.2 lakh.
[Orchestrator] Design accepted in round 1.
```
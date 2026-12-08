# Shrestha Residence

- Plot: 15.00 x 21.50 m (10.14 aana), **S-facing**, use: **residential**, 2 floors + terrace/mumty
- Setbacks: top 3.88 m (neighbour, N), right 1.50 m (neighbour, E), bottom 1.50 m (road, S), left 1.50 m (neighbour, W)
- Windows allowed on: bottom, left, right, top; light wells: [(1, 1)]
- Finish premium, false ceiling gypsum, kitchen open, Vastu prefer
- Design level: **premium** (floor height 3.15 m, stair flights >= 1.00 m, rules/premium.yaml)

## Cost estimate (planning level, NPR)

| Item | NPR |
|---|---:|
| structure finish | 28,349,771 |
| false ceiling | 214,080 |
| modular kitchen | 750,000 |
| open terrace | 926,966 |
| light wells | 120,000 |
| contingency | 3,036,082 |
| total | 33,396,899 |

Built-up: 4,200 sq ft

## Finish x false-ceiling options (NPR lakh, same plan)

| Finish \ Ceiling | none | PVC | gypsum | wooden |
|---|---:|---:|---:|---:|
| basic | 174.9 | 176.8 | 177.2 | 182.7 |
| standard | 234.8 | 236.8 | 237.2 | 242.7 |
| premium | 331.6 | 333.6 | **334.0** | 339.5 |

## Rooms

| Floor | Room | Size | Zone | Vastu |
|---|---|---|---|---|
| GROUND FLOOR | dining1_F0 | 13'-1" x 12'-9" | E | 2 |
| GROUND FLOOR | guest_bed1_F0 | 13'-1" x 14'-6" | NW | 3 |
| GROUND FLOOR | kitchen1_F0 | 13'-1" x 12'-9" | SE | 4 |
| GROUND FLOOR | living1_F0 | 19'-8" x 12'-9" | SW | 0 |
| GROUND FLOOR | passage2_F0 | 6'-7" x 25'-7" | W |  |
| GROUND FLOOR | passage5_F0 | 26'-3" x 12'-9" | E |  |
| GROUND FLOOR | stair_F0 | 13'-1" x 14'-6" | N | 0 |
| GROUND FLOOR | passage6_F0 | 13'-1" x 14'-6" | NE |  |
| GROUND FLOOR | toilet1_F0 | 6'-7" x 12'-9" | W | 2 |
| GROUND FLOOR | toilet2_F0 | 6'-7" x 12'-9" | W | 2 |
| GROUND FLOOR | utility1_F0 | 6'-7" x 12'-9" | S | 1 |
| FIRST FLOOR | bed1_F1 | 13'-1" x 14'-6" | NW | 2 |
| FIRST FLOOR | dress1_F1 | 6'-7" x 12'-9" | W | 2 |
| FIRST FLOOR | family1_F1 | 13'-1" x 14'-6" | NE | 2 |
| FIRST FLOOR | lobby1_F1 | 19'-8" x 12'-9" | C | 0 |
| FIRST FLOOR | master_bed1_F1 | 13'-1" x 12'-9" | SW | 4 |
| FIRST FLOOR | passage4_F1 | 26'-3" x 12'-9" | SE |  |
| FIRST FLOOR | passage6_F1 | 13'-1" x 25'-7" | E |  |
| FIRST FLOOR | stair_F1 | 13'-1" x 14'-6" | N | 0 |
| FIRST FLOOR | toilet1_F1 | 6'-7" x 12'-9" | W | 2 |
| FIRST FLOOR | toilet2_F1 | 6'-7" x 12'-9" | W | 2 |
| TERRACE FLOOR | open_terrace1_F2 | 6'-7" x 12'-9" | SW |  |
| TERRACE FLOOR | open_terrace2_F2 | 13'-1" x 12'-9" | W |  |
| TERRACE FLOOR | open_terrace3_F2 | 13'-1" x 12'-9" | W |  |
| TERRACE FLOOR | open_terrace4_F2 | 13'-1" x 14'-6" | NW |  |
| TERRACE FLOOR | open_terrace5_F2 | 13'-1" x 12'-9" | S |  |
| TERRACE FLOOR | open_terrace6_F2 | 13'-1" x 12'-9" | C |  |
| TERRACE FLOOR | open_terrace7_F2 | 13'-1" x 12'-9" | SE |  |
| TERRACE FLOOR | open_terrace8_F2 | 13'-1" x 12'-9" | E |  |
| TERRACE FLOOR | open_terrace9_F2 | 13'-1" x 12'-9" | E |  |
| TERRACE FLOOR | open_terrace10_F2 | 13'-1" x 7'-3" | NE |  |
| TERRACE FLOOR | puja1_F2 | 13'-1" x 7'-3" | NE | 5 |
| TERRACE FLOOR | stair_F2 | 13'-1" x 14'-6" | N | 0 |
| TERRACE FLOOR | store1_F2 | 6'-7" x 12'-9" | SW | 3 |

## Issues

- **warning** (CodeCheckAgent): master_bed1_F1: clear 3.77 x 3.67 m = 13.8 m2 is smaller than the premium size 14.0 m2 / 3.3 m wide (a bigger plot or fewer rooms gives bigger rooms).

## Agent log (all rounds)

```
===== design round 1 =====
[SiteAgent] Road on: bottom (S, 6.0 m). Plot is S-facing.
[SiteAgent] Plot 15.00 x 21.50 m = 322.5 m2 = 10.14 aana.
[SiteAgent] Building height ~6.3 m (2 floors + mumty) -> neighbour setback 1.5 m (residential).
[SiteAgent] Windows allowed on: top (N, neighbour), right (E, neighbour), bottom (S, road), left (W, neighbour).
[SiteAgent] Ground coverage limit 60%: house made 2.38 m shallower at the back (top side); that land stays open (garden / parking).
[SiteAgent] Buildable area after setbacks: 12.00 x 16.12 m.
[StructureAgent] Stair bay: equal bays were too short for a dog-legged stair -> one row of bays made 4.43 m for the stair, the others 3.90 m.
[StructureAgent] Column grid 4 x 5 lines, bays 4.00 x 3.90/4.43 m, 20 columns of 300 mm min. Same grid on every floor (no floating columns).
[DaylightAgent] 2 bay(s) can't have windows (interior or blank neighbour wall). Reserving bay (1, 1) as a light well (skylight / courtyard) through all floors.
[ProgramAgent] Residential house.
[ProgramAgent] Premium design: en-suite toilet for guest_bed1_F0, walk-in closet for master_bed1_F1, utility / laundry next to kitchen1_F0.
[ProgramAgent] GROUND FLOOR: stair_F0, living1_F0, kitchen1_F0, dining1_F0, toilet1_F0, guest_bed1_F0, toilet2_F0, utility1_F0
[ProgramAgent] FIRST FLOOR: master_bed1_F1, toilet1_F1, bed1_F1, toilet2_F1, lobby1_F1, family1_F1, stair_F1, dress1_F1
[ProgramAgent] TERRACE FLOOR: puja1_F2, store1_F2, stair_F2
[LayoutAgent] 7 leftover bay(s) merged into living/dining/family spaces (open plan).
[LayoutAgent] Layout solved (optimal, objective 624). Stair bay (1, 3) on all floors.
[VastuAgent] Main door on S-facing road wall, toward E end (avoid SW).
[VastuAgent] Vastu: 14/18 rooms in a preferred zone.
[AccessAgent] 14 doors placed with clash-free swings; stair entered at its floor-level end on 4 floor(s) through an opening (no door onto the flights).
[AccessAgent] 1 unused passage bay(s) turned into shop godown / study / store rooms.
[AccessAgent] 15 doors placed with clash-free swings; stair entered at its floor-level end on 4 floor(s) through an opening (no door onto the flights).
[DaylightAgent] Placed 9 windows (25% of floor area target) and 5 toilet ventilators; north/east walls preferred, west avoided.
[CodeCheckAgent] WARNING: master_bed1_F1: clear 3.77 x 3.67 m = 13.8 m2 is smaller than the premium size 14.0 m2 / 3.3 m wide (a bigger plot or fewer rooms gives bigger rooms).
[CodeCheckAgent] Ground coverage 60% (max 60%) OK.
[CodeCheckAgent] FAR 1.21 (max 1.75) OK. Built-up 390.2 m2.
[CodeCheckAgent] Light plane: 6.3 m <= 18.0 m OK.
[CodeCheckAgent] All bylaw / NBC 206 checks passed.
[StructureAgent] Frame check done (preliminary, not a substitute for analysis).
[CostAgent] Estimate: 4,200 sq ft built-up, premium finish, gypsum ceiling -> NPR 334.0 lakh (incl. contingency).
[Orchestrator] Design accepted in round 1.
```
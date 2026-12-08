# Shrestha Residence

- Plot: 15.00 x 21.50 m (10.14 aana), **S-facing**, use: **residential**, 2 floors + terrace/mumty
- Setbacks: top 3.88 m (neighbour, N), right 1.50 m (neighbour, E), bottom 1.50 m (road, S), left 1.50 m (neighbour, W)
- House shape: L / stepped, 9 of 12 grid bays built (142.5 m2 footprint)
- Windows allowed on: bottom, left, right, top; inner bays lit by: double-height living room in bay (1, 0) (tall windows, lights bays [(1, 1)])
- Finish premium, false ceiling gypsum, kitchen open, Vastu prefer
- Design level: **premium** (floor height 3.15 m, stair flights >= 1.00 m, rules/premium.yaml)

## Open land, parking and garden

- Open land outside the house and the road right-of-way: 180.0 m2
- Parking: none

## Cost estimate (planning level, NPR)

| Item | NPR |
|---|---:|
| structure finish | 21,989,679 |
| false ceiling | 223,234 |
| modular kitchen | 750,000 |
| open terrace | 704,949 |
| light wells | 0 |
| contingency | 2,366,786 |
| total | 26,034,648 |

Built-up: 3,258 sq ft

## Finish x false-ceiling options (NPR lakh, same plan)

| Finish \ Ceiling | none | PVC | gypsum | wooden |
|---|---:|---:|---:|---:|
| basic | 134.8 | 136.8 | 137.3 | 143.1 |
| standard | 181.8 | 183.8 | 184.3 | 190.1 |
| premium | 257.9 | 259.9 | **260.3** | 266.1 |

## Rooms

| Floor | Room | Size | Zone | Vastu |
|---|---|---|---|---|
| GROUND FLOOR | dining1_F0 | 26'-3" x 12'-9" | E | 2 |
| GROUND FLOOR | guest_bed1_F0 | 13'-1" x 12'-9" | SW | 0 |
| GROUND FLOOR | kitchen1_F0 | 13'-1" x 12'-9" | E | 1 |
| GROUND FLOOR | living1_F0 | 13'-1" x 25'-7" | S | 0 |
| GROUND FLOOR | passage3_F0 | 6'-7" x 12'-9" | SE |  |
| GROUND FLOOR | stair_F0 | 13'-1" x 14'-6" | NE | -6 |
| GROUND FLOOR | toilet1_F0 | 6'-7" x 12'-9" | W | 2 |
| GROUND FLOOR | toilet2_F0 | 6'-7" x 12'-9" | W | 2 |
| GROUND FLOOR | utility1_F0 | 6'-7" x 12'-9" | SE | 3 |
| FIRST FLOOR | bed1_F1 | 13'-1" x 12'-9" | SW | 1 |
| FIRST FLOOR | double_height1_F1 | 13'-1" x 12'-9" | S | 0 |
| FIRST FLOOR | dress1_F1 | 6'-7" x 12'-9" | SE | 0 |
| FIRST FLOOR | family1_F1 | 19'-8" x 12'-9" | C | 1 |
| FIRST FLOOR | lobby1_F1 | 6'-7" x 12'-9" | E | 0 |
| FIRST FLOOR | master_bed1_F1 | 13'-1" x 12'-9" | E | 0 |
| FIRST FLOOR | passage2_F1 | 19'-8" x 12'-9" | C |  |
| FIRST FLOOR | stair_F1 | 13'-1" x 14'-6" | NE | -6 |
| FIRST FLOOR | toilet1_F1 | 6'-7" x 12'-9" | SE | 0 |
| FIRST FLOOR | toilet2_F1 | 6'-7" x 12'-9" | W | 2 |
| TERRACE FLOOR | open_terrace1_F2 | 6'-7" x 12'-9" | SW |  |
| TERRACE FLOOR | open_terrace2_F2 | 13'-1" x 12'-9" | W |  |
| TERRACE FLOOR | open_terrace3_F2 | 13'-1" x 12'-9" | S |  |
| TERRACE FLOOR | open_terrace4_F2 | 13'-1" x 12'-9" | C |  |
| TERRACE FLOOR | open_terrace5_F2 | 13'-1" x 12'-9" | C |  |
| TERRACE FLOOR | open_terrace6_F2 | 13'-1" x 12'-9" | SE |  |
| TERRACE FLOOR | open_terrace7_F2 | 13'-1" x 12'-9" | E |  |
| TERRACE FLOOR | open_terrace8_F2 | 6'-7" x 12'-9" | E |  |
| TERRACE FLOOR | puja1_F2 | 6'-7" x 12'-9" | E | 3 |
| TERRACE FLOOR | stair_F2 | 13'-1" x 14'-6" | NE | -6 |
| TERRACE FLOOR | store1_F2 | 6'-7" x 12'-9" | SW | 3 |

## Issues

- **info** (VastuAgent): Vastu: stair_F0 is in NE zone (score -6). Accepted because code/daylight/structure rules come first.
- **info** (VastuAgent): Vastu: stair_F1 is in NE zone (score -6). Accepted because code/daylight/structure rules come first.
- **info** (VastuAgent): Vastu: stair_F2 is in NE zone (score -6). Accepted because code/daylight/structure rules come first.
- **warning** (DaylightAgent): living1_F0: window 1.60 m wide is short of the 5.20 m target for a well-lit room.
- **warning** (DaylightAgent): family1_F1: window 3.00 m wide is short of the 3.90 m target for a well-lit room.
- **warning** (CodeCheckAgent): master_bed1_F1: clear 3.77 x 3.67 m = 13.8 m2 is smaller than the premium size 14.0 m2 / 3.3 m wide (a bigger plot or fewer rooms gives bigger rooms).
- **info** (StructureAgent): Stair core sits in a corner bay: if the stair walls are RCC, check torsional irregularity.
- **warning** (StructureAgent): L / stepped plan: past an inside corner the building projects 67% and 52% of the plan size (both > 15%: re-entrant corner irregularity, IS 1893 Table 5 / NBC 105) - provide a seismic separation joint at the corner or a full 3D analysis.
- **info** (StructureAgent): Double-height room in bay (1, 0): first-floor slab left out there - keep the beams on all four sides at first-floor level (they tie the columns and edge the opening) and check the slab opening in the NBC 105 model.

## Agent log (all rounds)

```
===== design round 1 =====
[SiteAgent] Road on: bottom (S, 6.0 m). Plot is S-facing.
[SiteAgent] Plot 15.00 x 21.50 m = 322.5 m2 = 10.14 aana.
[SiteAgent] Building height ~6.3 m (2 floors + mumty) -> neighbour setback 1.5 m (residential).
[SiteAgent] bottom main road 6.0 m (right-of-way 6.0 m): 1.5 m setback.
[SiteAgent] Windows allowed on: top (N, neighbour), right (E, neighbour), bottom (S, road), left (W, neighbour).
[SiteAgent] Ground coverage limit 60%: house made 2.38 m shallower at the back (top side); that land stays open (garden / parking).
[SiteAgent] Buildable area after setbacks: 12.00 x 16.12 m.
[StructureAgent] Stair bay: equal bays were too short for a dog-legged stair -> one row of bays made 4.43 m for the stair, the others 3.90 m.
[StructureAgent] Column grid 4 x 5 lines, bays 4.00 x 3.90/4.43 m, 20 columns of 300 mm min. Same grid on every floor (no floating columns).
[DaylightAgent] 2 bay(s) can't have windows. Living room in bay (1, 0) made DOUBLE HEIGHT (open to the first floor) with tall windows up to 5.72 m: they light about 11.4 m deep, so bay(s) [(1, 1)] get daylight through internal glazed openings. Bay(s) [(1, 2)] stay dark: stair / toilet / store only.
[ProgramAgent] Residential house.
[ProgramAgent] Premium design: en-suite toilet for guest_bed1_F0, walk-in closet for master_bed1_F1, utility / laundry next to kitchen1_F0.
[ProgramAgent] GROUND FLOOR: stair_F0, living1_F0, kitchen1_F0, dining1_F0, toilet1_F0, guest_bed1_F0, toilet2_F0, utility1_F0
[ProgramAgent] FIRST FLOOR: master_bed1_F1, toilet1_F1, bed1_F1, toilet2_F1, lobby1_F1, family1_F1, stair_F1, double_height1_F1, dress1_F1
[ProgramAgent] TERRACE FLOOR: puja1_F2, store1_F2, stair_F2
[StructureAgent] House shape: the rooms need fewer bays than the grid has -> 3 spare corner bay(s) [(0, 3), (1, 3), (0, 2)] left open (garden / yard), house is 9 bays.
[DaylightAgent] 1 bay(s) can't have windows. Living room in bay (1, 0) made DOUBLE HEIGHT (open to the first floor) with tall windows up to 5.72 m: they light about 11.4 m deep, so bay(s) [(1, 1)] get daylight through internal glazed openings.
[ProgramAgent] Residential house.
[ProgramAgent] Premium design: en-suite toilet for guest_bed1_F0, walk-in closet for master_bed1_F1, utility / laundry next to kitchen1_F0.
[ProgramAgent] GROUND FLOOR: stair_F0, living1_F0, kitchen1_F0, dining1_F0, toilet1_F0, guest_bed1_F0, toilet2_F0, utility1_F0
[ProgramAgent] FIRST FLOOR: master_bed1_F1, toilet1_F1, bed1_F1, toilet2_F1, lobby1_F1, family1_F1, stair_F1, double_height1_F1, dress1_F1
[ProgramAgent] TERRACE FLOOR: puja1_F2, store1_F2, stair_F2
[LayoutAgent] 4 leftover bay(s) merged into living/dining/family spaces (open plan).
[LayoutAgent] Layout solved (optimal, objective 263). Stair bay (2, 3) on all floors.
[VastuAgent] Main door on S-facing road wall, toward E end (avoid SW).
[VastuAgent] Vastu: 10/18 rooms in a preferred zone.
[VastuAgent] INFO: Vastu: stair_F0 is in NE zone (score -6). Accepted because code/daylight/structure rules come first.
[VastuAgent] INFO: Vastu: stair_F1 is in NE zone (score -6). Accepted because code/daylight/structure rules come first.
[VastuAgent] INFO: Vastu: stair_F2 is in NE zone (score -6). Accepted because code/daylight/structure rules come first.
[AccessAgent] 14 doors placed with clash-free swings; stair entered at its floor-level end on 3 floor(s) through an opening (no door onto the flights).
[DaylightAgent] WARNING: living1_F0: window 1.60 m wide is short of the 5.20 m target for a well-lit room.
[DaylightAgent] WARNING: family1_F1: window 3.00 m wide is short of the 3.90 m target for a well-lit room.
[DaylightAgent] Placed 12 windows (25% of floor area target, plus extra windows on every other allowed outside wall) and 5 toilet ventilators; north/east walls preferred, west avoided. 1 tall window(s) 4.82 m high in the double-height living room; 2 internal glazed opening(s) borrow its light.
[OutdoorAgent] Parking share: 180.0 m2 of open / setback land outside the right-of-way >= 20% of the plot (64.5 m2) OK.
[CodeCheckAgent] WARNING: master_bed1_F1: clear 3.77 x 3.67 m = 13.8 m2 is smaller than the premium size 14.0 m2 / 3.3 m wide (a bigger plot or fewer rooms gives bigger rooms).
[CodeCheckAgent] Ground coverage 44% (max 60%) OK.
[CodeCheckAgent] FAR 0.94 (max 1.75) OK. Built-up 302.7 m2.
[CodeCheckAgent] Light plane: 6.3 m <= 18.0 m OK.
[CodeCheckAgent] All bylaw / NBC 206 checks passed.
[StructureAgent] INFO: Stair core sits in a corner bay: if the stair walls are RCC, check torsional irregularity.
[StructureAgent] WARNING: L / stepped plan: past an inside corner the building projects 67% and 52% of the plan size (both > 15%: re-entrant corner irregularity, IS 1893 Table 5 / NBC 105) - provide a seismic separation joint at the corner or a full 3D analysis.
[StructureAgent] INFO: Double-height room in bay (1, 0): first-floor slab left out there - keep the beams on all four sides at first-floor level (they tie the columns and edge the opening) and check the slab opening in the NBC 105 model.
[StructureAgent] Frame check done (preliminary, not a substitute for analysis).
[CostAgent] Estimate: 3,258 sq ft built-up, premium finish, gypsum ceiling -> NPR 260.3 lakh (incl. contingency).
[Orchestrator] Design accepted in round 1.
```
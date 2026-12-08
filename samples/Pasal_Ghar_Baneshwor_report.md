# Pasal Ghar Baneshwor

- Plot: 10.00 x 16.00 m (5.03 aana), **S-facing**, use: **mixed**, 3 floors + terrace/mumty
- Setbacks: top 2.00 m (neighbour, N), right 2.00 m (neighbour, E), bottom 1.50 m (road, S), left 2.00 m (neighbour, W)
- Windows allowed on: bottom, left, right, top; light wells: none
- Finish standard, false ceiling gypsum, kitchen open, Vastu prefer

## Cost estimate (planning level, NPR)

| Item | NPR |
|---|---:|
| structure finish | 12,782,131 |
| false ceiling | 178,950 |
| modular kitchen | 350,000 |
| open terrace | 322,917 |
| light wells | 0 |
| contingency | 1,363,400 |
| total | 14,997,398 |

Built-up: 2,691 sq ft; budget NPR 15,000,000

## Finish x false-ceiling options (NPR lakh, same plan)

| Finish \ Ceiling | none | PVC | gypsum | wooden |
|---|---:|---:|---:|---:|
| basic | 108.8 ✓ | 110.4 ✓ | 110.8 ✓ | 115.4 ✓ |
| standard | 148.0 ✓ | 149.6 ✓ | **150.0** ✓ | 154.6 |
| premium | 211.6 | 213.2 | 213.6 | 218.2 |

## Rooms

| Floor | Room | Size | Zone | Vastu |
|---|---|---|---|---|
| GROUND FLOOR | passage4_F0 | 9'-10" x 13'-8" | NE |  |
| GROUND FLOOR | passage2_F0 | 9'-10" x 13'-8" | NW |  |
| GROUND FLOOR | shop1_F0 | 9'-10" x 27'-4" | SE | 0 |
| GROUND FLOOR | stair_F0 | 9'-10" x 13'-8" | SW | 3 |
| GROUND FLOOR | store1_F0 | 9'-10" x 6'-10" | W | 2 |
| GROUND FLOOR | toilet1_F0 | 9'-10" x 6'-10" | NW | 3 |
| FIRST FLOOR | dining1_F1 | 9'-10" x 13'-8" | E | 2 |
| FIRST FLOOR | guest_bed1_F1 | 9'-10" x 13'-8" | NW | 3 |
| FIRST FLOOR | kitchen1_F1 | 9'-10" x 13'-8" | NE | -5 |
| FIRST FLOOR | living1_F1 | 9'-10" x 13'-8" | SE | 0 |
| FIRST FLOOR | lobby1_F1 | 9'-10" x 6'-10" | W | 0 |
| FIRST FLOOR | stair_F1 | 9'-10" x 13'-8" | SW | 3 |
| FIRST FLOOR | toilet1_F1 | 9'-10" x 6'-10" | W | 2 |
| SECOND FLOOR | bed1_F2 | 9'-10" x 13'-8" | NE | -2 |
| SECOND FLOOR | family1_F2 | 9'-10" x 20'-6" | E | 2 |
| SECOND FLOOR | lobby1_F2 | 9'-10" x 6'-10" | SE | 0 |
| SECOND FLOOR | master_bed1_F2 | 9'-10" x 13'-8" | W | 2 |
| SECOND FLOOR | stair_F2 | 9'-10" x 13'-8" | SW | 3 |
| SECOND FLOOR | toilet1_F2 | 9'-10" x 6'-10" | NW | 3 |
| SECOND FLOOR | toilet2_F2 | 9'-10" x 6'-10" | NW | 3 |
| TERRACE FLOOR | open_terrace1_F3 | 9'-10" x 6'-10" | W |  |
| TERRACE FLOOR | open_terrace2_F3 | 9'-10" x 13'-8" | NW |  |
| TERRACE FLOOR | open_terrace3_F3 | 9'-10" x 13'-8" | SE |  |
| TERRACE FLOOR | open_terrace4_F3 | 9'-10" x 13'-8" | E |  |
| TERRACE FLOOR | open_terrace5_F3 | 9'-10" x 6'-10" | NE |  |
| TERRACE FLOOR | puja1_F3 | 9'-10" x 6'-10" | NE | 5 |
| TERRACE FLOOR | stair_F3 | 9'-10" x 13'-8" | SW | 3 |
| TERRACE FLOOR | store1_F3 | 9'-10" x 6'-10" | W | 2 |

## Issues

- **info** (VastuAgent): Vastu: kitchen1_F1 is in NE zone (score -5). Accepted because code/daylight/structure rules come first.
- **info** (VastuAgent): Vastu: bed1_F2 is in NE zone (score -2). Accepted because code/daylight/structure rules come first.
- **warning** (DaylightAgent): family1_F2: window 2.40 m wide is short of the 2.50 m target for a well-lit room.
- **warning** (CodeCheckAgent): stair_F0: stair bay 3.94 m long, a comfortable dog-legged stair needs 4.20 m - risers will be steeper or use a winder.
- **warning** (StructureAgent): 1 shop(s) with open shutters on the ground floor under walled floors = soft-storey risk. Keep the rear and side infill walls full height, avoid removing walls later, and run a proper NBC 105 analysis (ETABS / OpenSeesPy).
- **info** (StructureAgent): Stair core sits in a corner bay: if the stair walls are RCC, check torsional irregularity.

## Agent log (all rounds)

```
===== design round 1 =====
[SiteAgent] Road on: bottom (S, 6.0 m). Plot is S-facing.
[SiteAgent] Plot 10.00 x 16.00 m = 160.0 m2 = 5.03 aana.
[SiteAgent] Building height ~9.0 m (3 floors + mumty) -> neighbour setback 2.0 m (mixed).
[SiteAgent] Windows allowed on: top (N, neighbour), right (E, neighbour), bottom (S, road), left (W, neighbour).
[SiteAgent] Buildable area after setbacks: 6.00 x 12.50 m.
[StructureAgent] Column grid 3 x 4 lines, bays ~3.00 x 4.17 m, 12 columns of 300 mm min. Same grid on every floor (no floating columns).
[DaylightAgent] Every bay has an outside wall where windows are allowed.
[ProgramAgent] Mixed use: 1 shop(s) along the road, separate residential stair with its own door from the road. Floors above are residential.
[ProgramAgent] GROUND FLOOR: stair_F0, shop1_F0, toilet1_F0, store1_F0
[ProgramAgent] FIRST FLOOR: lobby1_F1, living1_F1, kitchen1_F1, dining1_F1, toilet1_F1, guest_bed1_F1, stair_F1
[ProgramAgent] SECOND FLOOR: master_bed1_F2, toilet1_F2, bed1_F2, toilet2_F2, lobby1_F2, family1_F2, stair_F2
[ProgramAgent] TERRACE FLOOR: puja1_F3, store1_F3, stair_F3
[LayoutAgent] 2 leftover bay(s) merged into living/dining/family spaces (open plan).
[LayoutAgent] Layout solved (optimal, objective 484). Stair bay (0, 0) on all floors.
[VastuAgent] Main door on S-facing road wall, toward E end (avoid SW).
[VastuAgent] Vastu: 15/18 rooms in a preferred zone.
[VastuAgent] INFO: Vastu: kitchen1_F1 is in NE zone (score -5). Accepted because code/daylight/structure rules come first.
[VastuAgent] INFO: Vastu: bed1_F2 is in NE zone (score -2). Accepted because code/daylight/structure rules come first.
[AccessAgent] 13 doors placed with clash-free swings; stair entered at its floor-level end on 3 floor(s) through an opening (no door onto the flights).
[AccessAgent] 2 unused passage bay(s) turned into shop godown / study / store rooms.
[AccessAgent] ERROR: passage2_F0 (GROUND FLOOR): no door position whose swing is clear of other doors and the stair.
[AccessAgent] ERROR: passage2_F0 (GROUND FLOOR) cannot be reached from the entrance.
[AccessAgent] 14 doors placed with clash-free swings; stair entered at its floor-level end on 3 floor(s) through an opening (no door onto the flights).
[DaylightAgent] WARNING: family1_F2: window 2.40 m wide is short of the 2.50 m target for a well-lit room.
[DaylightAgent] Placed 7 windows (20% of floor area target) and 4 toilet ventilators; north/east walls preferred, west avoided.
[CodeCheckAgent] WARNING: stair_F0: stair bay 3.94 m long, a comfortable dog-legged stair needs 4.20 m - risers will be steeper or use a winder.
[CodeCheckAgent] Ground coverage 47% (max 70%) OK.
[CodeCheckAgent] FAR 1.56 (max 1.75) OK. Built-up 250.0 m2.
[CodeCheckAgent] Light plane: 9.0 m <= 18.0 m OK.
[CodeCheckAgent] All bylaw / NBC 206 checks passed.
[StructureAgent] WARNING: 1 shop(s) with open shutters on the ground floor under walled floors = soft-storey risk. Keep the rear and side infill walls full height, avoid removing walls later, and run a proper NBC 105 analysis (ETABS / OpenSeesPy).
[StructureAgent] INFO: Stair core sits in a corner bay: if the stair walls are RCC, check torsional irregularity.
[StructureAgent] Frame check done (preliminary, not a substitute for analysis).
[CostAgent] Estimate: 2,691 sq ft built-up, premium finish, wooden ceiling -> NPR 218.2 lakh (incl. contingency).
[CostAgent] Over budget with premium + wooden ceiling. Best fit: standard finish + gypsum ceiling = NPR 150.0 lakh.
[CostAgent] Within budget (NPR 150.0 lakh), margin NPR 0.0 lakh.
[Orchestrator] Door/route problem in this layout -> re-solving with another layout (seed 18) before changing the program.
===== design round 2 =====
[SiteAgent] Road on: bottom (S, 6.0 m). Plot is S-facing.
[SiteAgent] Plot 10.00 x 16.00 m = 160.0 m2 = 5.03 aana.
[SiteAgent] Building height ~9.0 m (3 floors + mumty) -> neighbour setback 2.0 m (mixed).
[SiteAgent] Windows allowed on: top (N, neighbour), right (E, neighbour), bottom (S, road), left (W, neighbour).
[SiteAgent] Buildable area after setbacks: 6.00 x 12.50 m.
[StructureAgent] Column grid 3 x 4 lines, bays ~3.00 x 4.17 m, 12 columns of 300 mm min. Same grid on every floor (no floating columns).
[DaylightAgent] Every bay has an outside wall where windows are allowed.
[ProgramAgent] Mixed use: 1 shop(s) along the road, separate residential stair with its own door from the road. Floors above are residential.
[ProgramAgent] GROUND FLOOR: stair_F0, shop1_F0, toilet1_F0, store1_F0
[ProgramAgent] FIRST FLOOR: lobby1_F1, living1_F1, kitchen1_F1, dining1_F1, toilet1_F1, guest_bed1_F1, stair_F1
[ProgramAgent] SECOND FLOOR: master_bed1_F2, toilet1_F2, bed1_F2, toilet2_F2, lobby1_F2, family1_F2, stair_F2
[ProgramAgent] TERRACE FLOOR: puja1_F3, store1_F3, stair_F3
[LayoutAgent] 2 leftover bay(s) merged into living/dining/family spaces (open plan).
[LayoutAgent] Layout solved (optimal, objective 484). Stair bay (0, 0) on all floors.
[VastuAgent] Main door on S-facing road wall, toward E end (avoid SW).
[VastuAgent] Vastu: 15/18 rooms in a preferred zone.
[VastuAgent] INFO: Vastu: kitchen1_F1 is in NE zone (score -5). Accepted because code/daylight/structure rules come first.
[VastuAgent] INFO: Vastu: bed1_F2 is in NE zone (score -2). Accepted because code/daylight/structure rules come first.
[AccessAgent] 13 doors placed with clash-free swings; stair entered at its floor-level end on 3 floor(s) through an opening (no door onto the flights).
[AccessAgent] 2 unused passage bay(s) turned into shop godown / study / store rooms.
[AccessAgent] ERROR: passage2_F0 (GROUND FLOOR): no door position whose swing is clear of other doors and the stair.
[AccessAgent] ERROR: passage2_F0 (GROUND FLOOR) cannot be reached from the entrance.
[AccessAgent] 14 doors placed with clash-free swings; stair entered at its floor-level end on 3 floor(s) through an opening (no door onto the flights).
[DaylightAgent] WARNING: family1_F2: window 2.40 m wide is short of the 2.50 m target for a well-lit room.
[DaylightAgent] Placed 7 windows (20% of floor area target) and 4 toilet ventilators; north/east walls preferred, west avoided.
[CodeCheckAgent] WARNING: stair_F0: stair bay 3.94 m long, a comfortable dog-legged stair needs 4.20 m - risers will be steeper or use a winder.
[CodeCheckAgent] Ground coverage 47% (max 70%) OK.
[CodeCheckAgent] FAR 1.56 (max 1.75) OK. Built-up 250.0 m2.
[CodeCheckAgent] Light plane: 9.0 m <= 18.0 m OK.
[CodeCheckAgent] All bylaw / NBC 206 checks passed.
[StructureAgent] WARNING: 1 shop(s) with open shutters on the ground floor under walled floors = soft-storey risk. Keep the rear and side infill walls full height, avoid removing walls later, and run a proper NBC 105 analysis (ETABS / OpenSeesPy).
[StructureAgent] INFO: Stair core sits in a corner bay: if the stair walls are RCC, check torsional irregularity.
[StructureAgent] Frame check done (preliminary, not a substitute for analysis).
[CostAgent] Estimate: 2,691 sq ft built-up, standard finish, gypsum ceiling -> NPR 150.0 lakh (incl. contingency).
[CostAgent] Within budget (NPR 150.0 lakh), margin NPR 0.0 lakh.
[Orchestrator] Door/route problem in this layout -> re-solving with another layout (seed 35) before changing the program.
===== design round 3 =====
[SiteAgent] Road on: bottom (S, 6.0 m). Plot is S-facing.
[SiteAgent] Plot 10.00 x 16.00 m = 160.0 m2 = 5.03 aana.
[SiteAgent] Building height ~9.0 m (3 floors + mumty) -> neighbour setback 2.0 m (mixed).
[SiteAgent] Windows allowed on: top (N, neighbour), right (E, neighbour), bottom (S, road), left (W, neighbour).
[SiteAgent] Buildable area after setbacks: 6.00 x 12.50 m.
[StructureAgent] Column grid 3 x 4 lines, bays ~3.00 x 4.17 m, 12 columns of 300 mm min. Same grid on every floor (no floating columns).
[DaylightAgent] Every bay has an outside wall where windows are allowed.
[ProgramAgent] Mixed use: 1 shop(s) along the road, separate residential stair with its own door from the road. Floors above are residential.
[ProgramAgent] GROUND FLOOR: stair_F0, shop1_F0, toilet1_F0, store1_F0
[ProgramAgent] FIRST FLOOR: lobby1_F1, living1_F1, kitchen1_F1, dining1_F1, toilet1_F1, guest_bed1_F1, stair_F1
[ProgramAgent] SECOND FLOOR: master_bed1_F2, toilet1_F2, bed1_F2, toilet2_F2, lobby1_F2, family1_F2, stair_F2
[ProgramAgent] TERRACE FLOOR: puja1_F3, store1_F3, stair_F3
[LayoutAgent] 2 leftover bay(s) merged into living/dining/family spaces (open plan).
[LayoutAgent] Layout solved (optimal, objective 484). Stair bay (0, 0) on all floors.
[VastuAgent] Main door on S-facing road wall, toward E end (avoid SW).
[VastuAgent] Vastu: 15/18 rooms in a preferred zone.
[VastuAgent] INFO: Vastu: kitchen1_F1 is in NE zone (score -5). Accepted because code/daylight/structure rules come first.
[VastuAgent] INFO: Vastu: bed1_F2 is in NE zone (score -2). Accepted because code/daylight/structure rules come first.
[AccessAgent] 13 doors placed with clash-free swings; stair entered at its floor-level end on 3 floor(s) through an opening (no door onto the flights).
[AccessAgent] 2 unused passage bay(s) turned into shop godown / study / store rooms.
[AccessAgent] ERROR: passage2_F0 (GROUND FLOOR): no door position whose swing is clear of other doors and the stair.
[AccessAgent] ERROR: passage2_F0 (GROUND FLOOR) cannot be reached from the entrance.
[AccessAgent] 14 doors placed with clash-free swings; stair entered at its floor-level end on 3 floor(s) through an opening (no door onto the flights).
[DaylightAgent] WARNING: family1_F2: window 2.40 m wide is short of the 2.50 m target for a well-lit room.
[DaylightAgent] Placed 7 windows (20% of floor area target) and 4 toilet ventilators; north/east walls preferred, west avoided.
[CodeCheckAgent] WARNING: stair_F0: stair bay 3.94 m long, a comfortable dog-legged stair needs 4.20 m - risers will be steeper or use a winder.
[CodeCheckAgent] Ground coverage 47% (max 70%) OK.
[CodeCheckAgent] FAR 1.56 (max 1.75) OK. Built-up 250.0 m2.
[CodeCheckAgent] Light plane: 9.0 m <= 18.0 m OK.
[CodeCheckAgent] All bylaw / NBC 206 checks passed.
[StructureAgent] WARNING: 1 shop(s) with open shutters on the ground floor under walled floors = soft-storey risk. Keep the rear and side infill walls full height, avoid removing walls later, and run a proper NBC 105 analysis (ETABS / OpenSeesPy).
[StructureAgent] INFO: Stair core sits in a corner bay: if the stair walls are RCC, check torsional irregularity.
[StructureAgent] Frame check done (preliminary, not a substitute for analysis).
[CostAgent] Estimate: 2,691 sq ft built-up, standard finish, gypsum ceiling -> NPR 150.0 lakh (incl. contingency).
[CostAgent] Within budget (NPR 150.0 lakh), margin NPR 0.0 lakh.
[Orchestrator] Door/route problem in this layout -> re-solving with another layout (seed 52) before changing the program.
===== design round 4 =====
[SiteAgent] Road on: bottom (S, 6.0 m). Plot is S-facing.
[SiteAgent] Plot 10.00 x 16.00 m = 160.0 m2 = 5.03 aana.
[SiteAgent] Building height ~9.0 m (3 floors + mumty) -> neighbour setback 2.0 m (mixed).
[SiteAgent] Windows allowed on: top (N, neighbour), right (E, neighbour), bottom (S, road), left (W, neighbour).
[SiteAgent] Buildable area after setbacks: 6.00 x 12.50 m.
[StructureAgent] Column grid 3 x 4 lines, bays ~3.00 x 4.17 m, 12 columns of 300 mm min. Same grid on every floor (no floating columns).
[DaylightAgent] Every bay has an outside wall where windows are allowed.
[ProgramAgent] Mixed use: 1 shop(s) along the road, separate residential stair with its own door from the road. Floors above are residential.
[ProgramAgent] GROUND FLOOR: stair_F0, shop1_F0, toilet1_F0, store1_F0
[ProgramAgent] FIRST FLOOR: lobby1_F1, living1_F1, kitchen1_F1, dining1_F1, toilet1_F1, guest_bed1_F1, stair_F1
[ProgramAgent] SECOND FLOOR: master_bed1_F2, toilet1_F2, bed1_F2, toilet2_F2, lobby1_F2, family1_F2, stair_F2
[ProgramAgent] TERRACE FLOOR: puja1_F3, store1_F3, stair_F3
[LayoutAgent] 3 leftover bay(s) merged into living/dining/family spaces (open plan).
[LayoutAgent] Layout solved (optimal, objective 484). Stair bay (0, 0) on all floors.
[VastuAgent] Main door on S-facing road wall, toward E end (avoid SW).
[VastuAgent] Vastu: 15/18 rooms in a preferred zone.
[VastuAgent] INFO: Vastu: kitchen1_F1 is in NE zone (score -5). Accepted because code/daylight/structure rules come first.
[VastuAgent] INFO: Vastu: bed1_F2 is in NE zone (score -2). Accepted because code/daylight/structure rules come first.
[AccessAgent] 13 doors placed with clash-free swings; stair entered at its floor-level end on 3 floor(s) through an opening (no door onto the flights).
[AccessAgent] 1 unused passage bay(s) turned into shop godown / study / store rooms.
[AccessAgent] 14 doors placed with clash-free swings; stair entered at its floor-level end on 3 floor(s) through an opening (no door onto the flights).
[DaylightAgent] WARNING: family1_F2: window 2.40 m wide is short of the 2.50 m target for a well-lit room.
[DaylightAgent] Placed 7 windows (20% of floor area target) and 4 toilet ventilators; north/east walls preferred, west avoided.
[CodeCheckAgent] WARNING: stair_F0: stair bay 3.94 m long, a comfortable dog-legged stair needs 4.20 m - risers will be steeper or use a winder.
[CodeCheckAgent] Ground coverage 47% (max 70%) OK.
[CodeCheckAgent] FAR 1.56 (max 1.75) OK. Built-up 250.0 m2.
[CodeCheckAgent] Light plane: 9.0 m <= 18.0 m OK.
[CodeCheckAgent] All bylaw / NBC 206 checks passed.
[StructureAgent] WARNING: 1 shop(s) with open shutters on the ground floor under walled floors = soft-storey risk. Keep the rear and side infill walls full height, avoid removing walls later, and run a proper NBC 105 analysis (ETABS / OpenSeesPy).
[StructureAgent] INFO: Stair core sits in a corner bay: if the stair walls are RCC, check torsional irregularity.
[StructureAgent] Frame check done (preliminary, not a substitute for analysis).
[CostAgent] Estimate: 2,691 sq ft built-up, standard finish, gypsum ceiling -> NPR 150.0 lakh (incl. contingency).
[CostAgent] Within budget (NPR 150.0 lakh), margin NPR 0.0 lakh.
[Orchestrator] Design accepted in round 4.
```
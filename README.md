# Optimal Material Reachability in Chess

Which material compositions can occur in a game where **every move by both players is optimal from the standard starting position**?

**If the standard opening is drawn and both players minimize distance to a terminal draw, at least one of `KRR–K` and `K–KRR` is absent from every optimal game.** Both materials occur in legal histories from the opening. This result holds with and without the automatic 75-move draw. [Theorem and proof](docs/result.md#a-forbidden-material-for-a-drawn-opening)

## Research progress

The earlier results below use the baseline model without move-count or repetition draws. The new two-rook result uses the parity of the terminal ply. Its proof transfers to the 75-move model because the first appearance of either material resets the counter and the one-sided mate bound is 32 plies. [Rules and research plan](docs/research-strategy.md)

The [Stage A analysis](docs/stage-a-complexity.md) proves a reduction in an explicit game family: even with a guaranteed winning start and a single material resource that can only disappear, deciding whether an outcome-compatible material is missing from all strict optimal paths can encode another game's WDL result. This is **not** a reduction for orthodox chess. It shows why a smaller answer and monotone material alone do not make the chess question easier.

The [Stage A2 audit](docs/stage-a2-literature.md) checks exact theorems about reachability games, quantitative optimal play, abstraction soundness, generalized chess, historical reachability, and endgame-table metrics. It identifies the missing chess-specific step: a sound, useful cover of **all** optimal first entries from `s₀` into a chosen material layer.

[Stage B](docs/stage-b-targets.md) screens mechanism-driven materials and records four independently replayed historical terminal witnesses, including a White mate with all Black resources intact. These establish `H_W`, `H_L`, and `H_D` examples; none proves an optimal opening path or a forbidden material.

[Stages D–F](docs/stages-d-f.md) prove a rank-budget first-entry barrier: a complete cover of optimal entries with local DTM smaller than the legal distance to a target would exclude that target without knowing opening DTM. No such cover has yet been certified for a concrete forbidden material. The document records the best conditional conclusion in each W, D-WDL, D-DTD, and L case.

The bare-kings candidate would follow from an opening DTD of at most 31 plies. That bound remains open. [Bare-kings candidate](docs/research-strategy.md#first-target-with-the-opening-assumed-drawn)

The [18-piece target dossier](docs/target-dossier-18.md) now proves an exact capture-and-promotion ledger for every legal history to `KP–KQ⁹R²B²N²`: Black retains all 16 resources, White makes no capture, and each first entry into a lower piece-count layer is after a Black capture with White to move. The claimed historical White-win certificate for this target is still unavailable, so `H_W` membership remains unverified.

The [12-piece fallback dossier](docs/target-dossier-12.md) records the weaker event frontier for `KP–KQ⁹`. A separate [26-piece draw dossier](docs/target-dossier-draw.md) gives a fixed first-entry turn and a verified `H_D` witness, while identifying the missing draw-preserving prefix needed for a DTD bound.

### Retained local endgame results

The original exact endgame study remains in this working tree. Its [theorems](docs/model-and-theorems.md) prove source-to-target material barriers, including `KQ^a–K → KQ–K` for `a≥4` under strict DTM and `KP–KQ^a → KP–K` for `a≥2` under the stated WDL/DTD conditions. Its [result tables](docs/results.md), [certificates](proofs/wdl_proofs.json), [solvers](src/), and [reproduction guide](docs/reproduction.md) are retained. The quick structural check validates 134,918 negative pair rows, 1,002 propagated exclusions, and legal replay of the released positive paths.

These are **local** results for locally legal endgame states. They do not by themselves show that a source state occurs on a fully optimal path from the standard opening. Some old calculations use automatic third repetition and omit castling; their rule model must be matched before transfer to this project's no-repetition opening model. See [scope and provenance](docs/prior-work.md).

### Conditional chess restriction

In the draw model where both players use the shortest path to a terminal draw as a tie-breaker, an optimal game that reaches `KP–K` cannot later reach a **nonterminal** `KQ–K` or `KR–K` for the same side. In particular, neither of these material sequences can occur:

```text
KP–K → KQ–K → K–K
KP–K → KR–K → K–K
```

The proof uses the legal choice to promote to a bishop or knight, immediately creating a dead position. It does not need the value or mate distance of the opening. A queen or rook promotion that itself causes stalemate is a terminal exception; the theorem does not exclude its material. See the [complete statement and proof](docs/result.md).

The retained queen-only DTM boundary has also been [regenerated in a focused audit](scripts/reproduce_queen_boundary.py) and transferred to the opening rules: conditional on a White win, a fully optimal game cannot visit `KQ^a–K` with `a≥4` and later `KQ–K`; the color-reflected conditional Black-win statement also holds. A [second focused audit](scripts/reproduce_pawn_queen_boundary.py) transfers the WDL-only restriction `KP–KQ^a → KP–K` for a pawn-side win and `a≥2`. It also checks a concrete D-WDL path that is excluded by D-DTD.

These earlier restrictions exclude particular material sequences. The two-rook theorem establishes existence of an excluded material for D-DTD. The White-win, Black-win, and D-WDL cases remain open.

## Research map

| Document | Purpose |
| --- | --- |
| [Problem and rules](docs/problem.md) | Full state, optimality, material sets, and four conditional cases |
| [Stage A: complexity](docs/stage-a-complexity.md) | Formal reduction, exact dependencies, and limits for chess |
| [Stage A2: theorem audit](docs/stage-a2-literature.md) | Source-specific transfer map and the missing lemma |
| [Stage B: target screening](docs/stage-b-targets.md) | Verified historical controls and ranked candidate mechanisms |
| [Stage C: existence attempts](docs/stage-c-existence.md) | Failed counting, horizon, and local-barrier arguments with exact missing conditions |
| [Stages D–F: barrier and conclusions](docs/stages-d-f.md) | Proved transfer criterion, chess attempts, four-case status, and application limits |
| [Research strategy](docs/research-strategy.md) | Two-rook result, rules comparison, and remaining proof obligations |
| [18-piece target dossier](docs/target-dossier-18.md) | Proved resource ledger, last-event split, and certificate gap |
| [12-piece fallback dossier](docs/target-dossier-12.md) | Nine-queen resource ledger and weaker turn frontier |
| [26-piece draw dossier](docs/target-dossier-draw.md) | Verified `H_D` target, capture frontier, and DTD gap |
| [Proved results](docs/result.md) | Two-rook parity theorem and the earlier trajectory restrictions |
| [Methods and next steps](docs/methods.md) | Literature, proof mechanisms, candidate targets, and missing links |
| [Retained local study](docs/prior-work.md) | Endgame findings restored in this tree and their transfer limits |
| [Local endgame theorems](docs/model-and-theorems.md) | Exact transition and trajectory barriers in the retained local model |
| [Local results and reproduction](docs/results.md) | Tables, certificates, solvers, verification instructions, and coverage |
| [Research standards](CONTRIBUTING.md) | Evidence and reproducibility requirements for new claims |

## Scope and status

- **Proved in this investigation:** the abstract-game reduction and its limits; the rank-budget first-entry criterion; the 18-piece target resource ledger; the draw-policy inclusion; and a 79/80-ply historical lower bound for nine queens. The promotion-fork proof is given self-containedly, with prior-work provenance.
- **Retained local evidence:** small-endgame transition and path results from [release `457fc79`](https://github.com/polilog/chess-material-dynamics/tree/457fc79d507ef5c3c78b5450f964f1df438976ca), now present again in `src/`, `results/`, and `proofs/`. Their model omits castling and does not certify optimal prefixes from the opening.
- **Open:** which of the two opposite-color rook materials is excluded in each D-DTD model, and whether an exclusion exists in the decisive or D-WDL cases.

The endgame data and solvers are in the working tree. Run `python3 scripts/reproduce.py structure` for the retained structural and witness checks. The short opening-history witnesses are reproducible with `python3 -m pip install -r requirements.txt` followed by `python3 scripts/verify_historical_witnesses.py`. No chess engine evaluation is treated as a proof of the starting position's value.

Run `python3 scripts/reproduce_rook_parity.py` to regenerate and check the local rank certificate used by the opening theorem.

# Research plan for a forbidden opening material

The deliverable is a named material `M` and a conditional exclusion from the standard start. Assuming an outcome `v`, give a legal history to a position of material `M` and value `v`, then exclude that material from **every** fully optimal game from the start. Both sets include terminal positions. A single assumed outcome is enough for the first result. Compare the proof under both rule variants below.

**Result for a drawn opening.** A parity argument proves that at least one of `KRR–K` and `K–KRR` is absent from all shortest optimal draws, under each rule variant. Both materials have verified histories from the opening. Each can first appear on a drawn optimal path only as a terminal stalemate, and their stalemates require opposite parities of the final ply. This establishes the existence claim while leaving the exact opening DTD parity undetermined. [Theorem, witnesses, and calculation](result.md#a-forbidden-material-for-a-drawn-opening)

## Rules with and without the 75-move draw

- **Baseline without a move limit.** Checkmate, stalemate and dead positions end the game. Infinite play has value D. Full states retain placement, side to move, castling rights and en passant. [Original model](problem.md)
- **Comparison with the automatic 75-move rule.** Add the halfmove counter `c` to the state. A capture or pawn move resets it to zero. Every other move increases it by one. Reaching 150 plies without a reset ends play in a draw, with checkmate taking precedence on the threshold move. Both variants omit the 50-move claim and draw rules based on repetition, so the comparison isolates the effect of Article 9.6.2. [FIDE Laws, Article 9.6.2](https://handbook.fide.com/chapter/e012023)

In each variant, preserve WDL first. The winner minimizes DTM and the defender maximizes it. In a drawn position both players minimize plies to a terminal draw (DTD) among WDL-preserving moves. Without the counter, a drawn state with no such finite route has `DTD=∞` and all its draw-preserving moves are tied. Retain every tied move. Evaluate the opening hypothesis in the same variant as the theorem.

The entire length of an optimal draw can exceed 150 plies because the counter resets. The `DTD(s₀)≤31` bound below is a proof target in each model.

The automatic-counter game permits backward certificates on an acyclic graph. Order states lexicographically by `(piece count + sum of remaining promotion ranks for all pawns, 150 − c)`. A capture or pawn move decreases the first coordinate. Every other move decreases the second. In the baseline, a proof that one side can avoid mate may use a closed set of states containing no mate against that side. The set must contain a legal safe reply at each of its turns and all legal successors at the opponent's turns, with permitted terminal outcomes as leaves.

### What transfers between models

**Draws.** Each side's baseline nonloss strategy remains a nonloss strategy in the counter model, since the added rule can only end a play early in a draw. Every baseline D state is therefore D at every compatible counter value. A baseline draw-preserving route to a terminal draw lifts to the counter model up to its first terminal state, which can arrive earlier. Thus `DTD₇₅(s,c) ≤ DTD₀(s)` for baseline D states. A counter D state may come from a baseline decisive position, so a short route certified only with the counter provides a result only in that model.

**Decisive distances.** A forced win with the counter also forces a win for the same side in the baseline, since a counter draw cannot occur on any branch of that winning strategy. If a baseline decisive state has exact DTM `d≤150−c`, its fastest guaranteed mate still fits the counter on every reply. A reset can only give it more time, and mate takes precedence at the threshold. A faster guaranteed mate under the counter would also force mate within that many plies without the counter, so WDL and DTM agree at that state. For a local barrier, check the condition at every state whose value or distance is used in the proof, including competing moves. Determine any remaining cases directly in the counter model.

## First target with the opening assumed drawn

The original bare-kings approach below remains a candidate for an exclusion that identifies a single material without knowing the opening DTD parity. Its 31-ply upper bound remains uncertified.

**Candidate `K–K` (bare kings).** Replay of François Labelle's published P0330 reaches bare kings after 39 plies. From its penultimate position (White king e4, Black king e2 and pawn e5, White to move), the following continuation reaches mate. This witnesses that every proper prefix of the original game is live. The original last capture gives the terminal draw. Both continuations are shorter than the counter threshold even before resets, so `K–K ∈ H_D` in both models. [Labelle's article](https://wismuth.com/chess/2kings.html) and [P0330 solution](https://www.janko.at/Retros/Strategems/N58.htm)

```text
Kd5 e4 Kc4 e3 Kb3 Kf2 Ka2 e2 Ka1 e1=Q+ Ka2 Qe2+
Ka1 Ke3 Kb1 Kd3 Ka1 Kc2 Ka2 Qa6#
```

**A bound of `DTD(s₀)≤31` suffices.** Reaching bare kings removes 30 pieces. Each capture removes one and neither side can capture on its first turn. Thus every legal first appearance is at ply 32 or later in either model. When opening DTD is finite, every fully optimal path from a drawn root ends at exactly that length. A draw-preserving route of at most 31 plies would prove `K–K ∈ H_D \ R_D` conditional on the opening draw in the chosen model. One certificate can serve both conditional theorems. Certify every state after the first move as D in the baseline, lift those states to the counter model, and apply each model's opening-draw hypothesis only at `s₀`.

Start the route search in the baseline using stalemates and dead positions reachable within the budget. The 19-ply Loyd stalemate supplies a concrete route to audit. Build WDL certificates backward along each candidate route. A certified drawn child gives the mover a nonloss strategy. To certify the other side's nonloss, cover **every** legal move of the mover. Together these prove that the intermediate position is drawn. The hypothesis supplies WDL at the opening. A certified mate refutes a proposed route, while failure to find a short mate leaves the branch unresolved. In the counter comparison, reuse certified baseline draws and consider counter-dependent nonloss strategies for the unresolved branches. [Loyd's stalemate dossier](target-dossier-draw.md)

If certification repeatedly stops at broad opening positions, switch from a global length bound to a cut near the target. Every route to bare kings must pass through a three-piece position immediately before the last capture. Its extra piece must be a pawn, rook, or queen, since a lone bishop or knight would already make the position dead. Classify the three-piece entrances with the existing baseline tables and carry the surviving states backward into the four-piece layer. Repeat with the counter, retaining whether each entry or later move resets it. This track produces a global exclusion only when a proved cut covers all routes from the opening. [Small-piece results](results.md#exact-four-man-layer)

## If the assumed opening outcome is decisive

For a White win and a Black win, begin with a short terminal mate from the [verified histories](stage-b-targets.md#verified-historical-and-outcome-compatible-controls) as a membership control. Then prioritize materials with both a legal mate or certified winning position in that outcome and an identifiable compulsory event, such as the loss of the last pawn or a capture reducing the position to a small exact layer. Consider both colors from the actual White-to-move start. The nine-queen ledgers can be reused if their compatible historical witnesses become available. [18-piece dossier](target-dossier-18.md) and [12-piece dossier](target-dossier-12.md)

For each candidate, work backward from the **entire** material class and enumerate its legal entry types, including promotions within a piece-count layer. On every remaining route, seek an optimality obstruction with a specific inequality.

- At a frontier state of the assumed decisive value, a certified upper bound on DTM strictly below the minimum legal plies still required to reach the material excludes that route.
- At the winner's turn, an alternative that guarantees mate strictly sooner than a proven lower bound for a target-directed move excludes that move. At the defender's turn, an alternative with strictly greater certified mate distance than a target-directed move excludes that move. Apply comparisons to full states in the same model. Equality leaves the target-directed move available.
- The queen-only DTM and pawn-versus-queens WDL tables can remove routes crossing their stated source and turn. For the counter comparison, a capture frontier starts at `c=0`. Apply the decisive transfer condition to the relevant positions or regenerate the boundary with the counter. [Retained local barriers](result.md)

## Execution and acceptance

1. Close the historical side for the chosen material by saving a replayable legal history, its final value proof, and the exact rules used. For bare kings, the published history and the checked alternate mating continuation supply this evidence.
2. Attempt the shortest concrete global certificate first. For bare kings, certify a draw-preserving line of at most 31 plies. For a decisive candidate, use an entry with a proven rank inequality or local barrier and prove that all possible routes cross a covered entry.
3. Test the proposed exclusion against all remaining entry types and tied moves. Replay a surviving path in full states to locate the missing condition. If a global bound or cut stays unresolved, report the conjecture for that candidate as open and move to the next explicit candidate with a stronger coverage argument.
4. Attach the witness, proof, and any checker output for the first material with a universal exclusion. Report the opening hypothesis, membership, and exclusion separately for each rule variant. Identify whether the second conclusion follows by transfer or needs a separate certificate.

The prior focused runs remain available as checks of the [queen-only DTM boundary](../scripts/reproduce_queen_boundary.py) and [pawn-versus-queens WDL boundary](../scripts/reproduce_pawn_queen_boundary.py). They provide verified local inputs to the cut, with applicable conditions recorded in the [proofs](result.md).

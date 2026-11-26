#define STRICT_LIBRARY
#include "strict.cpp"

// Check a bounded mate certificate for every nonstalemate KRRvK board.
// Lower-layer winners are audited too, so a rook capture cannot escape the proof.
int main() {
    init();
    setup();
    load();
    loadD();

    for (int rooks = 1; rooks <= 2; ++rooks) {
        const int id = ids[R][rooks == 1 ? 0 : R][0];
        const auto& table = ts[id];
        long wins = 0;
        long bare_stalemates = 0;
        int max_rank = 0;

        for (U index = 0; index < static_cast<U>(table.sz); ++index) {
            const Pos position = dec(table, index);
            const int value = table.v[index];
            if (!valid(table, position)) {
                assert(value == INV);
                continue;
            }
            assert(value == 1 || value == 0 || value == DEAD);
            if (rooks == 1 && value != 1) continue;

            const D rank = ds[id][index];
            int num_moves = 0;
            int decreasing_moves = 0;
            moves(table, position, [&](Move move, Pos next) {
                ++num_moves;
                const auto [next_id, child_pos] = child(table, position, move, next);
                const U child_index = enc(ts[next_id], child_pos);
                if (ts[next_id].v[child_index] == 1 && ds[next_id][child_index] < rank) {
                    ++decreasing_moves;
                }
            });
            const bool in_check = att(table, position, position.s[position.turn],
                                      1 - position.turn, occ(table, position));
            if (value != 1) {
                assert(position.turn == 1 && num_moves == 0 && !in_check);
                ++bare_stalemates;
                continue;
            }

            assert(rank <= 32);
            if (rank == 0) {
                assert(position.turn == 1 && num_moves == 0 && in_check);
            } else {
                assert(num_moves > 0 && decreasing_moves > 0);
                if (position.turn == 1) assert(decreasing_moves == num_moves);
            }
            ++wins;
            max_rank = max(max_rank, static_cast<int>(rank));
        }
        if (rooks == 2) assert(bare_stalemates > 0);
        cout << table.name << ": " << wins << " bounded wins, max rank " << max_rank;
        if (rooks == 2) cout << ", " << bare_stalemates << " stalemates with bare king to move";
        cout << '\n';
    }
}

#!/usr/bin/env python3
"""Replay short historical terminal witnesses; this is not an optimality test."""

import json
from pathlib import Path

import chess


ROOT = Path(__file__).resolve().parents[1]
WITNESSES = ROOT / "data" / "historical_witnesses.json"
PIECES = (chess.PAWN, chess.KNIGHT, chess.BISHOP, chess.ROOK, chess.QUEEN)


def material(board: chess.Board, color: chess.Color) -> list[int]:
    return [len(board.pieces(piece, color)) for piece in PIECES]


def verify(record: dict) -> None:
    board = chess.Board()
    moves = record["san"].split()
    for ply, move in enumerate(moves):
        assert not (board.is_checkmate() or board.is_stalemate()), record["id"]
        if ply == len(moves) - 1 and "live_alternative" in record:
            alternate = board.copy(stack=False)
            for san in record["live_alternative"].split():
                assert alternate.halfmove_clock < 150, record["id"]
                alternate.push_san(san)
            # Every proper prefix can reach this mate, so none is dead.
            assert alternate.is_checkmate(), record["id"]
        board.push_san(move)
        assert board.halfmove_clock < 150, record["id"]
    assert len(board.move_stack) == record["plies"], record["id"]
    assert board.fen() == record["fen"], record["id"]
    assert material(board, chess.WHITE) == record["material"]["white"], record["id"]
    assert material(board, chess.BLACK) == record["material"]["black"], record["id"]
    outcome = record["terminal"]
    if outcome == "white_win":
        assert board.is_checkmate() and board.turn == chess.BLACK, record["id"]
    elif outcome == "black_win":
        assert board.is_checkmate() and board.turn == chess.WHITE, record["id"]
    elif outcome == "draw_stalemate":
        assert board.is_stalemate(), record["id"]
    else:
        raise ValueError(f"Unknown terminal outcome: {outcome}")


def main() -> None:
    records = json.loads(WITNESSES.read_text())
    for record in records:
        verify(record)
        print(f"PASS {record['id']}: {record['plies']} plies, {record['terminal']}")


if __name__ == "__main__":
    main()

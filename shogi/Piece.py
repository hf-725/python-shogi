# -*- coding: utf-8 -*-
from dataclasses import dataclass
from enum import Enum

from Consts import BLACK, PROM_PAWN, WHITE, PieceType, _Color

PIECE_SYMBOLS = ["", "p", "l", "n", "s", "g", "b", "r", "k", "+p", "+l", "+n", "+s", "+b", "+r"]
PIECE_JAPANESE_SYMBOLS = ["", "歩", "香", "桂", "銀", "金", "角", "飛", "玉", "と", "成香", "成桂", "成銀", "馬", "龍"]


@dataclass(frozen=True)
class _Piece:
    """
    A class which represents pieces.

    Attributes:
        piece_type (_Piece) : type of the piece.
        color (_Color) : which player has the piece.
    """

    piece_type: PieceType
    color: _Color

    def symbol(self):
        """
        Gets the symbol `p`, `l`, `n` etc.
        If color is BLACK, the symbol will be uppercase.
        """
        if self.color == _Color.BLACK:
            return self.piece_type.symbol.upper()
        else:
            return self.piece_type.symbol

    def japanese_symbol(self):
        """
        Returns the japanese symbol of the piece without direction
        (a symbol representing which player has the piece).
        """
        return self.piece_type.jp_symbol

    def japanese_symbol_with_direction(self):
        """
        Returns the japanese symbol of the piece with direction
        (a symbol representing which player has the piece).
        """
        if self.color == _Color.BLACK:
            prefix = " "
        else:
            prefix = "v"
        return f"{prefix}{self.piece_type.jp_symbol}"

    def is_promoted(self):
        return self.piece_type.symbol.startswith("+")

    def __repr__(self):
        return f"Piece.from_symbol('{self.symbol()}')"

    def __str__(self):
        return self.symbol()

    @classmethod
    def from_symbol(cls, symbol: str):
        """
        Create a piece instance from a piece symbol. The color is
        identified by whether the symbol is uppercase.
        Raises `ValueError` if the symbol is invalid.
        """

        if symbol.lower() == symbol:
            return cls(PieceType.from_value(symbol), _Color.WHITE)
        else:
            return cls(PieceType.from_value(symbol.lower()), _Color.BLACK)


class Piece(object):
    def __init__(self, piece_type: int | None, color: int | None):
        if piece_type is None:
            raise ValueError("Piece type must be set")
        if color is None:
            raise ValueError("Color must be set")
        self.piece_type = piece_type
        self.color = color

    def symbol(self):
        """
        Gets the symbol `p`, `l`, `n`, etc.
        """
        if self.color == BLACK:
            return PIECE_SYMBOLS[self.piece_type].upper()
        else:
            return PIECE_SYMBOLS[self.piece_type]

    def japanese_symbol(self):
        # no direction
        return PIECE_JAPANESE_SYMBOLS[self.piece_type]

    def japanese_symbol_with_direction(self):
        if self.color == BLACK:
            prefix = " "
        else:
            prefix = "v"
        return prefix + PIECE_JAPANESE_SYMBOLS[self.piece_type]

    def is_promoted(self):
        return self.piece_type >= PROM_PAWN

    def __hash__(self):
        return self.piece_type * (self.color + 1)

    def __repr__(self):
        return "Piece.from_symbol('{0}')".format(self.symbol())

    def __str__(self):
        return self.symbol()

    def __eq__(self, other: "Piece"):
        try:
            return self.piece_type == other.piece_type and self.color == other.color
        except AttributeError:
            return False

    def __ne__(self, other: "Piece"):
        return not self.__eq__(other)

    @classmethod
    def from_symbol(cls, symbol: str):
        """
        Creates a piece instance from a piece symbol.
        Raises `ValueError` if the symbol is invalid.
        """
        if symbol.lower() == symbol:
            return cls(PIECE_SYMBOLS.index(symbol), WHITE)
        else:
            return cls(PIECE_SYMBOLS.index(symbol.lower()), BLACK)

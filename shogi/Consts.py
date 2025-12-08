# -*- coding: utf-8 -*-
from dataclasses import dataclass
from enum import Enum, IntEnum

NUMBER_JAPANESE_NUMBER_SYMBOLS = ["０", "１", "２", "３", "４", "５", "６", "７", "８", "９"]
NUMBER_JAPANESE_KANJI_SYMBOLS = [
    "零",
    "一",
    "二",
    "三",
    "四",
    "五",
    "六",
    "七",
    "八",
    "九",
    "十",
    "十一",
    "十二",
    "十三",
    "十四",
    "十五",
    "十六",
    "十七",
    "十八",
]


class _Color(Enum):
    BLACK = 0  # 先手
    WHITE = 1  # 後手


class PieceType(Enum):
    NONE = ("", "", "")  # 駒がないことを表す仮想的なメンバ
    PAWN = ("歩", "p", "FU")
    LANCE = ("香", "l", "KY")
    KNIGHT = ("桂", "n", "KE")
    SILVER = ("銀", "s", "GI")
    GOLD = ("金", "g", "KI")
    BISHOP = ("角", "b", "KA")
    ROOK = ("飛", "r", "HI")
    KING = ("玉", "k", "OU")
    PROMOTED_PAWN = ("と", "+p", "TO")
    PROMOTED_LANCE = ("成香", "+l", "NY")
    PROMOTED_KNIGHT = ("成桂", "+n", "NK")
    PROMOTED_SILVER = ("成銀", "+s", "NG")
    PROMOTED_BISHOP = ("馬", "+b", "UM")
    PROMOTED_ROOK = ("龍", "+r", "RY")

    def __init__(self, jp_symbol: str, symbol: str, code: str):
        self.jp_symbol = jp_symbol
        self.symbol = symbol
        self.code = code

    @classmethod
    def from_value(cls, value: str):
        """
        returns PieceType object from any expression.
        """

        for member in cls:
            if value in [member.jp_symbol, member.symbol, member.code]:
                return member
        raise ValueError(f"{value} does not exist in PieceType.")


class File(IntEnum):
    """
    将棋盤の筋を表す。
    """

    ONE = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9


class Rank(IntEnum):
    """
    将棋盤の段を表す。
    """

    ONE = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9


@dataclass(frozen=True)
class Square:
    file: File
    rank: Rank

    def to_japanese(self):
        """
        Express squares in Japanese.
        e.g. (3, 5) -> "３五"
        """

        return NUMBER_JAPANESE_NUMBER_SYMBOLS[self.file] + NUMBER_JAPANESE_KANJI_SYMBOLS[self.rank]

    def to_usi(self):
        """
        Express squares in the USI style.
        e.g. (3, 5) -> "3e"
        """

        return str(self.file) + chr(ord("a") + self.rank - 1)

    @classmethod
    def from_japanese(cls, square_jp: str):
        """
        Get a Square instance from Japanese expression of the square.
        """
        file = File(NUMBER_JAPANESE_NUMBER_SYMBOLS.index(square_jp[0]))
        rank = Rank(NUMBER_JAPANESE_KANJI_SYMBOLS.index(square_jp[1]))
        return Square(file, rank)

    @classmethod
    def from_usi(cls, square_usi: str):
        """
        Get a Square instance from the USI expression of the square.
        """
        file = File(int(square_usi[0]))
        rank = Rank(ord(square_usi[1]) - ord("a") + 1)
        return Square(file, rank)


COLORS = [BLACK, WHITE] = range(2)

PIECE_TYPES_WITH_NONE = [
    NONE,
    PAWN,
    LANCE,
    KNIGHT,
    SILVER,
    GOLD,
    BISHOP,
    ROOK,
    KING,
    PROM_PAWN,
    PROM_LANCE,
    PROM_KNIGHT,
    PROM_SILVER,
    PROM_BISHOP,
    PROM_ROOK,
] = range(15)
PIECE_TYPES = [
    PAWN,
    LANCE,
    KNIGHT,
    SILVER,
    GOLD,
    BISHOP,
    ROOK,
    KING,
    PROM_PAWN,
    PROM_LANCE,
    PROM_KNIGHT,
    PROM_SILVER,
    PROM_BISHOP,
    PROM_ROOK,
]

import random

from core.piece import Piece
from core.tetromino_data import TETROMINOES


class TetrominoBag:

    def __init__(self):

        self.bag = []

        self.refill()

    def refill(self):
        """
        7개 블록 추가 후 섞기
        """

        pieces = list(
            TETROMINOES.keys()
        )

        random.shuffle(pieces)

        self.bag.extend(pieces)

    def get_next(self):
        """
        다음 블록 반환
        """

        if len(self.bag) <= 7:
            self.refill()

        piece_type = self.bag.pop(0)

        data = TETROMINOES[piece_type]

        return Piece(
            shape=data["shape"],
            color=data["color"],
            piece_type=piece_type
        )

    def peek(self, count=5):
        """
        다음 블록 미리보기
        """

        while len(self.bag) < count:
            self.refill()

        return self.bag[:count]

    def clear(self):

        self.bag.clear()

        self.refill()
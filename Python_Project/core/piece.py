import copy


class Piece:
    """
    현재 움직이는 테트로미노
    """

    def __init__(
        self,
        shape,
        color,
        piece_type
    ):
        self.shape = copy.deepcopy(shape)

        self.color = color

        self.type = piece_type

        self.x = 3
        self.y = 0

        self.rotation = 0

    def move(self, dx, dy):
        """
        블록 이동
        """

        self.x += dx
        self.y += dy

    def rotate_clockwise(self):
        """
        시계 방향 회전
        """

        self.shape = [
            list(row)
            for row in zip(*self.shape[::-1])
        ]

        self.rotation = (self.rotation + 1) % 4

    def rotate_counter_clockwise(self):
        """
        반시계 방향 회전
        """

        self.shape = [
            list(row)
            for row in zip(*self.shape)
        ][::-1]

        self.rotation = (self.rotation - 1) % 4

    def get_cells(self):
        """
        실제 점유 중인 셀 좌표 반환

        Returns:
            [(x, y), ...]
        """

        cells = []

        for row in range(len(self.shape)):
            for col in range(len(self.shape[row])):

                if self.shape[row][col]:

                    cells.append(
                        (
                            self.x + col,
                            self.y + row
                        )
                    )

        return cells

    def get_local_cells(self):
        """
        블록 내부 좌표 반환

        Returns:
            [(col,row), ...]
        """

        cells = []

        for row in range(len(self.shape)):
            for col in range(len(self.shape[row])):

                if self.shape[row][col]:
                    cells.append((col, row))

        return cells

    def copy(self):
        """
        블록 복사
        """

        new_piece = Piece(
            self.shape,
            self.color,
            self.type
        )

        new_piece.x = self.x
        new_piece.y = self.y
        new_piece.rotation = self.rotation

        return new_piece

    def set_position(self, x, y):
        """
        위치 설정
        """

        self.x = x
        self.y = y

    def reset_position(self):
        """
        스폰 위치로 이동
        """

        self.x = 3
        self.y = 0

    @property
    def width(self):
        return len(self.shape[0])

    @property
    def height(self):
        return len(self.shape)

    def __repr__(self):
        return (
            f"Piece("
            f"type={self.type}, "
            f"x={self.x}, "
            f"y={self.y}, "
            f"rotation={self.rotation}"
            f")"
        )
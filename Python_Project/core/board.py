from core.config import Config


class Board:
    """
    테트리스 게임 보드 관리
    """

    def __init__(self):
        self.width = Config.BOARD_WIDTH
        self.height = Config.BOARD_HEIGHT

        self.grid = [
            [None for _ in range(self.width)]
            for _ in range(self.height)
        ]

    def reset(self):
        """
        보드 초기화
        """

        self.grid = [
            [None for _ in range(self.width)]
            for _ in range(self.height)
        ]

    def is_inside(self, x, y):
        """
        좌표가 보드 안에 있는지 확인
        """

        return (
            0 <= x < self.width and
            0 <= y < self.height
        )

    def is_empty(self, x, y):
        """
        해당 칸이 비어있는지 확인
        """

        if not self.is_inside(x, y):
            return False

        return self.grid[y][x] is None

    def valid_position(self, piece):
        """
        현재 블록이 유효한 위치인지 확인
        """

        for row in range(len(piece.shape)):
            for col in range(len(piece.shape[row])):

                if not piece.shape[row][col]:
                    continue

                x = piece.x + col
                y = piece.y + row

                # 좌우 벽
                if x < 0 or x >= self.width:
                    return False

                # 바닥
                if y >= self.height:
                    return False

                # 위쪽 생성 영역은 허용
                if y < 0:
                    continue

                # 기존 블록과 충돌
                if self.grid[y][x] is not None:
                    return False

        return True

    def lock_piece(self, piece):
        """
        블록을 보드에 고정
        """

        for row in range(len(piece.shape)):
            for col in range(len(piece.shape[row])):

                if not piece.shape[row][col]:
                    continue

                x = piece.x + col
                y = piece.y + row

                if y < 0:
                    continue

                self.grid[y][x] = piece.color

    def clear_lines(self):
        """
        완성된 줄 제거

        Returns:
            제거된 줄 수
        """

        removed_lines = 0

        new_grid = []

        for row in self.grid:

            if None not in row:
                removed_lines += 1
            else:
                new_grid.append(row)

        while len(new_grid) < self.height:
            new_grid.insert(
                0,
                [None for _ in range(self.width)]
            )

        self.grid = new_grid

        return removed_lines

    def is_game_over(self):
        """
        게임 오버 여부 확인

        맨 위 줄에 블록이 있으면 종료
        """

        return any(
            cell is not None
            for cell in self.grid[0]
        )

    def get_cell(self, x, y):
        """
        특정 위치의 값 반환
        """

        if not self.is_inside(x, y):
            return None

        return self.grid[y][x]

    def set_cell(self, x, y, value):
        """
        특정 위치 값 설정
        """

        if self.is_inside(x, y):
            self.grid[y][x] = value

    def get_filled_cells(self):
        """
        렌더링용 블록 좌표 반환

        Returns:
            [(x, y, color), ...]
        """

        cells = []

        for y in range(self.height):
            for x in range(self.width):

                color = self.grid[y][x]

                if color is not None:
                    cells.append(
                        (x, y, color)
                    )

        return cells
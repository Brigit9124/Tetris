from core.config import Config


class ScoreManager:

    def __init__(self):
        self.reset()

    def reset(self):

        self.score = 0

        self.level = 1

        self.lines = 0

        self.combo = -1

        self.back_to_back = False

    def add_line_clear(self, cleared_lines):

        if cleared_lines == 0:
            self.combo = -1
            return

        self.combo += 1

        self.lines += cleared_lines

        match cleared_lines:

            case 1:
                points = Config.SINGLE_SCORE

            case 2:
                points = Config.DOUBLE_SCORE

            case 3:
                points = Config.TRIPLE_SCORE

            case 4:
                points = Config.TETRIS_SCORE

                if self.back_to_back:
                    points = int(points * 1.5)

                self.back_to_back = True

            case _:
                points = 0

        if cleared_lines < 4:
            self.back_to_back = False

        combo_bonus = max(0, self.combo) * 50

        self.score += (
            points * self.level
            + combo_bonus
        )

        self.update_level()

    def add_soft_drop(self, cells=1):

        self.score += (
            cells * Config.SOFT_DROP_SCORE
        )

    def add_hard_drop(self, cells):

        self.score += (
            cells * Config.HARD_DROP_SCORE
        )

    def update_level(self):

        self.level = (
            self.lines //
            Config.LINES_PER_LEVEL
        ) + 1

    def get_fall_delay(self):

        delay = (
            Config.INITIAL_FALL_DELAY
            - (self.level - 1) * 30
        )

        return max(100, delay)
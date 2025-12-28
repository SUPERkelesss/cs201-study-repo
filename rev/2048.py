import random
import os
from collections import defaultdict


class Game2048:
    def __init__(self, size=4):
        self.size = size
        self.grid = [[0] * size for _ in range(size)]
        self.score = 0
        self.moved = False
        self.game_over = False
        self.add_random_tile()
        self.add_random_tile()

    def add_random_tile(self):
        """在随机空白位置添加一个 2 或 4"""
        empty_cells = []
        for i in range(self.size):
            for j in range(self.size):
                if self.grid[i][j] == 0:
                    empty_cells.append((i, j))

        if empty_cells:
            i, j = random.choice(empty_cells)
            # 90% 概率为 2，10% 概率为 4
            self.grid[i][j] = 2 if random.random() < 0.9 else 4
            return True
        return False

    def display(self):
        """显示游戏界面"""
        os.system('cls' if os.name == 'nt' else 'clear')  # 清屏

        print("=" * 40)
        print("          2048 游戏")
        print("=" * 40)
        print(f"分数: {self.score}")
        print("使用方向键移动，输入 'q' 退出游戏")
        print("-" * 40)

        for i in range(self.size):
            print("+----" * self.size + "+")
            for j in range(self.size):
                cell = self.grid[i][j]
                if cell == 0:
                    print("|    ", end="")
                else:
                    print(f"|{cell:4}", end="")
            print("|")
        print("+----" * self.size + "+")

        if self.game_over:
            print("\n游戏结束！")
        print("\n")

    def move(self, direction):
        """移动格子
        方向: 0-上, 1-右, 2-下, 3-左
        """
        self.moved = False
        original_grid = [row[:] for row in self.grid]

        if direction == 0:  # 上
            self.move_up()
        elif direction == 1:  # 右
            self.move_right()
        elif direction == 2:  # 下
            self.move_down()
        elif direction == 3:  # 左
            self.move_left()

        # 检查是否有移动发生
        if self.grid != original_grid:
            self.moved = True
            self.add_random_tile()
            self.check_game_over()

        return self.moved

    def move_left(self):
        """向左移动"""
        for i in range(self.size):
            # 合并相邻的相同数字
            row = [cell for cell in self.grid[i] if cell != 0]
            merged_row = []
            skip = False

            for j in range(len(row)):
                if skip:
                    skip = False
                    continue

                if j + 1 < len(row) and row[j] == row[j + 1]:
                    merged_row.append(row[j] * 2)
                    self.score += row[j] * 2
                    skip = True
                else:
                    merged_row.append(row[j])

            # 填充0到末尾
            merged_row.extend([0] * (self.size - len(merged_row)))
            self.grid[i] = merged_row

    def move_right(self):
        """向右移动"""
        for i in range(self.size):
            # 合并相邻的相同数字
            row = [cell for cell in self.grid[i] if cell != 0]
            merged_row = []
            skip = False

            for j in range(len(row) - 1, -1, -1):
                if skip:
                    skip = False
                    continue

                if j - 1 >= 0 and row[j] == row[j - 1]:
                    merged_row.insert(0, row[j] * 2)
                    self.score += row[j] * 2
                    skip = True
                else:
                    merged_row.insert(0, row[j])

            # 填充0到开头
            merged_row = [0] * (self.size - len(merged_row)) + merged_row
            self.grid[i] = merged_row

    def move_up(self):
        """向上移动"""
        for j in range(self.size):
            # 获取列
            column = [self.grid[i][j] for i in range(self.size) if self.grid[i][j] != 0]
            merged_column = []
            skip = False

            for i in range(len(column)):
                if skip:
                    skip = False
                    continue

                if i + 1 < len(column) and column[i] == column[i + 1]:
                    merged_column.append(column[i] * 2)
                    self.score += column[i] * 2
                    skip = True
                else:
                    merged_column.append(column[i])

            # 填充0到末尾
            merged_column.extend([0] * (self.size - len(merged_column)))

            # 更新列
            for i in range(self.size):
                self.grid[i][j] = merged_column[i]

    def move_down(self):
        """向下移动"""
        for j in range(self.size):
            # 获取列
            column = [self.grid[i][j] for i in range(self.size) if self.grid[i][j] != 0]
            merged_column = []
            skip = False

            for i in range(len(column) - 1, -1, -1):
                if skip:
                    skip = False
                    continue

                if i - 1 >= 0 and column[i] == column[i - 1]:
                    merged_column.insert(0, column[i] * 2)
                    self.score += column[i] * 2
                    skip = True
                else:
                    merged_column.insert(0, column[i])

            # 填充0到开头
            merged_column = [0] * (self.size - len(merged_column)) + merged_column

            # 更新列
            for i in range(self.size):
                self.grid[i][j] = merged_column[i]

    def check_game_over(self):
        """检查游戏是否结束"""
        # 检查是否有空单元格
        for i in range(self.size):
            for j in range(self.size):
                if self.grid[i][j] == 0:
                    return False

        # 检查是否有可以合并的相邻单元格
        for i in range(self.size):
            for j in range(self.size):
                current = self.grid[i][j]
                # 检查右侧
                if j + 1 < self.size and current == self.grid[i][j + 1]:
                    return False
                # 检查下方
                if i + 1 < self.size and current == self.grid[i + 1][j]:
                    return False

        self.game_over = True
        return True

    def get_max_tile(self):
        """获取最大方块的值"""
        return max(max(row) for row in self.grid)


def get_key_input():
    """获取键盘输入"""
    try:
        # Windows 下获取方向键输入
        import msvcrt
        key = msvcrt.getch()

        # 方向键是特殊字符，需要进一步处理
        if key == b'\xe0':
            key = msvcrt.getch()
            if key == b'H':  # 上箭头
                return 'up'
            elif key == b'P':  # 下箭头
                return 'down'
            elif key == b'K':  # 左箭头
                return 'left'
            elif key == b'M':  # 右箭头
                return 'right'
        elif key == b'q' or key == b'Q':
            return 'quit'
        elif key == b'r' or key == b'R':
            return 'restart'
    except ImportError:
        # 非Windows系统或msvcrt不可用
        pass

    # 如果无法使用msvcrt，则使用标准输入
    try:
        key = input("输入方向 (w=上, s=下, a=左, d=右, q=退出, r=重新开始): ").strip().lower()
        if key == 'w':
            return 'up'
        elif key == 's':
            return 'down'
        elif key == 'a':
            return 'left'
        elif key == 'd':
            return 'right'
        elif key == 'q':
            return 'quit'
        elif key == 'r':
            return 'restart'
    except (EOFError, KeyboardInterrupt):
        return 'quit'

    return None


def main():
    """主游戏循环"""
    game = Game2048()

    print("欢迎来到终端版 2048 游戏!")
    print("使用方向键移动方块，相同数字的方块会合并。")
    print("目标：创建 2048 方块！")
    print("按 'r' 重新开始，按 'q' 退出游戏")
    input("按 Enter 键开始游戏...")

    while True:
        game.display()

        if game.game_over:
            print(f"游戏结束！最终分数: {game.score}")
            print(f"最大方块: {game.get_max_tile()}")

            choice = input("重新开始？(y/n): ").strip().lower()
            if choice == 'y':
                game = Game2048()
                continue
            else:
                break

        # 获取输入
        direction_input = get_key_input()

        if direction_input == 'quit':
            print(f"游戏结束！最终分数: {game.score}")
            print(f"最大方块: {game.get_max_tile()}")
            break
        elif direction_input == 'restart':
            game = Game2048()
            continue
        elif direction_input in ['up', 'down', 'left', 'right']:
            direction_map = {'up': 0, 'right': 1, 'down': 2, 'left': 3}
            direction = direction_map[direction_input]
            game.move(direction)
        else:
            print("无效输入，请使用方向键或 w/a/s/d 移动")


if __name__ == "__main__":
    main()
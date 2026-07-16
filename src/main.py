import sys
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy

# sys.setrecursionlimit(99000)


class Leaf:
    def __init__(self) -> None:
        self.parent = None
        self.children = []
        self.leaf_score = None
        pass

    def add_parent(self, parent):
        self.parent = parent

    def add_child(self, child):
        self.children.append(child)
        child.add_parent(self)
        pass


class Tree:
    def __init__(self, root) -> None:
        self.root = root
        pass

    def __len__(self):
        return self._count_leafs(self.root)

    def _count_leafs(self, leaf):
        sum = 1
        for child in leaf.children:
            sum += self._count_leafs(child)
        # print(sum)
        return sum

    def score_leaves(self, leaf=None):
        if leaf is None:
            leaf = self.root

        score = 0
        for child in leaf.children:
            score += self.score_leaves(child)
            score += child.leaf_score
        score += leaf.score() if leaf.score() is not None else 0
        leaf.leaf_score = score
        return score


class BoardState(Leaf):
    def __init__(self, state: list[list], turn) -> None:
        super().__init__()
        if len(state) != 3 or len(state[0]) != 3:
            raise ValueError("state wrong dimensions")
        self.board = state
        self.turn = turn
        pass

    def score(self):
        winner = None

        for row in self.board:
            if row[0] == row[1] == row[2] != 0:
                winner = row[0]
                break

        if not winner:
            for col in range(3):
                if self.board[0][col] == self.board[1][col] == self.board[2][col] != 0:
                    winner = self.board[0][col]
                    break

        if not winner:
            if self.board[0][0] == self.board[1][1] == self.board[2][2] != 0:
                winner = self.board[0][0]
            elif self.board[0][2] == self.board[1][1] == self.board[2][0] != 0:
                winner = self.board[0][2]

        if winner == 1:
            return 1
        if winner == 2:
            return -1

        for row in self.board:
            if 0 in row:
                return None

        return 0

    def __str__(self) -> str:
        return f"""{self.board[0][0]}|{self.board[1][0]}|{self.board[2][0]}
-|-|-
{self.board[0][1]}|{self.board[1][1]}|{self.board[2][1]}
-|-|-
{self.board[0][2]}|{self.board[1][2]}|{self.board[2][2]}"""


def build_tree(board: BoardState):
    if board.score() is not None:
        return
    for x, row in enumerate(board.board):
        for y, value in enumerate(row):
            if value != 0:
                continue

            new_board = deepcopy(board.board)
            new_board[x][y] = 1 if (board.turn + 1) % 2 == 1 else 2
            new_state = BoardState(new_board, board.turn + 1)
            board.add_child(new_state)
            build_tree(new_state)

            pass
    return


def print_first(leaf):
    print(leaf.children[0], "\n")
    print_first(leaf.children[0])
    pass


def main():
    root = BoardState(
        [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0],
        ],
        0,
    )

    tree = Tree(root)
    build_tree(root)
    print("Tree Built")

    tree.score_leaves()

    current_state = root
    print(root.turn)
    print("Root Leaf Score:", root.leaf_score)
    print(root.children[0].turn)

    return
    while True:
        print(current_state, "\n")
        # print(current_state.turn % 2)
        if current_state.turn % 2 == 1:
            best_child = None
            for child in current_state.children:
                if best_child is None or best_child.leaf_score > child.leaf_score:
                    best_child = child
            current_state = best_child
        else:
            x, y = [int(v) for v in input("Enter x,y: ").split(" ")]
            new_board = deepcopy(current_state.board)
            new_board[x][y] = 1
            for child in current_state.children:
                if child.board == new_board:
                    current_state = child
                    break

        pass
    pass


main()

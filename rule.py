class Rule:
    def __init__(self):
        pass

    def is_square_attacked(self, target_row, target_col, attacker_color, grid):
        for r in range(8):
            for c in range(8):
                piece = grid[r][c]

                if piece and piece.color == attacker_color:
                    if piece.name == "Pawn":
                        direction = 1 if attacker_color == "black" else -1
                        if target_row == r + direction and abs(target_col - c) == 1:
                            return True
                        continue

                    if piece.is_valid_move(
                        start=(r, c), destination=(target_row, target_col), grid=grid
                    ):
                        return True
        return False

    def is_in_check(self, color, grid):
        enemy_color = "white" if color == "black" else "black"

        for r in range(8):
            for c in range(8):
                piece = grid[r][c]
                if piece and piece.name == "King" and piece.color == color:
                    return self.is_square_attacked(r, c, enemy_color, grid)
        return False

    def is_move_safe(self, start, destination, color, grid):
        start_r, start_c = start
        dest_r, dest_c = destination

        moving_piece = grid[start_r][start_c]
        target_square = grid[dest_r][dest_c]

        grid[dest_r][dest_c] = moving_piece
        grid[start_r][start_c] = None

        king_safe = not self.is_in_check(color, grid)

        grid[start_r][start_c] = moving_piece
        grid[dest_r][dest_c] = target_square

        return king_safe

    def has_legal_moves(self, color, grid):
        for r in range(8):
            for c in range(8):
                piece = grid[r][c]

                if piece and piece.color == color:
                    for dest_r in range(8):
                        for dest_c in range(8):
                            if piece.is_valid_move(
                                start=(r, c), destination=(dest_r, dest_c), grid=grid
                            ):
                                if self.is_move_safe(
                                    (r, c), (dest_r, dest_c), color, grid
                                ):
                                    return True
        return False

from piece import Pawn, Rook, Knight, Bishop, Queen, King


class Board:
    def __init__(self):
        self.grid = [[None] * 8 for _ in range(8)]

    def set_up_board(self):
        back_row_classes = [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook]

        for col in range(8):
            piece_class = back_row_classes[col]
            # Back rows
            self.grid[0][col] = piece_class("black")
            self.grid[7][col] = piece_class("white")

            # Pawns
            self.grid[1][col] = Pawn("black")
            self.grid[6][col] = Pawn("white")

    def print_board(self):

        UNICODE_MAP = {  # noqa: F841
            ("white", "Pawn"): "♙",
            ("white", "Knight"): "♘",
            ("white", "Bishop"): "♗",
            ("white", "Rook"): "♖",
            ("white", "Queen"): "♕",
            ("white", "King"): "♔",
            ("black", "Pawn"): "♟",
            ("black", "Knight"): "♞",
            ("black", "Bishop"): "♝",
            ("black", "Rook"): "♜",
            ("black", "Queen"): "♛",
            ("black", "King"): "♚",
        }

        ASCII_MAP = {  # noqa: F841
            ("white", "Pawn"): "P",
            ("white", "Knight"): "N",
            ("white", "Bishop"): "B",
            ("white", "Rook"): "R",
            ("white", "Queen"): "Q",
            ("white", "King"): "K",
            ("black", "Pawn"): "p",
            ("black", "Knight"): "n",
            ("black", "Bishop"): "b",
            ("black", "Rook"): "r",
            ("black", "Queen"): "q",
            ("black", "King"): "k",
        }

        symbol_map = UNICODE_MAP

        # ─ ┌ ┐ │ ├ ┤ ┬ ┴ ┼ └ ┘"
        print("┌────┬────┬────┬────┬────┬────┬────┬────┐")
        for i in range(8):
            line = ""
            for j in range(8):
                piece = self.grid[i][j]
                if piece is not None:
                    symbol = symbol_map.get((piece.color, piece.name), "?")
                    id = f"{symbol} "
                else:
                    id = "  "

                line += f"│ {id} "
            print(f"{line}│")
            if i < 7:
                print("├────┼────┼────┼────┼────┼────┼────┼────┤")
        print("└────┴────┴────┴────┴────┴────┴────┴────┘")

    def move_piece(self, move, current_player):
        piece = move[0]
        extra = None
        dest_row = 8 - int(move[-1])
        dest_col = ord(move[-2]) - 96 - 1
        start_row = None
        start_col = None
        start_square = None

        if len(move) == 4:
            extra = move[1]
            if extra.isalpha() and extra != "x":
                start_col = ord(extra) - 96 - 1
            elif extra.isdigit():
                start_row = int(extra)

        elif len(move) == 5:
            start_row = int(move[2]) - 1
            start_col = ord(move[1]) - 96 - 1

        piece_map = {
            "K": "King",
            "Q": "Queen",
            "R": "Rook",
            "B": "Bishop",
            "N": "Knight",
        }

        if piece.isupper() and piece in piece_map:
            piece = piece_map[piece]
        else:
            piece = "Pawn"
        print(piece, dest_row, dest_col)

        for r in range(8):
            for c in range(8):
                pos_piece = self.grid[r][c]

                if (
                    pos_piece
                    and pos_piece.name == piece
                    and pos_piece.color == current_player
                ):
                    if start_col and c != start_col:
                        continue

                    if start_row and r != start_row:
                        continue

                    if pos_piece.is_valid_move(
                        start=(r, c), destination=(dest_row, dest_col), grid=self.grid
                    ):
                        if not self.is_move_safe((r,c),(dest_row,dest_col),current_player):
                            print("Illegal move leaves king in check")
                        start_square = (r, c)
                        break

            if start_square:
                break

        if start_square:
            start_row, start_col = start_square
            mov_piece = self.grid[start_row][start_col]

            self.grid[start_row][start_col] = None
            self.grid[dest_row][dest_col] = mov_piece
            mov_piece.has_moved = True

            return True
        else:
            print("invalid")
            return False
        
    def castling(self, side, color):
        row = 7 if color == "white" else 0

        king = self.grid[row][4]

        if side == "king":
            rook = self.grid[row][7]
            if self.can_castle(row, 4, 7, side):
                king.has_moved = True
                self.grid[row][6] = king
                self.grid[row][4] = None


                rook.has_moved = True
                self.grid[row][5] = rook
                self.grid[row][7] = None

                return True
            
        elif side =="queen":
            rook = self.grid[row][0]
            if self.can_castle(row, 4, 0, side):
                king.has_moved = True
                self.grid[row][2] = king
                self.grid[row][4] = None


                rook.has_moved = True
                self.grid[row][3] = rook
                self.grid[row][0] = None

                return True
        
        print("Can't castle")
        return False

    def can_castle(self, row, king_col, rook_col, side):
        king = self.grid[row][king_col]
        rook = self.grid[row][rook_col]

        if not king or king.has_moved:
            return False
        if not rook or rook.has_moved:
            return False
        
        step = 1 if rook_col > king_col else -1
        for col in range(king_col+step, rook_col, step):
            if self.grid[row][col] is not None:
                return False
        
        return True
    
    def is_square_attacked(self, target_row, target_col, attacker_color):
        for r in range(8):
            for c in range(8):
                piece = self.grid[r][c]

                if piece and piece.color == attacker_color:

                    if piece.name == "Pawn":
                        direction = 1 if attacker_color == "black" else -1
                        if target_row == r + direction and abs(target_col-c) == 1:
                            return True
                        continue
                    
                    if piece.is_valid_move(start=(r,c), destination=(target_row,target_col),grid=self.grid):
                        return True
        return False
    
    def is_in_check(self,color):
        enemy_color = "white" if color == "black" else "black"

        for r in range(8):
            for c in range(8):
                piece = self.grid[r][c]
                if piece and piece.name == "King" and piece.color == color:
                    return self.is_square_attacked(r,c,enemy_color)
        return False
    
    def is_move_safe(self, start, destination, color):
        start_r, start_c = start
        dest_r, dest_c = destination

        moving_piece = self.grid[start_r][start_c]
        target_square = self.grid[dest_r][dest_c]

        self.grid[dest_r][dest_c] = moving_piece
        self.grid[start_r][start_c] = None

        king_safe = not self.is_in_check(color)

        self.grid[start_r][start_c] = moving_piece
        self.grid[dest_r][dest_c] = target_square

        return king_safe
    
    def has_legal_moves(self, color):
        for r in range(8):
            for c in range(8):
                piece = self.grid[r][c]

                if piece and piece.color == color:
                    for dest_r in range(8):
                        for dest_c in range(8):
                            if piece.is_valid_move(start=(r,c), destination=(dest_r, dest_c), grid=self.grid):
                                if self.is_move_safe((r,c),(dest_r,dest_c),color):
                                    return True
        return False

    def serialize_grid(self):
        serialized_grid = []

        for r in range(8):
            row_data = []
            for c in range(8):
                piece = self.grid[r][c]

                if piece is None:
                    row_data.append(None)
                else:
                    row_data.append(
                        {
                            "type": type(piece).__name__,
                            "color": piece.color,
                            "has_moved": piece.has_moved
                        }
                    )
            serialized_grid.append(row_data)

        return serialized_grid

    def deserialize_grid(self, serialized_grid):
        class_map = {
            "Pawn": Pawn,
            "Knight": Knight,
            "Bishop": Bishop,
            "Rook": Rook,
            "Queen": Queen,
            "King": King,
        }

        self.grid = [[None for _ in range(8)] for _ in range(8)]

        for r in range(8):
            for c in range(8):
                piece_data = serialized_grid[r][c]

                if piece_data is not None:
                    piece_type = piece_data["type"]
                    piece_color = piece_data["color"]
                    piece_has_moved = piece_data["has_moved"]

                    piece_class = class_map[piece_type]
                    self.grid[r][c] = piece_class(color=piece_color, has_moved=piece_has_moved)


"""
[row][col]

_________________________________
| R | N | B | Q | K | B | N | R |

Bc8f5
Bishop on c8 -> f5

Bcf5
Bishop in col c -> f5

B8f5
Bishop on row 8 -> f5
"""

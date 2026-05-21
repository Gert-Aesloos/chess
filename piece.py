class Piece:
    def __init__(self, color, has_moved=False):
        self.color = color
        self.has_moved = has_moved
    def is_valid_move(self, start, destination, grid):
        raise NotImplementedError("each piece needs own move logic")

class Pawn(Piece):
    def __init__(self, color, has_moved=False):
        super().__init__(color, has_moved)
        self.name = "Pawn"
    
    def is_valid_move(self, start, destination, grid):
        start_row, start_col = start
        dest_row, dest_col = destination

        row_diff = dest_row - start_row
        col_diff = abs(start_col - dest_col)
        dest_piece = grid[dest_row][dest_col]

        if self.color == "white":
            direction = -1
            starting_row = 6
        else:
            direction = 1
            starting_row = 1

        if col_diff == 0:
            if dest_piece is not None:
                return False
            
            if row_diff == direction:
                return True
            
            if start_row == starting_row and row_diff == 2 * direction:
                if grid[start_row+direction][start_col] is None:
                    return True
        
        elif col_diff == 1 and row_diff == direction:
            if dest_piece and dest_piece.color != self.color:
                return True
        
        return False

    

class Rook(Piece):
    def __init__(self, color, has_moved=False):
        super().__init__(color, has_moved)
        self.name = "Rook"
    
    def is_valid_move(self, start, destination, grid):
        start_row, start_col = start
        dest_row, dest_col = destination

        if start_row != dest_row and start_col != dest_col:
            return False
        
        row_step = (dest_row > start_row) - (dest_row < start_row)
        col_step = (dest_col > start_col) - (dest_col < start_col)

        current_row = start_row + row_step
        current_col = start_col + col_step

        while (current_row, current_col) != (dest_row, dest_col):
            if grid[current_row][current_col] is not None:
                return False
            current_row += row_step
            current_col += col_step
        
        dest_piece = grid[dest_row][dest_col]
        if dest_piece and dest_piece.color == self.color:
            return False
        
        return True



class Knight(Piece):
    def __init__(self, color, has_moved=False):
        super().__init__(color, has_moved)
        self.name = "Knight"
    
    def is_valid_move(self, start, destination, grid):
        start_row, start_col = start
        dest_row, dest_col = destination

        row_diff = abs(start_row - dest_row)
        col_diff = abs(start_col - dest_col)

        if row_diff * col_diff != 2:
            return False
        
        dest_piece = grid[dest_row][dest_col]
        if dest_piece and dest_piece.color == self.color:
            return False
        
        return True


class Bishop(Piece):
    def __init__(self, color, has_moved=False):
        super().__init__(color, has_moved)
        self.name = "Bishop"
    
    def is_valid_move(self, start, destination, grid):
        start_row, start_col = start
        dest_row, dest_col = destination

        if abs(start_row - dest_row) != abs(start_col - dest_col):
            return False
        
        row_step = 1 if dest_row > start_row else -1
        col_step = 1 if dest_col > start_col else -1

        current_row = start_row + row_step
        current_col = start_col + col_step

        while (current_row, current_col) != (dest_row, dest_col):
            if grid[current_row][current_col] is not None:
                return False
            current_row += row_step
            current_col += col_step
        
        dest_piece = grid[dest_row][dest_col]
        if dest_piece and dest_piece.color == self.color:
            return False
        
        return True
    

class Queen(Piece):
    def __init__(self, color, has_moved=False):
        super().__init__(color, has_moved)
        self.name = "Queen"
    
    def is_valid_move(self, start, destination, grid):
        dummy_rook = Rook(self.color)
        dummy_bishop = Bishop(self.color)

        is_straight = dummy_rook.is_valid_move(start,destination,grid)
        is_diagonal = dummy_bishop.is_valid_move(start,destination,grid)

        return is_straight or is_diagonal

class King(Piece):
    def __init__(self, color, has_moved=False):
        super().__init__(color, has_moved)
        self.name = "King"
    
    def is_valid_move(self, start, destination, grid):
        start_row, start_col = start
        dest_row, dest_col = destination

        row_diff = abs(start_row - dest_row)
        col_diff = abs(start_col - dest_col)

        if (row_diff == 0 and col_diff == 0) or row_diff > 1 or col_diff > 1:
            return False

        dest_piece = grid[dest_row][dest_col]

        if dest_piece and dest_piece.color == self.color:
            return False
        
        return True
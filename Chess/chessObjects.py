"""
Chess Board -->

                "white"
    ♖  ♘  ♗  ♕  ♔  ♗  ♘  ♖
    ♙  ♙  ♙  ♙  ♙  ♙  ♙  ♙
    |                           |
    |                           |
    |                           |
    |                           |
    ♟  ♟  ♟  ♟  ♟  ♟  ♟  ♟
    ♜  ♞  ♝  ♛  ♚  ♝  ♞  ♜
                "black"

"""


class Piece:
    def __init__(self, color, isMoved=False):
        """
            color --> The color of the piece; either 'black' or 'white'
            isMoved --> either True (if piece is already moved) or False
        """
        self.color = color
        self.isMoved = isMoved
        self.type = None        # Will be set by the child class



    def getPossibleMoves(self, position, board):
        """
            Position --> The current position of the piece in the board; Format -> Tuple: (row, col)
            Board --> The board in which the game is played; The variable containing the board object instance (for getting the position of other pieces in board)
        """
        # To be implemented by the child classes
        raise NotImplementedError
    


    def getCastleMoves(self, position, board, PD):
        """
            Position --> The current position of the piece in the board; Format -> Tuple: (row, col)
            Board --> The board in which the game is played; The variable containing the board object instance (for getting the position of other pieces in board)
        """
        # To be implemented by the child classes
        raise NotImplementedError




#___________________________________________________________________________________________________________________________________________________________________________


"""
White Pawn -->

                "white"
    *   *   *   *   *   *   *   *
    *   *   *   ♙  *   *   *   *
    *   *   4   1   3   *   *   *
    *   *   *   2   *   *   *   *
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
                "black"

    1 -> If position is free (of any color piece)
    2 -> If the pawn has not moved "and" the position is free (of any color piece)
    3, 4 -> If the position contains a piece of opposite color (black)


Black Pawn -->

                "white"
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
    *   *   *   *   2   *   *   *
    *   *   *   4   1   3   *   *
    *   *   *   *   ♟  *   *   *
    *   *   *   *   *   *   *   *
                "black"
    
    1 -> If position is free (of any color piece)
    2 -> If the pawn has not moved "and" the position is free (of any color piece)
    3, 4 -> If the position contains a piece of opposite color (white)
"""

class Pawn(Piece):
    def __init__(self, color, isMoved=False):
        super().__init__(color, isMoved)   # call base class init
        self.type = "pawn"

    
    # Return value should be like ['forward', 'double forward', 'right diagonal', 'left diagonal']
    # if one of this is not possible, that corresponding value should be None
    def getPossibleMoves(self, position, board):
        pos = [None, None, None, None]
        row, col = position[0], position[1]

        if (self.color == 'white'):
            if (isFree(board, (row+1, col))):
                pos[0] = (1, 0)
            if ((not self.isMoved) and (isFree(board, (row+1, col))) and (isFree(board, (row+2, col)))):
                pos[1] = (2, 0)
            if (isOpponentAt(board, (row+1, col+1), self.color)):
                pos[2] = (1, 1)
            if (isOpponentAt(board, (row+1, col-1), self.color)):
                pos[3] = (1, -1)
        
        elif (self.color == 'black'):
            if (isFree(board, (row-1, col))):
                pos[0] = (-1, 0)
            if ((not self.isMoved) and (isFree(board, (row-1, col))) and (isFree(board, (row-2, col)))):
                pos[1] = (-2, 0)
            if (isOpponentAt(board, (row-1, col-1), self.color)):
                pos[3] = (-1, -1)
            if (isOpponentAt(board, (row-1, col+1), self.color)):
                pos[2] = (-1, 1)
        
        moves = [None, None, None, None]
        i = 0
        for offset in pos:
            if (offset is not None):
                if ((row + offset[0] >= 0 and row + offset[0] <= 7) and (col + offset[1] >= 0 and col + offset[1] <= 7)):
                    move = (row + offset[0], col + offset[1])
                    moves[i] = move
            i += 1
        
        return moves
    


    def getCastleMoves(self, position, board, PD):
        return []






#___________________________________________________________________________________________________________________________________________________________________________

"""
White Rook -->

                "white"
    *   *   *   #   *   *   *   *
    *   *   *   #   *   *   *   *
    *   *   *   #   *   *   *   *
    #   #   #   ♖  #   #   #   #
    *   *   *   #   *   *   *   *
    *   *   *   #   *   *   *   *
    *   *   *   #   *   *   *   *
    *   *   *   #   *   *   *   *
                "black"

    can move if, 
    If position is free (of any color piece)
    If the position contains a piece of opposite color (black) and stops there


Black Rook -->

                "white"
    *   *   *   #   *   *   *   *
    *   *   *   #   *   *   *   *
    *   *   *   #   *   *   *   *
    #   #   #   ♜  #   #   #   #
    *   *   *   #   *   *   *   *
    *   *   *   #   *   *   *   *
    *   *   *   #   *   *   *   *
    *   *   *   #   *   *   *   *
                "black"
    
    can move if, 
    If position is free (of any color piece)
    If the position contains a piece of opposite color (white) and stops there
"""

class Rook(Piece):
    def __init__(self, color, isMoved=False):
        super().__init__(color, isMoved)   # call base class init
        self.type = "rook"


    def getPossibleMoves(self, position, board):
        pos = []
        row, col = position[0], position[1]

        for i in range(1, 8):
            if ((row + i > 7) or (isAllyAt(board, (row + i, col), self.color))):
                break
            pos.append((i, 0))
            if (isOpponentAt(board, (row + i, col), self.color)):
                break

        for i in range(1, 8):
            if ((row - i < 0) or (isAllyAt(board, (row - i, col), self.color))):
                break
            pos.append(((-1)*i, 0))
            if (isOpponentAt(board, (row - i, col), self.color)):
                break

        for i in range(1, 8):
            if ((col + i > 7) or (isAllyAt(board, (row, col + i), self.color))):
                break
            pos.append((0, i))
            if (isOpponentAt(board, (row, col + i), self.color)):
                break

        for i in range(1, 8):
            if ((col - i < 0) or (isAllyAt(board, (row, col - i), self.color))):
                break
            pos.append((0, (-1)*i))
            if (isOpponentAt(board, (row, col - i), self.color)):
                break
        
        moves = []
        for offset in pos:
            if ((row + offset[0] >= 0 and row + offset[0] <= 7) and (col + offset[1] >= 0 and col + offset[1] <= 7)):
                move = (row + offset[0], col + offset[1])
                moves.append(move)
        
        return moves
    


    def getCastleMoves(self, position, board, PD):
        return []





#___________________________________________________________________________________________________________________________________________________________________________
"""
White Knight -->

                "white"
    *   *   #   *   #   *   *   *
    *   #   *   *   *   #   *   *
    *   *   *   ♘  *   *   *   *
    *   #   *   *   *   #   *   *
    *   *   #   *   #   *   *   *
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
                "black"

    can move if, 
    If position is free (of any color piece)
    If the position contains a piece of opposite color (black) and stops there


Black Knight -->

                "white"
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
    *   *   *   #   *   #   *   *
    *   *   #   *   *   *   #   *
    *   *   *   *   ♞  *   *   *
    *   *   #   *   *   *   #   *
    *   *   *   #   *   #   *   *
                "black"
    
    can move if, 
    If position is free (of any color piece)
    If the position contains a piece of opposite color (white) and stops there
"""

class Knight(Piece):
    def __init__(self, color, isMoved=False):
        super().__init__(color, isMoved)   # call base class init
        self.type = "knight"


    def getPossibleMoves(self, position, board):
        pos = [(-1, -2), (-2, -1), (-2, 1), (-1, 2), (1, -2), (2, -1), (2, 1), (1, 2)]
        row, col = position[0], position[1]

        moves = []
        for offset in pos:
            move = (row + offset[0], col + offset[1])
            if (((isOpponentAt(board, move, self.color)) or (not isAllyAt(board, move, self.color))) and ((move[0] <= 7) and (move[0] >= 0)) and ((move[1] <= 7) and (move[1] >= 0))):
                moves.append(move)
        
        return moves



    def getCastleMoves(self, position, board, PD):
        return []






#___________________________________________________________________________________________________________________________________________________________________________
"""
White Bishop -->

                "white"
    #   *   *   *   *   *   #   *
    *   #   *   *   *   #   *   *
    *   *   #   *   #   *   *   *
    *   *   *   ♗  *   *   *   *
    *   *   #   *   #   *   *   *
    *   #   *   *   *   #   *   *
    #   *   *   *   *   *   #   *
    *   *   *   *   *   *   *   #
                "black"

    can move if, 
    If position is free (of any color piece)
    If the position contains a piece of opposite color (black) and stops there


Black Bishop -->

                "white"
    #   *   *   *   *   *   #   *
    *   #   *   *   *   #   *   *
    *   *   #   *   #   *   *   *
    *   *   *   ♝  *   *   *   *
    *   *   #   *   #   *   *   *
    *   #   *   *   *   #   *   *
    #   *   *   *   *   *   #   *
    *   *   *   *   *   *   *   #
                "black"
    
    can move if, 
    If position is free (of any color piece)
    If the position contains a piece of opposite color (white) and stops there
"""

class Bishop(Piece):
    def __init__(self, color, isMoved=False):
        super().__init__(color, isMoved)   # call base class init
        self.type = "bishop"


    def getPossibleMoves(self, position, board):
        pos = []
        row, col = position[0], position[1]

        for i in range(1, 8):
            if (((row + i > 7) or (col + i > 7)) or (isAllyAt(board, (row + i, col + i), self.color))):
                break
            pos.append((i, i))
            if (isOpponentAt(board, (row + i, col + i), self.color)):
                break

        for i in range(1, 8):
            if (((row + i > 7) or (col - i < 0)) or (isAllyAt(board, (row + i, col - i), self.color))):
                break
            pos.append((i, (-1)*i))
            if (isOpponentAt(board, (row + i, col - i), self.color)):
                break

        for i in range(1, 8):
            if (((row - i < 0) or (col + i > 7)) or (isAllyAt(board, (row - i, col + i), self.color))):
                break
            pos.append(((-1)*i, i))
            if (isOpponentAt(board, (row - i, col + i), self.color)):
                break

        for i in range(1, 8):
            if (((row - i < 0) or (col - i < 0)) or (isAllyAt(board, (row - i, col - i), self.color))):
                break
            pos.append(((-1)*i, (-1)*i))
            if (isOpponentAt(board, (row - i, col - i), self.color)):
                break
        
        moves = []
        for offset in pos:
            if ((row + offset[0] >= 0 and row + offset[0] <= 7) and (col + offset[1] >= 0 and col + offset[1] <= 7)):
                move = (row + offset[0], col + offset[1])
                moves.append(move)
        
        return moves



    def getCastleMoves(self, position, board, PD):
        return []






#___________________________________________________________________________________________________________________________________________________________________________
"""
White Queen -->

                "white"
    #   *   *   #   *   *   #   *
    *   #   *   #   *   #   *   *
    *   *   #   #   #   *   *   *
    #   #   #   ♕  #   #   #   #
    *   *   #   #   #   *   *   *
    *   #   *   #   *   #   *   *
    #   *   *   #   *   *   #   *
    *   *   *   #   *   *   *   # 
                "black"

    can move if, 
    If position is free (of any color piece)
    If the position contains a piece of opposite color (black) and stops there


Black Queen -->

                "white"
    #   *   *   #   *   *   #   *
    *   #   *   #   *   #   *   *
    *   *   #   #   #   *   *   *
    #   #   #   ♛  #   #   #   #
    *   *   #   #   #   *   *   *
    *   #   *   #   *   #   *   *
    #   *   *   #   *   *   #   *
    *   *   *   #   *   *   *   # 
                "black"
    
    can move if, 
    If position is free (of any color piece)
    If the position contains a piece of opposite color (white) and stops there
"""

class Queen(Piece):
    def __init__(self, color, isMoved=False):
        super().__init__(color, isMoved)   # call base class init
        self.type = "queen"


    def getPossibleMoves(self, position, board):
        pos = []
        row, col = position[0], position[1]

        for i in range(1, 8):
            if (((row + i > 7) or (col + i > 7)) or (isAllyAt(board, (row + i, col + i), self.color))):
                break
            pos.append((i, i))
            if (isOpponentAt(board, (row + i, col + i), self.color)):
                break

        for i in range(1, 8):
            if (((row + i > 7) or (col - i < 0)) or (isAllyAt(board, (row + i, col - i), self.color))):
                break
            pos.append((i, (-1)*i))
            if (isOpponentAt(board, (row + i, col - i), self.color)):
                break

        for i in range(1, 8):
            if (((row - i < 0) or (col + i > 7)) or (isAllyAt(board, (row - i, col + i), self.color))):
                break
            pos.append(((-1)*i, i))
            if (isOpponentAt(board, (row - i, col + i), self.color)):
                break

        for i in range(1, 8):
            if (((row - i < 0) or (col - i < 0)) or (isAllyAt(board, (row - i, col - i), self.color))):
                break
            pos.append(((-1)*i, (-1)*i))
            if (isOpponentAt(board, (row - i, col - i), self.color)):
                break
        
        for i in range(1, 8):
            if ((row + i > 7) or (isAllyAt(board, (row + i, col), self.color))):
                break
            pos.append((i, 0))
            if (isOpponentAt(board, (row + i, col), self.color)):
                break

        for i in range(1, 8):
            if ((row - i < 0) or (isAllyAt(board, (row - i, col), self.color))):
                break
            pos.append(((-1)*i, 0))
            if (isOpponentAt(board, (row - i, col), self.color)):
                break

        for i in range(1, 8):
            if ((col + i > 7) or (isAllyAt(board, (row, col + i), self.color))):
                break
            pos.append((0, i))
            if (isOpponentAt(board, (row, col + i), self.color)):
                break

        for i in range(1, 8):
            if ((col - i < 0) or (isAllyAt(board, (row, col - i), self.color))):
                break
            pos.append((0, (-1)*i))
            if (isOpponentAt(board, (row, col - i), self.color)):
                break
        
        moves = []
        for offset in pos:
            if ((row + offset[0] >= 0 and row + offset[0] <= 7) and (col + offset[1] >= 0 and col + offset[1] <= 7)):
                move = (row + offset[0], col + offset[1])
                moves.append(move)
        
        return moves



    def getCastleMoves(self, position, board, PD):
        return []





#___________________________________________________________________________________________________________________________________________________________________________
"""
White King -->

                "white"
    *   *   *   *   *   *   *   *
    *   *   #   #   #   *   *   *
    *   *   #   ♔  #   *   *   *
    *   *   #   #   #   *   *   *
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
                "black"

    can move if, 
    If position is free (of any color piece)
    If the position contains a piece of opposite color (black) and stops there
    If the position is not in striking area of an opponent's (black) piece


Black King -->

                "white"
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *
    *   *   #   #   #   *   *   *
    *   *   #   ♚  #   *   *   *
    *   *   #   #   #   *   *   *
    *   *   *   *   *   *   *   *
                "black"
    
    can move if, 
    If position is free (of any color piece)
    If the position contains a piece of opposite color (white) and stops there
    If the position is not attackable by an opponent's (white) piece   -->   To be implemented by main file


Castling -->

                "white"                                                 "white"         
    *   *   *   *   ♔  *   *   ♖                          *   *   *   *   *   ♖  ♔  *
    *   *   *   *   *   *   *   *                           *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *                           *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *           ---->           *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *                           *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *                           *   *   *   *   *   *   *   *
    *   *   *   *   *   *   *   *                           *   *   *   *   *   *   *   *
    ♜  *   *   *   ♚   *   *   *                          *   *   ♚  ♜   *   *   *   *
                "black"                                                 "black"         
    
    Can castle only if,
    The respective rook and king are not moved yet
    There are no pieces between the corresponding King and Rook
    The final position of King cannot be attacked
    The King's staring position is not attackable by opponent's piece
    The positions that King passes through to get to the final position also should not be attackable
        (i.e. if king goes from col 3 to col 5, then col 4 also should not be attackable)
"""

class King(Piece):
    def __init__(self, color, isMoved=False):
        super().__init__(color, isMoved)   # call base class init
        self.type = "king"



    def getPossibleMoves(self, position, board):
        row, col = position[0], position[1]
        pos = [(1, 1), (1, -1), (-1, 1), (-1, -1), (1, 0), (-1, 0), (0, 1), (0, -1)]

        moves = []
        for offset in pos:
            move = (row + offset[0], col + offset[1])
            if ((isFree(board, move)) or (isOpponentAt(board, move, self.color))):
                if (((move[0] >= 0) and (move[0] <= 7)) and ((move[1] >= 0) and (move[1] <= 7))):
                    moves.append(move)
        
        return moves



    def getCastleMoves(self, position, board, PD):
        moves = []

        if (isStrikable(board, PD, position, self.color)[0] == True):
            return []

        if (self.isMoved):
            return []
        
        moves = [None, None]
        if (self.color == 'white'):
            pos = [{'king': (0, 6), 'rook': (0, 5)}, {'king': (0, 2), 'rook': (0, 3)}]

            piece1 = getPieceAt(board, (0, 7))
            if ((piece1 is not None) and (not piece1.isMoved) and (piece1.color == self.color) and (piece1.type == 'rook')):
                if ((isFree(board, (0, 5))) and (isFree(board, (0, 6)))):
                    if ((isStrikable(board, PD, (0, 5), self.color)[0] == False) and (isStrikable(board, PD, (0, 6), self.color)[0] == False)):
                        moves[0] = pos[0]
            
            piece2 = getPieceAt(board, (0, 0))
            if ((piece2 is not None) and (not piece2.isMoved) and (piece2.color == self.color) and (piece2.type == 'rook')):
                if ((isFree(board, (0, 1))) and (isFree(board, (0, 2))) and (isFree(board, (0, 3)))):
                    if ((isStrikable(board, PD, (0, 2), self.color)[0] == False) and (isStrikable(board, PD, (0, 3), self.color)[0] == False)):
                        moves[1] = pos[1]
        
        elif (self.color == 'black'):
            pos = [{'king': (7, 6), 'rook': (7, 5)}, {'king': (7, 2), 'rook': (7, 3)}]

            piece1 = getPieceAt(board, (7, 7))
            if ((piece1 is not None) and (not piece1.isMoved) and (piece1.color == self.color) and (piece1.type == 'rook')):
                if ((isFree(board, (7, 5))) and (isFree(board, (7, 6)))):
                    if ((isStrikable(board, PD, (7, 5), self.color)[0] == False) and (isStrikable(board, PD, (7, 6), self.color)[0] == False)):
                        moves[0] = pos[0]
            
            piece2 = getPieceAt(board, (7, 0))
            if ((piece2 is not None) and (not piece2.isMoved) and (piece2.color == self.color) and (piece2.type == 'rook')):
                if ((isFree(board, (7, 1))) and (isFree(board, (7, 2))) and (isFree(board, (7, 3)))):
                    if ((isStrikable(board, PD, (7, 2), self.color)[0] == False) and (isStrikable(board, PD, (7, 3), self.color)[0] == False)):
                        moves[1] = pos[1]
        
        return moves
        

        






#___________________________________________________________________________________________________________________________________________________________________________





"""
    Future => En Passant Capturing for pawn
    Sliding Piece code (Removes redundant code)

    
    
    
    
    
    

    








    
"""

#___________________________________________________________________________________________________________________________________________________________________________

"""
    Function that creates the initial board (a 2d list)
    --> 0th and 1st row are white pieces
    --> 6th and 7th row are black pieces
    --> The rows are the primary index and the columns are the secondary index
"""

def createBoard():
    board = [[None for _ in range(8)] for _ in range(8)]

    board[0][0], board[0][7] = Rook('white'), Rook('white')
    board[0][1], board[0][6] = Knight('white'), Knight('white')
    board[0][2], board[0][5] = Bishop('white'), Bishop('white')
    board[0][3] = Queen('white')
    board[0][4] = King('white')
    for i in range(8):
        board[1][i] = Pawn('white')
    
    board[7][0], board[7][7] = Rook('black'), Rook('black')
    board[7][1], board[7][6] = Knight('black'), Knight('black')
    board[7][2], board[7][5] = Bishop('black'), Bishop('black')
    board[7][3] = Queen('black')
    board[7][4] = King('black')
    for i in range(8):
        board[6][i] = Pawn('black')

    return board





#___________________________________________________________________________________________________________________________________________________________________________

"""
    Function that changes the values in board and position dictionary after a move
    Returns the changed board and position dictionary
"""

def changeBoardAndPD(board, PD, start, end):
    row1, col1 = start[0], start[1]
    row2, col2 = end[0], end[1]

    pieceAtDestination = getPieceAt(board, end)
    
    piece = getPieceAt(board, start)
    pieceColor = piece.color
    pieceType = piece.type

    if (pieceAtDestination is None):
        board[row2][col2] = piece
        board[row1][col1] = None

        if (pieceType == 'king'):
            PD[pieceColor][pieceType] = end
        else:
            for pos in range(len(PD[pieceColor][pieceType])):
                if (PD[pieceColor][pieceType][pos] == start):
                    PD[pieceColor][pieceType][pos] = end
                    break

    else:
        board[row2][col2] = piece
        board[row1][col1] = None
        
        pieceADColor = pieceAtDestination.color
        pieceADType = pieceAtDestination.type

        if (pieceADType == 'king'):
            PD[pieceADColor][pieceADType] = None
        else:
            for pos in range(len(PD[pieceADColor][pieceADType])):
                if (PD[pieceADColor][pieceADType][pos] == end):
                    PD[pieceADColor][pieceADType][pos] = None
                    break

        if ((pieceType == 'king') or (pieceType == 'queen')):
            PD[pieceColor][pieceType] = end
        else:
            for pos in range(len(PD[pieceColor][pieceType])):
                if (PD[pieceColor][pieceType][pos] == start):
                    PD[pieceColor][pieceType][pos] = end
                    break
    
    return board, PD





#__________________________________________________________________________________________________________________________________________________________________________

"""
return True or False
    True if the position is free
    False if position is not free
    True if position is out of bounds
"""

def isFree(board, position: tuple):
    row, col = position[0], position[1]

    if (((row >= 0) and (row <= 7)) and ((col >= 0) and (col <= 7))):
        if (board[row][col] is not None):
            return False
        else:
            return True
    else:
        return True




#___________________________________________________________________________________________________________________________________________________________________________

"""
return True or False
    True if an ally (same color piece) is at the position
    False if an opponent (opposite color piece) is at the position
    False if the position does not have any piece
    False if position is out of bounds
"""

def isAllyAt(board, position: tuple, myColor):
    row, col = position[0], position[1]

    if (((row >= 0) and (row <= 7)) and ((col >= 0) and (col <= 7))):
        if (board[row][col] is None):
            return False
        else:
            piece = getPieceAt(board, position)
            if (piece.color == myColor):
                return True
            else:
                return False
    else:
        return False




#___________________________________________________________________________________________________________________________________________________________________________

"""
return True or False
    True if an oppenent (opposite color piece) is at the position
    False if an ally (same color piece) is at the position
    False if the position does not have any piece
    False if position is out of bounds
"""

def isOpponentAt(board, position: tuple, myColor):
    row, col = position[0], position[1]

    if (((row >= 0) and (row <= 7)) and ((col >= 0) and (col <= 7))):
        if (board[row][col] is None):
            return False
        else:
            piece = getPieceAt(board, position)
            if (piece.color == myColor):
                return False
            else:
                return True
    else:
        return False






#___________________________________________________________________________________________________________________________________________________________________________

"""
    Function that prints the board
"""

def printBoard(board):
    for row in range(8):
        for col in range(8):
            piece = board[row][col]
            if (piece is None):
                print("   ", end="")
                continue
            if (piece.type == 'king'):
                if (piece.color == 'white'):
                    print(" ♔ ", end="")
                else:
                    print(" ♚ ", end="")
            elif (piece.type == 'queen'):
                if (piece.color == 'white'):
                    print(" ♕ ", end="")
                else:
                    print(" ♛ ", end="")
            elif (piece.type == 'rook'):
                if (piece.color == 'white'):
                    print(" ♖ ", end="")
                else:
                    print(" ♜ ", end="")
            elif (piece.type == 'knight'):
                if (piece.color == 'white'):
                    print(" ♘ ", end="")
                else:
                    print(" ♞ ", end="")
            elif (piece.type == 'bishop'):
                if (piece.color == 'white'):
                    print(" ♗ ", end="")
                else:
                    print(" ♝ ", end="")
            elif (piece.type == 'pawn'):
                if (piece.color == 'white'):
                    print(" ♙ ", end="")
                else:
                    print(" ♟ ", end="")
        print()
    return






#___________________________________________________________________________________________________________________________________________________________________________

"""
    Function that replaces a piece with another piece (used during pawn promotion) and changes the values in board and position dictionary
    Returns the new board and position dictionary
"""

def replacePiece(board, PD, position: tuple, newPieceColor, newPieceType):
    row, col = position[0], position[1]
    originalPiece = getPieceAt(board, position)
    originalPieceColor = originalPiece.color
    originalPieceType = originalPiece.type

    for pos in range(len(PD[originalPieceColor][originalPieceType])):
        if (PD[originalPieceColor][originalPieceType][pos] == position):
            PD[originalPieceColor][originalPieceType][pos] = None
    
    PD[newPieceColor][newPieceType].append((position))

    if (newPieceType == 'rook'):
        piece = Rook(newPieceColor)    
    elif (newPieceType == 'knight'):
        piece = Knight(newPieceColor)    
    elif (newPieceType == 'bishop'):
        piece = Bishop(newPieceColor)
    elif (newPieceType == 'queen'):
        piece = Queen(newPieceColor)
    
    board[row][col] = None
    board[row][col] = piece

    return board, PD







#___________________________________________________________________________________________________________________________________________________________________________

"""
    Returns a 'boolean' value and a 'list'
    --> If the boolean value is, 
        True -> then the position is strikable by one/many opponent's piece
        False -> then the position is not strikable by any of the opponent's pieces
    --> The list has the position of the opponent's pieces that can strike at that position
"""

def isStrikable(board, PD, position: tuple, myColor):
    isStrikableBy = []
    Strikable = False
    row, col = position[0], position[1]
    
    if (myColor == 'white'):
        opponentColor = 'black'
    else:
        opponentColor = 'white'

    # Checking Opponent's King
    kingPos = PD[opponentColor]['king']
    king = getPieceAt(board, kingPos)
    kingMoves = king.getPossibleMoves(kingPos, board)
    for move in kingMoves:
        if ((move[0] == row) and (move[1] == col)):
            isStrikableBy.append(kingPos)
            Strikable = True
            break
    
    # Checking Opponent's Queen
    for i in range(len(PD[opponentColor]['queen'])):
        queenPos = PD[opponentColor]['queen'][i]
        if (queenPos is not None):
            queen = getPieceAt(board, queenPos)
            queenMoves = queen.getPossibleMoves(queenPos, board)
            for move in queenMoves:
                if ((move[0] == row) and (move[1] == col)):
                    isStrikableBy.append(queenPos)
                    Strikable = True
                    break
    
    # Checking the opponent's Rooks
    for i in range(len(PD[opponentColor]['rook'])):
        rookPos = PD[opponentColor]['rook'][i]
        if (rookPos is not None):
            rook = getPieceAt(board, rookPos)
            rookMoves = rook.getPossibleMoves(rookPos, board)
            for move in rookMoves:
                if ((move[0] == row) and (move[1] == col)):
                    isStrikableBy.append(rookPos)
                    Strikable = True
                    break
    
    # Checking the opponent's Bishops
    for i in range(len(PD[opponentColor]['bishop'])):
        bishopPos = PD[opponentColor]['bishop'][i]
        if (bishopPos is not None):
            bishop = getPieceAt(board, bishopPos)
            bishopMoves = bishop.getPossibleMoves(bishopPos, board)
            for move in bishopMoves:
                if ((move[0] == row) and (move[1] == col)):
                    isStrikableBy.append(bishopPos)
                    Strikable = True
                    break
    
    # Checking the opponent's Kinghts
    for i in range(len(PD[opponentColor]['knight'])):
        knightPos = PD[opponentColor]['knight'][i]
        if (knightPos is not None):
            knight = getPieceAt(board, knightPos)
            knightMoves = knight.getPossibleMoves(knightPos, board)
            for move in knightMoves:
                if ((move[0] == row) and (move[1] == col)):
                    isStrikableBy.append(knightPos)
                    Strikable = True
                    break

    # Checking the opponent's Pawns
    # (return value for getPossibleMoves of a Pawn is ['forward', 'double forward', 'right diagonal', 'left diagonal'], so we just need to check the index 2 and 3)
    for i in range(8):
        pawnPos = PD[opponentColor]['pawn'][i]
        if (pawnPos is not None):
            pawn = getPieceAt(board, pawnPos)
            pawnMoves = pawn.getPossibleMoves(pawnPos, board)
            move1 = pawnMoves[2]
            move2 = pawnMoves[3]
            if ((move1 is not None) and (move1[0] == row) and (move1[1] == col)):
                isStrikableBy.append(pawnPos)
                Strikable = True
            if ((move2 is not None) and (move2[0] == row) and (move2[1] == col)):
                isStrikableBy.append(pawnPos)
                Strikable = True
    
    return Strikable, isStrikableBy






#___________________________________________________________________________________________________________________________________________________________________________

"""
return the Piece object or None
    return the Piece object in that given position (if present)
    return None if there is no piece in thst position
    return None if position is out of bounds
"""

def getPieceAt(board, position: tuple):
    row, col = position[0], position[1]

    if (((row >= 0) and (row <= 7)) and ((col >= 0) and (col <= 7))):
        if (board[row][col] is not None):
            return board[row][col]
        else:
            return None
    else:
        return None





#___________________________________________________________________________________________________________________________________________________________________________

"""
    Function that creates the initial position dictionary (stores the current position of all the active pieces)
    --> If a piece is active, the dictionary stores the position (row, column)
    --> If a piece is inactive (dead), the dictionary has a 'None' value instead of a position tuple
"""

def createPD():
    PD = {
        'white': {
            'king': (0, 4), 
            'queen': [(0, 3)], 
            'rook': [(0, 0), (0, 7)], 
            'knight': [(0, 1), (0, 6)], 
            'bishop': [(0, 2), (0, 5)], 
            'pawn': [(1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7)]
        },

        'black': {
            'king': (7, 4), 
            'queen': [(7, 3)], 
            'rook': [(7, 0), (7, 7)], 
            'knight': [(7, 1), (7, 6)], 
            'bishop': [(7, 2), (7, 5)], 
            'pawn': [(6, 0), (6, 1), (6, 2), (6, 3), (6, 4), (6, 5), (6, 6), (6, 7)]
        }
    }

    return PD





#___________________________________________________________________________________________________________________________________________________________________________


def getKingPos(PD, color):
    return PD[color]['king']





def removePiece__(board, PD, position):
    row, col = position[0], position[1]

    if (board[row][col] is None):
        return board, PD
    
    piece = getPieceAt(board, position)
    color = piece.color
    name = piece.type

    board[row][col] = None

    if (name == 'king'):
        PD[color][name] = None
    else:
        for i in range(len(PD[color][name])):
            if (PD[color][name][i] == position):
                PD[color][name][i] = None
                break

    return board, PD
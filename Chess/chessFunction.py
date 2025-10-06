from chessObjects import Piece, King, Queen, Rook, Knight, Bishop, Pawn
from chessObjects import replacePiece, createBoard, printBoard, createPD, isStrikable, getPieceAt, isFree, isAllyAt, isOpponentAt, changeBoardAndPD, getKingPos


#___________________________________________________________________________________________________________________________________________________________________________

"""
    Moves the piece after an input from user
    If move is valid, returns the changed board, position dictionary and 0 (denotes valid move and can move on to next move)
    If move is invalid, returns the unchanged board, position dictionary and 1 (denoting invalid move and asks the logic to re-get the input)
"""

def move(board, PD, start: tuple, end: tuple):
    piece = getPieceAt(board, start)
    
    if (piece is None):
        return (board, PD, 1)
    
    moves = piece.getPossibleMoves(start, board)

    if end not in moves:
        return (board, PD, 1)
    
    board, PD = changeBoardAndPD(board, PD, start, end)

    return (board, PD, 0)








#___________________________________________________________________________________________________________________________________________________________________________

"""
    Checks if the team with color (opposite to the color given) is in check after the move
    Returns True or False
"""

def isCheck(board, PD, color):
    isCheck = False
    checkBy = []

    if (color == 'white'):
        oppColor = 'black'
    else:
        oppColor = 'white'

    kingPos = getKingPos(PD, color)

    # Check 'oppColor' King can attack 'color' King
    oppKingPos = getKingPos(PD, oppColor)
    oppKing = getPieceAt(board, oppKingPos)
    oppkingMoves = oppKing.getPossibleMoves(oppKingPos, board)
    if (kingPos in oppkingMoves):
        isCheck = True
        checkBy.append(oppKingPos)

    # Check 'oppColor' Queen can attack 'color' King
    for i in range(len(PD[oppColor]['queen'])):
        queenPos = PD[oppColor]['queen'][i]
        queen = getPieceAt(board, queenPos)
        moves = queen.getPossibleMoves(queenPos, board)
        if (kingPos in moves):
            isCheck = True
            checkBy.append(queenPos)
    
    # Check 'oppColor' Rook can attack 'color' King
    for i in range(len(PD[oppColor]['rook'])):
        rookPos = PD[oppColor]['rook'][i]
        rook = getPieceAt(board, rookPos)
        moves = rook.getPossibleMoves(rookPos, board)
        if (kingPos in moves):
            isCheck = True
            checkBy.append(rookPos)

    # Check 'oppColor' knight can attack 'color' King
    for i in range(len(PD[oppColor]['knight'])):
        knightPos = PD[oppColor]['knight'][i]
        knight = getPieceAt(board, knightPos)
        moves = knight.getPossibleMoves(knightPos, board)
        if (kingPos in moves):
            isCheck = True
            checkBy.append(knightPos)

    # Check 'oppColor' Bishop can attack 'color' King
    for i in range(len(PD[oppColor]['bishop'])):
        bishopPos = PD[oppColor]['bishop'][i]
        bishop = getPieceAt(board, bishopPos)
        moves = bishop.getPossibleMoves(bishopPos, board)
        if (kingPos in moves):
            isCheck = True
            checkBy.append(bishopPos)

    # Check 'oppColor' Pawn can attack 'color' King
    for i in range(len(PD[oppColor]['pawn'])):
        pawnPos = PD[oppColor]['pawn'][i]
        pawn = getPieceAt(board, pawnPos)
        moves = pawn.getPossibleMoves(pawnPos, board)
        move1 = moves[2]
        move2 = moves[3]
        if ((move1 == kingPos) or (move2 == kingPos)):
            isCheck = True
            checkBy.append(pawnPos)
    
    return isCheck, checkBy









#___________________________________________________________________________________________________________________________________________________________________________

"""
    Parameters => the board and position dictionary variable, myColor -> the color of the current player, side -> 'left' / 'right'
    Gets the castleMoves in the form [{right castle}, {left castle}] from the king object
    If the move is valid, castles the king and rook, returns the changed board and position dictionary, and 0 (denoting the move is valid and can go on to the nect player)
    If move is invalid, returns the unchanged board and position dictionary, and 1 (denoting the move is invalid and need to re-get input from current player)
"""

def castle(board, PD, myColor, side):
    kingPos = getKingPos(PD, myColor)
    king = getPieceAt(board, kingPos)

    castleMoves = king.getCastleMoves(kingPos, board, PD)

    moveR = castleMoves[0]
    moveL = castleMoves[1]

    if (side == 'right'):
        if (moveR is None):
            return (board, PD, 1)
        kingMove = moveR['king']
        rookMove = moveR['rook']
        board, PD = changeBoardAndPD(board, PD, kingPos, kingMove)
        if (king.color == 'white'):
            board, PD = changeBoardAndPD(board, PD, (0, 7), rookMove)
        else:
            board, PD = changeBoardAndPD(board, PD, (7, 7), rookMove)
        return (board, PD, 0)

    elif (side == 'left'):
        if (moveL is None):
            return (board, PD, 1)
        kingMove = moveL['king']
        rookMove = moveL['rook']
        board, PD = changeBoardAndPD(board, PD, kingPos, kingMove)
        if (king.color == 'white'):
            board, PD = changeBoardAndPD(board, PD, (0, 0), rookMove)
        else:
            board, PD = changeBoardAndPD(board, PD, (7, 0), rookMove)
        return (board, PD, 0)

    else:
        return (board, PD, 1)










#___________________________________________________________________________________________________________________________________________________________________________

"""

"""

def checkmate(board, PD, curColor):
    if (curColor == 'white'):
        oppColor = 'black'
    else:
        oppColor = 'white'
    
    kingPos = getKingPos(PD, curColor)
    king = getPieceAt(board, kingPos)
    kingMoves = king.getPossibleMoves(kingPos, board)
    castleMoves = king.getCastleMoves(kingPos, board, PD)

    if (len(kingMoves) == 0):
        if ((castleMoves[0] is None) and (castleMoves[1] is None)):
            return True
        
    return False










#___________________________________________________________________________________________________________________________________________________________________________

"""

"""

def checkValidMove():
    pass










#___________________________________________________________________________________________________________________________________________________________________________

"""

"""

def endGame():
    pass








#___________________________________________________________________________________________________________________________________________________________________________

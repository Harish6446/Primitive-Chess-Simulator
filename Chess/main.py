from chessObjects import Piece, King, Queen, Rook, Knight, Bishop, Pawn
from chessObjects import replacePiece, createBoard, printBoard, createPD, isStrikable, getPieceAt, isFree, isAllyAt, isOpponentAt, changeBoardAndPD
from chessObjects import removePiece__, getKingPos
from chessFunction import move, isCheck, castle, checkmate, checkValidMove, endGame


#moveHistory -->  {color: {piece, pos, extra_details(en_passing_available_for)}}

if __name__ == "__main__":
    moveHistory = {}
    board = createBoard()
    positionDirectory = createPD()
    board, PD = removePiece__(board, positionDirectory, (7, 4))
    board[3][3] = King('black')
    positionDirectory['black']['king'] = (3, 3)
    board[3][2] = Rook('white')
    board[3][4] = Rook('white')
    positionDirectory['white']['rook'].append((3, 2))
    positionDirectory['white']['rook'].append((3, 4))
    move(board, positionDirectory, (0, 1), (2, 2))
    move(board, positionDirectory, (0, 6), (2, 5))
    printBoard(board)
    print(isCheck(board, positionDirectory, 'black'))
    print(isStrikable(board, positionDirectory, (2, 2), 'black'))
    print(isStrikable(board, positionDirectory, (2, 3), 'black'))
    print(isStrikable(board, positionDirectory, (2, 4), 'black'))
    print(isStrikable(board, positionDirectory, (4, 2), 'black'))
    print(isStrikable(board, positionDirectory, (4, 3), 'black'))
    print(isStrikable(board, positionDirectory, (4, 4), 'black'))
    print(isStrikable(board, positionDirectory, (3, 2), 'black'))
    print(isStrikable(board, positionDirectory, (3, 4), 'black'))
    print(checkmate(board, positionDirectory, 'black'))
    print(board[3][2].getPossibleMoves((3, 2), board))
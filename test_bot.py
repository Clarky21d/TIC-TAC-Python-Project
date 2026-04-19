import tictactoe_bot

def print_board(board):
    print("\n")
    for r in range(3):
        row_str = " | ".join([cell if cell != 0 else " " for cell in board[r]])
        print(" " + row_str)
        if r < 2:
            print("---+---+---")
    print("\n")

def main():
    print("=== DÉMONSTRATION DU BOT TIC TAC TOE ===")
    print("Vous jouez les 'X' et le bot joue les 'O'.")
    
    # 0 représente une case vide, comme défini par défaut ou détecté par le bot
    board = [
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0]
    ]
    
    humain = 'X'
    bot = 'O'
    
    tour = 1
    
    while True:
        print_board(board)
        
        # Vérification victoire ou égalité avant de lancer un nouveau tour
        if tictactoe_bot.check_win(board, humain):
            print("Félicitations, vous avez gagné !")
            break
        elif tictactoe_bot.check_win(board, bot):
            print("Le bot a gagné ! (L'algorithme Alpha-Beta a fonctionné)")
            break
        elif len(tictactoe_bot.get_available_moves(board)) == 0:
            print("Match Nul !")
            break
            
        # Déroulement du jeu
        if tour % 2 != 0:
            # Tour du joueur humain
            valide = False
            while not valide:
                try:
                    choix = input("Votre tour (ex: tapez '1 1' pour la case au milieu -> ligne 1 colonne 1) : ")
                    r, c = map(int, choix.split())
                    if 0 <= r <= 2 and 0 <= c <= 2 and board[r][c] == 0:
                        board[r][c] = humain
                        valide = True
                    else:
                        print("Mouvement invalide ! Réessayez. (Ligne et colonne entre 0 et 2)")
                except Exception as e:
                    print("Format incorrect. Tapez numéro de ligne, espace, numéro de colonne.")
        else:
            # Tour du Bot
            print("Le bot réfléchit à un coup critique...")
            mouv_bot = tictactoe_bot.get_move(board, bot)
            if mouv_bot:
                board[mouv_bot[0]][mouv_bot[1]] = bot
                print(f"Le bot a joué en ligne {mouv_bot[0]}, colonne {mouv_bot[1]}.")
            else:
                print("Le bot n'a trouvé aucun coup (impossible d'arriver là en théorie).")
                
        tour += 1

if __name__ == "__main__":
    main()

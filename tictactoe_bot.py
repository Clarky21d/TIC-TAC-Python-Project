import math

def check_win(board, player):
    """
    Vérifie si un joueur a aligné 3 symboles.
    """
    # Lignes
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] == player:
            return True
    # Colonnes
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] == player:
            return True
    # Diagonales
    if board[0][0] == board[1][1] == board[2][2] == player:
        return True
    if board[0][2] == board[1][1] == board[2][0] == player:
        return True
    return False

def get_empty_symbol(board):
    """
    Déduit dynamiquement le symbole utilisé pour représenter une case vide.
    Préfère les conventions classiques selon les plateaux usuels.
    """
    for r in range(3):
        for c in range(3):
            if board[r][c] in [0, '', ' ', None, '-']:
                return board[r][c]
    return 0 # Fallback par défaut

def get_opponent(board, player):
    """Trouve dynamiquement le symbole de l'adversaire présent sur le plateau."""
    empty = get_empty_symbol(board)
    for r in range(3):
        for c in range(3):
            if board[r][c] != player and board[r][c] != empty:
                return board[r][c]
    # Fallback si l'adversaire n'a pas encore posé de pion
    if player == 'X': return 'O'
    if player == 'O': return 'X'
    if player == 1: return 2
    if player == 2: return 1
    return 'O'

def get_available_moves(board):
    """Retourne la liste des coups possibles (coordonnées des cases vides)."""
    empty = get_empty_symbol(board)
    moves = []
    for r in range(3):
        for c in range(3):
            if board[r][c] == empty:
                moves.append((r, c))
    return moves

def make_move(board, move, player):
    """Applique un coup sur le plateau."""
    board[move[0]][move[1]] = player

def undo_move(board, move):
    """Annule un coup (restaure l'état vide pour MiniMax)."""
    empty = get_empty_symbol(board)
    board[move[0]][move[1]] = empty

def count_two_in_row(board, player):
    """
    Compte le nombre de menaces pour un joueur 
    (2 pions alignés avec la 3ème case vide).
    """
    empty = get_empty_symbol(board)
    threats = 0
    lines = [
        [board[0][0], board[0][1], board[0][2]],
        [board[1][0], board[1][1], board[1][2]],
        [board[2][0], board[2][1], board[2][2]],
        [board[0][0], board[1][0], board[2][0]],
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],
        [board[0][0], board[1][1], board[2][2]],
        [board[0][2], board[1][1], board[2][0]]
    ]
    for line in lines:
        if line.count(player) == 2 and line.count(empty) == 1:
            threats += 1
    return threats

def count_forks(board, player):
    """
    Compte le nombre de forks (fourchettes) créés par un joueur.
    Un fork survient lorsqu'un joueur possède au moins 2 menaces de victoire (2-in-a-row) non bloquées.
    """
    threats = count_two_in_row(board, player)
    return 1 if threats >= 2 else 0

def evaluate(board, player, opponent):
    """
    Fonction d'évaluation de l'état du plateau avec les heuristiques priorisées.
    La priorité absolue est de bloquer l'adversaire.
    """
    if check_win(board, player):
        return 1000
    if check_win(board, opponent):
        return -1000
        
    score = 0
    
    # 1. Évaluation des Menaces (2-in-a-row) et des Forks (Création de double menace)
    my_threats = count_two_in_row(board, player)
    opp_threats = count_two_in_row(board, opponent)
    
    my_forks = count_forks(board, player)
    opp_forks = count_forks(board, opponent)
    
    score += my_forks * 80
    score -= opp_forks * 100  # On punit lourdement un fork adverse (priorité au blocage)
    
    score += my_threats * 10
    score -= opp_threats * 25 # L'adversaire forçant la défense est dangereux
    
    # 2. Privilégier le contrôle du centre
    if board[1][1] == player:
        score += 8
    elif board[1][1] == opponent:
        score -= 8
        
    # 3. Privilégier les coins avant les bords (contrôle classique)
    corners = [(0,0), (0,2), (2,0), (2,2)]
    for r, c in corners:
        if board[r][c] == player:
            score += 3
        elif board[r][c] == opponent:
            score -= 3
            
    # 4. Bords (importance mineure, positionnement de transition)
    edges = [(0,1), (1,0), (1,2), (2,1)]
    for r, c in edges:
        if board[r][c] == player:
            score += 1
        elif board[r][c] == opponent:
            score -= 1
            
    return score

def minimax(board, depth, is_maximizing, player, opponent, alpha, beta):
    """
    Algorithme MiniMax avec élagage Alpha-Beta ciblé sur une profondeur définie.
    Permet d'extrapoler les meilleurs "chemins" sans analyser le reste de l'arbre inutilement.
    """
    # Si terminal, récompense/punition pondérée par la profondeur
    # Privilégie une victoire immédiate et retarde une défaite.
    if check_win(board, player):
        return 1000 + depth 
    if check_win(board, opponent):
        return -1000 - depth
        
    moves = get_available_moves(board)
    
    # Fin d'exploration par limite atteinte ou plateau plein -> utilisation de la fonction d'évaluation (Heuristique).
    if len(moves) == 0 or depth == 0:
        return evaluate(board, player, opponent)
        
    if is_maximizing:
        max_eval = -math.inf
        for move in moves:
            make_move(board, move, player)
            eval_score = minimax(board, depth - 1, False, player, opponent, alpha, beta)
            undo_move(board, move)
            max_eval = max(max_eval, eval_score)
            alpha = max(alpha, eval_score)
            if beta <= alpha:
                break # Élagage Beta (Si l'adversaire a déjà un meilleur coup dans une autre branche, coupage)
        return max_eval
    else:
        min_eval = math.inf
        for move in moves:
            make_move(board, move, opponent)
            eval_score = minimax(board, depth - 1, True, player, opponent, alpha, beta)
            undo_move(board, move)
            min_eval = min(min_eval, eval_score)
            beta = min(beta, eval_score)
            if beta <= alpha:
                break # Élagage Alpha
        return min_eval

def get_move(board, player):
    """
    Fonction principale réclamée par le projet. Coordonne la stratégie de priorité (victoire -> blocage -> anticipation).
    Retourne un tuple (row, col) sélectionné comme étant optimal.
    """
    opponent = get_opponent(board, player)
    moves = get_available_moves(board)
    
    if not moves:
        return None # Aucun coup possible, prévention d'erreurs
        
    # Bonus Stratégique 1 : Jouer le centre s'il est libre immédiatement 
    # Couplé au fait que si c'est les tous premiers coups, c'est indispensable
    if len(moves) >= 8 and (1, 1) in moves:
        return (1, 1)

    # 1. Gestion des coups critiques (Victoire IMMÉDIATE: Prio Absolue du sujet)
    for move in moves:
        make_move(board, move, player)
        if check_win(board, player):
            undo_move(board, move)
            return move
        undo_move(board, move)
        
    # 2. Gestion des coups critiques (Blocage IMMÉDIAT: Prio Absolue du sujet)
    for move in moves:
        make_move(board, move, opponent)
        if check_win(board, opponent):
            undo_move(board, move)
            return move
        undo_move(board, move)
        
    # 3. Anticipation Alpha-Beta MiniMax
    best_score = -math.inf
    best_move = None
    
    # Limitation intelligente de la profondeur :
    # Une profondeur max de 4 couvre 2 tours complets d'anticipation (mon coup -> adv -> mon coup -> adv). 
    # Couplé à notre système de menaces de forks hyper sophistiqué (heuristique), cette faible profondeur est très optimisée en performances et très redoutable.
    LIMIT_DEPTH = 4 
    
    for move in moves:
        make_move(board, move, player)
        # Évaluation du scénario côté défensif après mon coup théorique (tour de l'adv = is_maximizing=False)
        score = minimax(board, LIMIT_DEPTH - 1, False, player, opponent, -math.inf, math.inf)
        undo_move(board, move)
        
        # Choix du score maximum pour notre pion
        if score > best_score:
            best_score = score
            best_move = move
            
    # Sûreté ultime: S'il existe un best_move, le retourner, sinon par défaut on assure avec le premier possible.
    return best_move if best_move is not None else moves[0]

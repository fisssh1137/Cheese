import pygame
WHITE_PAWN_FRESH = 0
WHITE_PAWN_STALE = 1
BLACK_PAWN_FRESH = 2
BLACK_PAWN_STALE = 3
BISHOP = 4
KNIGHT = 5
ROOK = 6
QUEEN = 7
KING = 8
IMMORTAL = 9
P_KNIGHT=10
P_QUEEN=11
P_KNIGHT_S=12
P_QUEEN_S=13
BISHOP2 = 14
KNIGHT2 = 15
ROOK2 = 16
QUEEN2 = 17
KING2 = 18
# image that represents possible moves

class Possiblemoves:
  def __init__(self):
    tree_heart= pygame.image.load("tree-heart.png").convert_alpha()
    self.tree_heart = pygame.transform.scale(tree_heart, (40, 40))


  # it takes a cheese list and a list of all of specific class of chess piece you are checking movement for and the pygame screen
  # and blits them onto the screen
  def calculate_possible_moves(self, window, cheese_list, curent_holding_vheese):

    self.white_Pawn_list = []
    self.black_Pawn_list = []
    self.Bishop_list = []
    self.knight_list = []
    self.Rook_list = []
    self.Queen_list = []
    self.King_list = []
    self.Spawned_list=[]
    self.Bishop_list2 = []
    self.knight_list2 = []
    self.Rook_list2 = []
    self.Queen_list2 = []
    self.King_list2 = []



    for chvxfdrd in cheese_list:
      if (cheese_list[chvxfdrd][4] == WHITE_PAWN_FRESH) or cheese_list[chvxfdrd][4] == WHITE_PAWN_STALE:
        self.white_Pawn_list.append(chvxfdrd)
      if cheese_list[chvxfdrd][4] == BLACK_PAWN_FRESH or cheese_list[chvxfdrd][4] == BLACK_PAWN_STALE:
        self.black_Pawn_list.append(chvxfdrd)
      if cheese_list[chvxfdrd][4] == BISHOP:
        self.Bishop_list.append(chvxfdrd)
      if cheese_list[chvxfdrd][4] == KNIGHT or cheese_list[chvxfdrd][4] == P_KNIGHT:
        self.knight_list.append(chvxfdrd)
      if cheese_list[chvxfdrd][4] == ROOK:
        self.Rook_list.append(chvxfdrd)
      if cheese_list[chvxfdrd][4] == QUEEN or cheese_list[chvxfdrd][4] == P_QUEEN:
        self.Queen_list.append(chvxfdrd)
      if cheese_list[chvxfdrd][4] == KING:
        self.King_list.append(chvxfdrd)
      if cheese_list[chvxfdrd][4] == P_KNIGHT_S or cheese_list[chvxfdrd][4] == P_QUEEN_S:
        self.Spawned_list.append(chvxfdrd)
      if cheese_list[chvxfdrd][4] == BISHOP2:
        self.Bishop_list2.append(chvxfdrd)
      if cheese_list[chvxfdrd][4] == KNIGHT2:
        self.knight_list2.append(chvxfdrd)
      if cheese_list[chvxfdrd][4] == ROOK2:
        self.Rook_list2.append(chvxfdrd)
      if cheese_list[chvxfdrd][4] == QUEEN2:
        self.Queen_list2.append(chvxfdrd)
      if cheese_list[chvxfdrd][4] == KING2:
        self.King_list2.append(chvxfdrd)
    self.hybtshbbheabgoa=0
    for piece in self.Spawned_list:
      posible_moves=[]
      self.hybtshbbheabgoa = 9
      #print(cheese_list[piece])
      tree_heartX=cheese_list[piece][3][0]
      tree_heartY=cheese_list[piece][3][1]
      fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
      #print(fis36yuitryuh)
      heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
      posible_moves.append((tree_heartX, tree_heartY))
      #print(fis36yuitryuh)
      #print("posible_moves")
      if cheese_list[curent_holding_vheese][4] == P_KNIGHT_S or cheese_list[curent_holding_vheese][4] == P_QUEEN_S:
        window.blit(self.tree_heart, heart)
      return posible_moves
    if self.hybtshbbheabgoa == 0:
      #white pawn\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
      for piece in self.white_Pawn_list:
        if curent_holding_vheese==piece:
          check_loop=0
          if cheese_list[piece][3][1]!=6:
            cheese_list[piece][4]=WHITE_PAWN_STALE
          tree_heartX=cheese_list[piece][3][0]
          tree_heartY=cheese_list[piece][3][1]
          tree_heartY=tree_heartY-1
          posible_moves=[]
          for Pie in cheese_list:
            Piece_location = cheese_list[Pie][3]
            if cheese_list[Pie][1] != cheese_list[piece][1]:
              if (tree_heartX,tree_heartY) == Piece_location:
                check_loop=1
                break
          posible_moves.append((tree_heartX,tree_heartY))
          fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
          heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
          if check_loop==0:
            window.blit(self.tree_heart, heart)
          if cheese_list[piece][4]==WHITE_PAWN_FRESH:
            tree_heartY=tree_heartY-1
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            posible_moves.append((tree_heartX,tree_heartY))
          if check_loop==1:
            posible_moves=[]
          else:
              window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]-1
          for Pie in cheese_list:
            Piece_location = cheese_list[Pie][3]
            if cheese_list[Pie][1] != cheese_list[piece][1]:
              if (tree_heartX,tree_heartY) == Piece_location:
                fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
                heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
                posible_moves.append((tree_heartX,tree_heartY))
                window.blit(self.tree_heart, heart)
              window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]-1
          for Pie in cheese_list:
            Piece_location = cheese_list[Pie][3]
            if cheese_list[Pie][1] != cheese_list[piece][1]:
              if (tree_heartX,tree_heartY) == Piece_location:
                fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
                heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
                posible_moves.append((tree_heartX,tree_heartY))
                window.blit(self.tree_heart, heart)
          return posible_moves
      #black pawn\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
      for piece in self.black_Pawn_list:
        if curent_holding_vheese==piece:
          check_loop=0
          if cheese_list[piece][3][1]!=1:
            cheese_list[piece][4]=BLACK_PAWN_STALE
          tree_heartX=cheese_list[piece][3][0]
          tree_heartY=cheese_list[piece][3][1]
          tree_heartY=tree_heartY+1
          posible_moves=[]
          for Pie in cheese_list:
            Piece_location = cheese_list[Pie][3]
            if cheese_list[Pie][1] != cheese_list[piece][1]:
              if (tree_heartX,tree_heartY) == Piece_location:
                check_loop=1
                break
          posible_moves.append((tree_heartX,tree_heartY))
          fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
          heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
          if check_loop==0:
            window.blit(self.tree_heart, heart)
          if cheese_list[piece][4]==BLACK_PAWN_FRESH:
            tree_heartY=tree_heartY+1
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            posible_moves.append((tree_heartX,tree_heartY))
          if check_loop==1:
            posible_moves=[]
          else:
              window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]+1
          for Pie in cheese_list:
            Piece_location = cheese_list[Pie][3]
            if cheese_list[Pie][1] != cheese_list[piece][1]:
              if (tree_heartX,tree_heartY) == Piece_location:
                fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
                heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
                posible_moves.append((tree_heartX,tree_heartY))
                window.blit(self.tree_heart, heart)
              window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]+1
          for Pie in cheese_list:
            Piece_location = cheese_list[Pie][3]
            if cheese_list[Pie][1] != cheese_list[piece][1]:
              if (tree_heartX,tree_heartY) == Piece_location:
                fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
                heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
                posible_moves.append((tree_heartX,tree_heartY))
                window.blit(self.tree_heart, heart)
          return posible_moves
    # bishops: Ex. [1][1] -> [0][0] 1st |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
      for piece in self.Bishop_list:
        if curent_holding_vheese==piece:
          numbers=0
          posible_moves=[]
          # bishop possible moves - all 4 directions per while loop
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]+(numbers)
            tree_heartY=cheese_list[piece][3][1]+(numbers*-1)
            if tree_heartX == -1 or tree_heartY ==-1  or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            posible_moves.append((tree_heartX,tree_heartY))
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            numbers=numbers+1
          numbers=0
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]+(numbers*-1)
            tree_heartY=cheese_list[piece][3][1]+(numbers)
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartX == -1 or tree_heartY ==-1  or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            numbers=numbers+1
          numbers=0
          check_loop=1
          while check_loop==1:
            numbers=numbers+1
            tree_heartX=cheese_list[piece][3][0]+(numbers)
            tree_heartY=cheese_list[piece][3][1]+(numbers)
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartX == -1 or tree_heartY ==-1  or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          numbers=0
          check_loop=1
          while check_loop==1:
            numbers=numbers+1
            tree_heartX=cheese_list[piece][3][0]+(numbers*-1)
            tree_heartY=cheese_list[piece][3][1]+(numbers*-1)
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartX == -1 or tree_heartY ==-1  or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          return posible_moves
            # rook:    Ex. [1][1] -> [7][1] or [1][1] -> [1][7] 2nd||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
      for piece in self.Rook_list:
        if curent_holding_vheese==piece:
          numbers=0
          check_loop=1
          posible_moves = []
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]+(numbers)
            tree_heartY=cheese_list[piece][3][1]
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartX == 7:
              check_loop=2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            numbers=numbers+1
          numbers=0
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]-(numbers)
            tree_heartY=cheese_list[piece][3][1]
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartX == 0:
              check_loop=2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            numbers=numbers+1
          numbers=0
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]
            tree_heartY=cheese_list[piece][3][1]+(numbers)
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartY == 7:
              check_loop=2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            numbers=numbers+1
          numbers=0
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]
            tree_heartY=cheese_list[piece][3][1]-(numbers)
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartY ==0:
              check_loop=2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            #numbers=numbers+1
            numbers+=1
          return posible_moves
            # knight:  Ex. [1][1] -> [3][2] 6th ||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||

      for piece in self.knight_list:
        if curent_holding_vheese == piece:
          #while True:
          #WORK ON THiS NEXT TIME, REPlACE ALL OF THE CASES BELOW OF WHILE LOOP
          tree_heartX=cheese_list[piece][3][0]+2
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves=[]
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]+2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-2
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]+2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+2
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]-2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]-2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-2
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          return posible_moves
            # king:    Ex. [1][1] ->[2][0] 3rd||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
      for piece in self.King_list:
        if curent_holding_vheese == piece:
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves=[]
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]+0
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          return posible_moves

        # queen: Ex. [1][1] -> [0][0] 1st |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
        #bishop
      for piece in self.Queen_list:
        if curent_holding_vheese==piece:
          numbers=0
          posible_moves=[]
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]+(numbers)
            tree_heartY=cheese_list[piece][3][1]+(numbers*-1)
            if tree_heartX == -1 or tree_heartY ==-1  or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            posible_moves.append((tree_heartX,tree_heartY))
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            numbers=numbers+1
          numbers=0
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]+(numbers*-1)
            tree_heartY=cheese_list[piece][3][1]+(numbers)
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartX == -1 or tree_heartY ==-1  or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            numbers=numbers+1
          numbers=0
          check_loop=1
          while check_loop==1:
            numbers=numbers+1
            tree_heartX=cheese_list[piece][3][0]+(numbers)
            tree_heartY=cheese_list[piece][3][1]+(numbers)
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartX == -1 or tree_heartY ==-1  or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          numbers=0
          check_loop=1
          while check_loop==1:
            numbers=numbers+1
            tree_heartX=cheese_list[piece][3][0]+(numbers*-1)
            tree_heartY=cheese_list[piece][3][1]+(numbers*-1)
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartX == -1 or tree_heartY ==-1  or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          #rook
          numbers=0
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]+(numbers)
            tree_heartY=cheese_list[piece][3][1]
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartX == 7:
              check_loop=2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            numbers=numbers+1
          numbers=0
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]-(numbers)
            tree_heartY=cheese_list[piece][3][1]
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartX == 0:
              check_loop=2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            numbers=numbers+1
          numbers=0
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]
            tree_heartY=cheese_list[piece][3][1]+(numbers)
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartY == 7:
              check_loop=2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            numbers=numbers+1
          numbers=0
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]
            tree_heartY=cheese_list[piece][3][1]-(numbers)
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartY ==0:
              check_loop=2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            #numbers=numbers+1
            numbers+=1
          return posible_moves

      #KNIGHT2: tklmdhbvas gujasjn jmdnfbkzj snbgbsa jbguhsaurtguh      v gv  v yv  v v cg  vc  hgc k  jknbbjjdvbnkdmbjmhnfkdmwswxfcgvj dh bv

      for piece in self.knight_list2:
        print("1670690671")
        if curent_holding_vheese == piece:
          tree_heartX = cheese_list[piece][3][0] + 2
          tree_heartY = cheese_list[piece][3][1] + 1
          posible_moves = []
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          tree_heartX = cheese_list[piece][3][0] + 1
          tree_heartY = cheese_list[piece][3][1] + 2
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          tree_heartX = cheese_list[piece][3][0] - 2
          tree_heartY = cheese_list[piece][3][1] + 1
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          tree_heartX = cheese_list[piece][3][0] - 1
          tree_heartY = cheese_list[piece][3][1] + 2
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          tree_heartX = cheese_list[piece][3][0] + 2
          tree_heartY = cheese_list[piece][3][1] - 1
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          tree_heartX = cheese_list[piece][3][0] + 1
          tree_heartY = cheese_list[piece][3][1] - 2
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          tree_heartX = cheese_list[piece][3][0] - 1
          tree_heartY = cheese_list[piece][3][1] - 2
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          tree_heartX = cheese_list[piece][3][0] - 2
          tree_heartY = cheese_list[piece][3][1] - 1
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          tree_heartX = cheese_list[piece][3][0] + 2+2
          tree_heartY = cheese_list[piece][3][1] + 1+1
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          tree_heartX = cheese_list[piece][3][0] + 1+1
          tree_heartY = cheese_list[piece][3][1] + 2+2
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          tree_heartX = cheese_list[piece][3][0] - 2-2
          tree_heartY = cheese_list[piece][3][1] + 1+1
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          tree_heartX = cheese_list[piece][3][0] - 1-1
          tree_heartY = cheese_list[piece][3][1] + 2+2
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          tree_heartX = cheese_list[piece][3][0] + 2+2
          tree_heartY = cheese_list[piece][3][1] - 1-1
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          tree_heartX = cheese_list[piece][3][0] + 1+1
          tree_heartY = cheese_list[piece][3][1] - 2-2
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          tree_heartX = cheese_list[piece][3][0] - 1-1
          tree_heartY = cheese_list[piece][3][1] - 2-2
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          tree_heartX = cheese_list[piece][3][0] - 4
          tree_heartY = cheese_list[piece][3][1] - 2
          posible_moves.append((tree_heartX, tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1 and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          return posible_moves

      #ROOK2@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#$%^&*()))))!@#$%^&*()_@@@@@@@@@@@@@@@@@@@@@

      for piece in self.Rook_list2:
        if curent_holding_vheese==piece:
          numbers=0
          check_loop=1
          posible_moves = []
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]+(numbers)
            tree_heartY=cheese_list[piece][3][1]
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartX == 7:
              check_loop=2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            numbers=numbers+1
          numbers=0
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]-(numbers)
            tree_heartY=cheese_list[piece][3][1]
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartX == 0:
              check_loop=2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            numbers=numbers+1
          numbers=0
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]
            tree_heartY=cheese_list[piece][3][1]+(numbers)
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartY == 7:
              check_loop=2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            numbers=numbers+1
          numbers=0
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]
            tree_heartY=cheese_list[piece][3][1]-(numbers)
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartY ==0:
              check_loop=2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            #numbers=numbers+1
            numbers+=1
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]-0
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          return posible_moves
            # knight:  Ex. [1][1] -> [3][2] 6th ||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||

      for piece in self.knight_list:
        if curent_holding_vheese == piece:
          #while True:
          #WORK ON THiS NEXT TIME, REPlACE ALL OF THE CASES BELOW OF WHILE LOOP
          tree_heartX=cheese_list[piece][3][0]+2
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves=[]
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]+2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-2
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]+2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+2
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]-2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]-2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-2
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          return posible_moves

        #BISHOP2: ////////.////.c'bn,, viobfuijnxdhfnzfsdnniugiuzsbhfbnbffvhjUJGvujzgbjunhinglzbsklbhjug;jzabgenujgbzfnrjhvhj\njphiezdghdumvbnhhnsdmhnb hxbiknb vjzdkn mnfjkrzghl
      for piece in self.Bishop_list2:
        if curent_holding_vheese==piece:
          numbers=0
          posible_moves=[]
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]+(numbers)
            tree_heartY=cheese_list[piece][3][1]+(numbers*-1)
            if tree_heartX == -1 or tree_heartY ==-1  or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            posible_moves.append((tree_heartX,tree_heartY))
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            numbers=numbers+1
          numbers=0
          check_loop=1
          while check_loop==1:
            tree_heartX=cheese_list[piece][3][0]+(numbers*-1)
            tree_heartY=cheese_list[piece][3][1]+(numbers)
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartX == -1 or tree_heartY ==-1  or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
            numbers=numbers+1
          numbers=0
          check_loop=1
          while check_loop==1:
            numbers=numbers+1
            tree_heartX=cheese_list[piece][3][0]+(numbers)
            tree_heartY=cheese_list[piece][3][1]+(numbers)
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartX == -1 or tree_heartY ==-1  or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          numbers=0
          check_loop=1
          while check_loop==1:
            numbers=numbers+1
            tree_heartX=cheese_list[piece][3][0]+(numbers*-1)
            tree_heartY=cheese_list[piece][3][1]+(numbers*-1)
            posible_moves.append((tree_heartX,tree_heartY))
            if tree_heartX == -1 or tree_heartY ==-1  or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX,tree_heartY) == Piece_location:
                  check_loop=check_loop+1
                  break
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]+0
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]+0
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          return posible_moves

          # queen: Ex. [1][1] -> [0][0] 1st |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
          # bishop
      for piece in self.Queen_list2:
        if curent_holding_vheese == piece:
          numbers = 0
          posible_moves = []
          check_loop = 1
          while check_loop == 1:
            tree_heartX = cheese_list[piece][3][0] + (numbers)
            tree_heartY = cheese_list[piece][3][1] + (numbers * -1)
            if tree_heartX == -1 or tree_heartY == -1 or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX, tree_heartY) == Piece_location:
                  check_loop = check_loop + 1
                  break
            posible_moves.append((tree_heartX, tree_heartY))
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
            numbers = numbers + 1
          numbers = 0
          check_loop = 1
          while check_loop == 1:
            tree_heartX = cheese_list[piece][3][0] + (numbers * -1)
            tree_heartY = cheese_list[piece][3][1] + (numbers)
            posible_moves.append((tree_heartX, tree_heartY))
            if tree_heartX == -1 or tree_heartY == -1 or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX, tree_heartY) == Piece_location:
                  check_loop = check_loop + 1
                  break
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
            numbers = numbers + 1
          numbers = 0
          check_loop = 1
          while check_loop == 1:
            numbers = numbers + 1
            tree_heartX = cheese_list[piece][3][0] + (numbers)
            tree_heartY = cheese_list[piece][3][1] + (numbers)
            posible_moves.append((tree_heartX, tree_heartY))
            if tree_heartX == -1 or tree_heartY == -1 or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX, tree_heartY) == Piece_location:
                  check_loop = check_loop + 1
                  break
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          numbers = 0
          check_loop = 1
          while check_loop == 1:
            numbers = numbers + 1
            tree_heartX = cheese_list[piece][3][0] + (numbers * -1)
            tree_heartY = cheese_list[piece][3][1] + (numbers * -1)
            posible_moves.append((tree_heartX, tree_heartY))
            if tree_heartX == -1 or tree_heartY == -1 or tree_heartX == 8 or tree_heartY == 8:
              break
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX, tree_heartY) == Piece_location:
                  check_loop = check_loop + 1
                  break
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
          # rook
          numbers = 0
          check_loop = 1
          while check_loop == 1:
            tree_heartX = cheese_list[piece][3][0] + (numbers)
            tree_heartY = cheese_list[piece][3][1]
            posible_moves.append((tree_heartX, tree_heartY))
            if tree_heartX == 7:
              check_loop = 2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX, tree_heartY) == Piece_location:
                  check_loop = check_loop + 1
                  break
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
            numbers = numbers + 1
          numbers = 0
          check_loop = 1
          while check_loop == 1:
            tree_heartX = cheese_list[piece][3][0] - (numbers)
            tree_heartY = cheese_list[piece][3][1]
            posible_moves.append((tree_heartX, tree_heartY))
            if tree_heartX == 0:
              check_loop = 2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX, tree_heartY) == Piece_location:
                  check_loop = check_loop + 1
                  break
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
            numbers = numbers + 1
          numbers = 0
          check_loop = 1
          while check_loop == 1:
            tree_heartX = cheese_list[piece][3][0]
            tree_heartY = cheese_list[piece][3][1] + (numbers)
            posible_moves.append((tree_heartX, tree_heartY))
            if tree_heartY == 7:
              check_loop = 2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX, tree_heartY) == Piece_location:
                  check_loop = check_loop + 1
                  break
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
            numbers = numbers + 1
          numbers = 0
          check_loop = 1
          while check_loop == 1:
            tree_heartX = cheese_list[piece][3][0]
            tree_heartY = cheese_list[piece][3][1] - (numbers)
            posible_moves.append((tree_heartX, tree_heartY))
            if tree_heartY == 0:
              check_loop = 2
            for Pie in cheese_list:
              Piece_location = cheese_list[Pie][3]
              if cheese_list[Pie][1] != cheese_list[piece][1]:
                if (tree_heartX, tree_heartY) == Piece_location:
                  check_loop = check_loop + 1
                  break
            fis36yuitryuh = (tree_heartX * 110 + 360, tree_heartY * 110 + 85)
            heart = (fis36yuitryuh[0] + 35, fis36yuitryuh[1] + 35)
            window.blit(self.tree_heart, heart)
            # numbers=numbers+1
            numbers += 1
          #Knight hjjjjjjjgvdertyhgbabgkicgyhagdcgkfegvyuvgaweuuabgosucfbuj||||||||||||||||||||||||||||||||||||||||||||||||
          tree_heartX=cheese_list[piece][3][0]+2
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]+2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-2
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]+2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+2
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]-2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]-2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-2
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          return posible_moves
            # king2:    Ex. [1][1] ->[2][0] 3rd||||||||||||||||@@@@@@@@@@@@@@@@@@||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
      for piece in self.King_list2:
        if curent_holding_vheese == piece:
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves=[]
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]+0
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+2
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves.append((tree_heartX,tree_heartY))
          if tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]+2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-2
          tree_heartY=cheese_list[piece][3][1]+1
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]+2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+2
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]+1
          tree_heartY=cheese_list[piece][3][1]-2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-1
          tree_heartY=cheese_list[piece][3][1]-2
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX >-1 and tree_heartY >-1  and tree_heartX <8 and tree_heartY <8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          tree_heartX=cheese_list[piece][3][0]-2
          tree_heartY=cheese_list[piece][3][1]-1
          posible_moves.append((tree_heartX,tree_heartY))
          if  tree_heartX > -1 and tree_heartY > -1  and tree_heartX < 8 and tree_heartY < 8:
            fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
            heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
            window.blit(self.tree_heart, heart)
          return posible_moves
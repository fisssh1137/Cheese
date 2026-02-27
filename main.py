# module importations here
import pygame
import possiblemoves

pygame.init()
something="fixed"
q="q"
#by Andrew
window = pygame.display.set_mode((1920,1080))
chess_board= pygame.image.load("money_tree.webp").convert_alpha()
#by Andrew????????

heart=(99999,-100999900)
#chess pieces
possiblemoves = possiblemoves.Possiblemoves()
QUIT_X=0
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
PKING = 19


blackBishop= pygame.image.load("blackBishop.svg").convert_alpha()
whiteBishop= pygame.image.load("whiteBishop.svg").convert_alpha()
blackKing= pygame.image.load("blackKing.svg").convert_alpha()
whiteKing= pygame.image.load("whiteKing.svg").convert_alpha()
whitePawn= pygame.image.load("whitePawn.svg").convert_alpha()
whiteKnight= pygame.image.load("whiteKnight.svg").convert_alpha()
blackPawn= pygame.image.load("blackPawn.png").convert_alpha()
blackKnight= pygame.image.load("blackKnight.svg").convert_alpha()
whiteQueen= pygame.image.load("whiteQueen.svg").convert_alpha()
blackQueen= pygame.image.load("blackQueen.svg").convert_alpha()
blackRook= pygame.image.load("blackRook.svg").convert_alpha()
whiteBishop2= pygame.image.load("whiteBishop2.png").convert_alpha()
whiteKing2= pygame.image.load("whiteKing2.png").convert_alpha()
whiteKnight2= pygame.image.load("whiteKnight2.png").convert_alpha()
whiteQueen2= pygame.image.load("whiteQueen2.png").convert_alpha()
whiteRook2= pygame.image.load("whiteRook2.png").convert_alpha()
whiteRook= pygame.image.load("whiteRook.svg").convert_alpha()
blackBishop2= pygame.image.load("blackBishop2.png").convert_alpha()
blackKing2= pygame.image.load("blackKing2.png").convert_alpha()
blackKnight2= pygame.image.load("blackKnight2.png").convert_alpha()
blackQueen2= pygame.image.load("blackQueen2.png").convert_alpha()
blackRook2= pygame.image.load("blackRook2.png").convert_alpha()
worm= pygame.image.load("fidddh.jpeg").convert_alpha()

current_turn ="white"

#1125
# 800 x 533
# 1600 x 1066
worm = pygame.transform.scale(worm, (1250,1250))
chess_board = pygame.transform.scale(chess_board, (1250,1250))
blackBishop = pygame.transform.scale(blackBishop, (90,90))
whiteBishop = pygame.transform.scale(whiteBishop, (90,90))
blackKing = pygame.transform.scale(blackKing, (90,90))
whiteKing = pygame.transform.scale(whiteKing, (90,90))
whitePawn = pygame.transform.scale(whitePawn, (90,90))
whiteKnight = pygame.transform.scale(whiteKnight, (90,90))
blackPawn = pygame.transform.scale(blackPawn, (90,90))
blackKnight = pygame.transform.scale(blackKnight, (90,90))
whiteQueen = pygame.transform.scale(whiteQueen, (90,90))
blackQueen = pygame.transform.scale(blackQueen, (90,90))
blackRook = pygame.transform.scale(blackRook, (90,90))
whiteBishop2 = pygame.transform.scale(whiteBishop2, (90,90))
whiteKing2 = pygame.transform.scale(whiteKing2, (90,90))
whiteKnight2 = pygame.transform.scale(whiteKnight2, (90,90))
whiteQueen2 = pygame.transform.scale(whiteQueen2, (90,90))
whiteRook2 = pygame.transform.scale(whiteRook2, (90,90))
whiteRook = pygame.transform.scale(whiteRook, (90,90))
blackBishop2 = pygame.transform.scale(blackBishop2, (90,90))
blackKing2 = pygame.transform.scale(blackKing2, (90,90))
blackKnight2 = pygame.transform.scale(blackKnight2, (90,90))
blackQueen2 = pygame.transform.scale(blackQueen2, (90,90))
blackRook2 = pygame.transform.scale(blackRook2, (90,90))
running = True

blackBishop_hitbox_left = blackBishop.get_rect()
blackBishop_hitbox_left.center = (635, 140)
blackBishop_hitbox_right = blackBishop.get_rect()
blackBishop_hitbox_right.center = (965, 140)
#blackBishop = Black bishop
whiteBishop_hitbox_left = whiteBishop.get_rect()
whiteBishop_hitbox_left.center= (635,910)
whiteBishop_hitbox_right = whiteBishop.get_rect()
whiteBishop_hitbox_right.center=(965,910)
#whiteBishop = white bishop
blackKing_hitbox = blackKing.get_rect()
blackKing_hitbox.center= (855, 140)
# blackKing = black king
whiteKing_hitbox = whiteKing.get_rect()
whiteKing_hitbox.center= (855, 910)
# whiteKing = white king
whitePawn_hitbox1= whitePawn.get_rect()
whitePawn_hitbox1.center=(415, 790)
whitePawn_hitbox2= whitePawn.get_rect()
whitePawn_hitbox2.center=(525, 790)
whitePawn_hitbox3= whitePawn.get_rect()
whitePawn_hitbox3.center=(635, 790)
whitePawn_hitbox4= whitePawn.get_rect()
whitePawn_hitbox4.center=(745, 790)
whitePawn_hitbox5= whitePawn.get_rect()
whitePawn_hitbox5.center=(855, 790)
whitePawn_hitbox6= whitePawn.get_rect()
whitePawn_hitbox6.center=(965, 790)
whitePawn_hitbox7= whitePawn.get_rect()
whitePawn_hitbox7.center=(1075, 790)
whitePawn_hitbox8= whitePawn.get_rect()
whitePawn_hitbox8.center=(1185, 790)
# whitePawn = white Pawn
whiteKnight_hitbox_left = whiteKnight.get_rect()
whiteKnight_hitbox_left.center =(525, 910)
whiteKnight_hitbox_right = whiteKnight.get_rect()
whiteKnight_hitbox_right.center =(1075, 910)
#whiteKnight = white knight
blackKnight_hitbox_left = blackKnight.get_rect()
blackKnight_hitbox_left.center =(525, 140)
blackKnight_hitbox_right = blackKnight.get_rect()
blackKnight_hitbox_right.center=(1075, 140)
blackKnight_hitbox1 = blackKnight.get_rect()
blackKnight_hitbox1.center =(10000000, 100)
blackKnight_hitbox2 = blackKnight.get_rect()
blackKnight_hitbox2.center =(10000000, 200)
blackKnight_hitbox3 = blackKnight.get_rect()
blackKnight_hitbox3.center =(10000000, 300)
blackKnight_hitbox4 = blackKnight.get_rect()
blackKnight_hitbox4.center =(10000000, 400)
blackKnight_hitbox5 = blackKnight.get_rect()
blackKnight_hitbox5.center =(10000000, 500)
blackKnight_hitbox6 = blackKnight.get_rect()
blackKnight_hitbox6.center =(10000000, 600)
blackKnight_hitbox7 = blackKnight.get_rect()
blackKnight_hitbox7.center =(10000000, 700)
blackKnight_hitbox8 = blackKnight.get_rect()
blackKnight_hitbox8.center =(10000000, 800)
#blackKnight = black knight

whiteQueen_hitbox = whiteQueen.get_rect()
whiteQueen_hitbox.center =(745, 910)
# whiteQueen = white queen
blackQueen_hitbox = blackQueen.get_rect()
blackQueen_hitbox.center =(745, 140)
# blackQueen = black queen
blackPawn_hitbox1 = blackPawn.get_rect()
blackPawn_hitbox1.center =(415, 250)
blackPawn_hitbox2 = blackPawn.get_rect()
blackPawn_hitbox2.center =(525, 250)
blackPawn_hitbox3 = blackPawn.get_rect()
blackPawn_hitbox3.center =(635, 250)
blackPawn_hitbox4 = blackPawn.get_rect()
blackPawn_hitbox4.center =(745, 250)
blackPawn_hitbox5 = blackPawn.get_rect()
blackPawn_hitbox5.center=(855, 250)
blackPawn_hitbox6 = blackPawn.get_rect()
blackPawn_hitbox6.center = (965, 250)
blackPawn_hitbox7 = blackPawn.get_rect()
blackPawn_hitbox7.center =  (1075, 250)
blackPawn_hitbox8 = blackPawn.get_rect()
blackPawn_hitbox8.center =(1185, 250)
# blackPawn = black Pawn
blackRook_hitbox_left = blackRook.get_rect()
blackRook_hitbox_left.center =(415, 140)
blackRook_hitbox_right = blackRook.get_rect()
blackRook_hitbox_right.center =(1185, 140)
# blackRook = black rook
whiteRook_hitbox_left = whiteRook.get_rect()
whiteRook_hitbox_left.center = (415, 910)
whiteRook_hitbox_right = whiteRook.get_rect()
whiteRook_hitbox_right.center =(1185, 910)
# whiteRook = white rook

#10/10 surprise PBJ in my crust!!!! =) (idk what that means)
# LOGIC FOR HOW PIECES CAN  MOVE LEGALLY
#def check_legal_movement(current_cheese_pos, fish):
  # Pawn
#  if

#1: after you let go of the piece, before you change the currently holding cheese check all the pieces in the piece list in a loop
#2: compare them all to the location you dropped your piece, if they match.
#3: if they do, delete the piece that isn't your currently_holding piece that was on the same spot and pass the turn
is_holding_cheese=False
current_holding_cheese = ""
#Alfredo_Sauce = cheese_listcheese_listcheese_listcheese_listcheese_listcheese_listcheese_listcheese_list cheese_listcheese_listcheese_listcheese_listcheese_listcheese_listcheese_listcheese_listcheese_listcheese_listcheese_listcheese_list =
#white_cheese_dict ={"Blue Cheese": ()}
#black_cheese_dict = []
cheese_list = {"blackBishop_hitbox_left": [(590, 85), blackBishop_hitbox_left, "black",(2,0),BISHOP,blackBishop],
               "blackBishop_hitbox_right": [(920, 85),blackBishop_hitbox_right, "black",(5,0),BISHOP,blackBishop],
               "whiteBishop_hitbox_left": [(590, 855),whiteBishop_hitbox_left,"white",(2,7),BISHOP,whiteBishop],
               "whiteBishop_hitbox_right": [(920, 855),whiteBishop_hitbox_right,"white",(5,7),BISHOP,whiteBishop],
               "blackKing_hitbox": [(810, 85),blackKing_hitbox,"black",(4,0),KING,blackKing],
               "whiteKing_hitbox": [(810, 855),whiteKing_hitbox,"white",(4,7),KING,whiteKing],
               "whitePawn_hitbox1": [(370, 745),whitePawn_hitbox1,"white",(0,6),WHITE_PAWN_FRESH,whitePawn],
               "whitePawn_hitbox2": [(480, 745),whitePawn_hitbox2,"white",(1,6),WHITE_PAWN_FRESH,whitePawn],
               "whitePawn_hitbox3": [(590, 745),whitePawn_hitbox3,"white",(2,6),WHITE_PAWN_FRESH,whitePawn],
               "whitePawn_hitbox4": [(700, 745),whitePawn_hitbox4,"white",(3,6),WHITE_PAWN_FRESH,whitePawn],
               "whitePawn_hitbox5": [(810, 745),whitePawn_hitbox5,"white",(4,6),WHITE_PAWN_FRESH,whitePawn],
               "whitePawn_hitbox6": [(920, 745),whitePawn_hitbox6,"white",(5,6),WHITE_PAWN_FRESH,whitePawn],
               "whitePawn_hitbox7": [(1030, 745),whitePawn_hitbox7,"white",(6,6),WHITE_PAWN_FRESH,whitePawn],
               "whitePawn_hitbox8": [(1140, 745),whitePawn_hitbox8,"white",(7,6),WHITE_PAWN_FRESH,whitePawn],
               "whiteKnight_hitbox_left": [(480, 855),whiteKnight_hitbox_left,"white",(1,7),KNIGHT,whiteKnight],
               "whiteKnight_hitbox_right": [(1030, 855),whiteKnight_hitbox_right,"white",(6,7),KNIGHT,whiteKnight],
               "whiteKnight_hitbox1": [None,None,"white",None,IMMORTAL,whiteKnight],
               "whiteKnight_hitbox2": [None,None,"white",None,IMMORTAL,whiteKnight],
               "whiteKnight_hitbox3": [None,None,"white",None,IMMORTAL,whiteKnight],
               "whiteKnight_hitbox4": [None,None,"white",None,IMMORTAL,whiteKnight],
               "whiteKnight_hitbox5": [None,None,"white",None,IMMORTAL,whiteKnight],
               "whiteKnight_hitbox6": [None,None,"white",None,IMMORTAL,whiteKnight],
               "whiteKnight_hitbox7": [None,None,"white",None,IMMORTAL,whiteKnight],
               "whiteKnight_hitbox8": [None,None,"white",None,IMMORTAL,whiteKnight],
               "blackKnight_hitbox_left": [(480, 85),blackKnight_hitbox_left,"black",(1,0),KNIGHT,blackKnight],
               "blackKnight_hitbox_right": [(1030, 85),blackKnight_hitbox_right,"black",(6,0),KNIGHT,blackKnight],
               "blackKnight_hitbox1": [None,None,"black",None,IMMORTAL,blackKnight],
               "blackKnight_hitbox2": [None,None,"black",None,IMMORTAL,blackKnight],
               "blackKnight_hitbox3": [None,None,"black",None,IMMORTAL,blackKnight],
               "blackKnight_hitbox4": [None,None,"black",None,IMMORTAL,blackKnight],
               "blackKnight_hitbox5": [None,None,"black",None,IMMORTAL,blackKnight],
               "blackKnight_hitbox6": [None,None,"black",None,IMMORTAL,blackKnight],
               "blackKnight_hitbox7": [None,None,"black",None,IMMORTAL,blackKnight],
               "blackKnight_hitbox8": [None,None,"black",None,IMMORTAL,blackKnight],
               "whiteQueen_hitbox": [(700, 855),whiteQueen_hitbox,"white",(3,7),QUEEN,whiteQueen],
               "whiteQueen_hitbox1": [None,None,"white",None,IMMORTAL,whiteQueen],
               "whiteQueen_hitbox2": [None,None,"white",None,IMMORTAL,whiteQueen],
               "whiteQueen_hitbox3": [None,None,"white",None,IMMORTAL,whiteQueen],
               "whiteQueen_hitbox4": [None,None,"white",None,IMMORTAL,whiteQueen],
               "whiteQueen_hitbox5": [None,None,"white",None,IMMORTAL,whiteQueen],
               "whiteQueen_hitbox6": [None,None,"white",None,IMMORTAL,whiteQueen],
               "whiteQueen_hitbox7": [None,None,"white",None,IMMORTAL,whiteQueen],
               "whiteQueen_hitbox8": [None,None,"white",None,IMMORTAL,whiteQueen],
               "blackQueen_hitbox": [(700, 85),blackQueen_hitbox,"black",(3,0),QUEEN,blackQueen],
               "blackQueen_hitbox1": [None,None,"black",None,IMMORTAL,blackQueen],
               "blackQueen_hitbox2": [None,None,"black",None,IMMORTAL,blackQueen],
               "blackQueen_hitbox3": [None,None,"black",None,IMMORTAL,blackQueen],
               "blackQueen_hitbox4": [None,None,"black",None,IMMORTAL,blackQueen],
               "blackQueen_hitbox5": [None,None,"black",None,IMMORTAL,blackQueen],
               "blackQueen_hitbox6": [None,None,"black",None,IMMORTAL,blackQueen],
               "blackQueen_hitbox7": [None,None,"black",None,IMMORTAL,blackQueen],
               "blackQueen_hitbox8": [None,None,"black",None,IMMORTAL,blackQueen],
               "blackPawn_hitbox1": [(370, 195),blackPawn_hitbox1,"black",(0,1),BLACK_PAWN_FRESH,blackPawn],
               "blackPawn_hitbox2": [(480, 195),blackPawn_hitbox2,"black",(1,1),BLACK_PAWN_FRESH,blackPawn],
               "blackPawn_hitbox3": [(590, 195),blackPawn_hitbox3,"black",(2,1),BLACK_PAWN_FRESH,blackPawn],
               "blackPawn_hitbox4": [(700, 195),blackPawn_hitbox4,"black",(3,1),BLACK_PAWN_FRESH,blackPawn],
               "blackPawn_hitbox5": [(810, 195),blackPawn_hitbox5,"black",(4,1),BLACK_PAWN_FRESH,blackPawn],
               "blackPawn_hitbox6": [(920, 195),blackPawn_hitbox6,"black",(5,1),BLACK_PAWN_FRESH,blackPawn],
               "blackPawn_hitbox7": [(1030, 195),blackPawn_hitbox7,"black",(6,1),BLACK_PAWN_FRESH,blackPawn],
               "blackPawn_hitbox8": [(1140, 195),blackPawn_hitbox8,"black",(7,1),BLACK_PAWN_FRESH,blackPawn],
               "blackRook_hitbox_left": [(370, 85),blackRook_hitbox_left,"black",(0,0),ROOK,blackRook],
               "blackRook_hitbox_right": [(1140, 85),blackRook_hitbox_right,"black",(7,0),ROOK,blackRook],
               "whiteRook_hitbox_left": [(370, 855),whiteRook_hitbox_left,"white",(0,7),ROOK,whiteRook],
               "whiteRook_hitbox_right": [(1140, 855),whiteRook_hitbox_right,"white",(7,7),ROOK,whiteRook],
               "whiteBishop2_left": [None,None,"white",None,IMMORTAL,whiteBishop2],
               "whiteBishop2_right": [None,None,"white",None,IMMORTAL,whiteBishop2],
               "whiteKing2": [None,None,"white",None,IMMORTAL,whiteKing2],
               "whiteKnight2_left": [None,None,"white",None,IMMORTAL,whiteKnight2],
               "whiteKnight2_right": [None,None,"white",None,IMMORTAL,whiteKnight2],
               "whiteQueen2": [None,None,"white",None,IMMORTAL,whiteQueen2],
               "whiteRook2_left": [None,None,"white",None,IMMORTAL,whiteRook2],
               "whiteRook2_right": [None,None,"white",None,IMMORTAL,whiteRook2],
               "blackBishop2_right" : [None,None,"black",None,IMMORTAL,blackBishop2],
               "blackBishop2_left" : [None,None,"black",None,IMMORTAL,blackBishop2],
               "blackKing2": [None,None,"black",None,IMMORTAL,blackKing2],
               "blackKnight2_right": [None,None,"black",None,IMMORTAL,blackKnight2],
               "blackKnight2_left": [None,None,"black",None,IMMORTAL,blackKnight2],
               "blackQueen2": [None,None,"black",None,IMMORTAL,blackQueen2],
               "blackRook2_right": [None,None,"black",None,IMMORTAL,blackRook2],
               "blackRook2_left": [None,None,"black",None,IMMORTAL,blackRook2] }
past_current_cheese_pos = (100000,10000000)


#forever loop
while True:
  window.fill((255,255,255))
  window.blit(chess_board, (175, -100))
  for event in pygame.event.get():
    if event.type == pygame.MOUSEBUTTONDOWN:
      pos = pygame.mouse.get_pos()
      #CONTINUE WORK HERE, CHANGE ALL BELOW

      for ahhah in cheese_list:
        if cheese_list[ahhah][0] and cheese_list[ahhah][1] and cheese_list[ahhah][3] and cheese_list[ahhah][1].collidepoint(pos) and current_turn == cheese_list[ahhah][2] and ahhah in cheese_list:
          is_holding_cheese = True
          current_holding_cheese = ahhah
          past_current_cheese_pos=cheese_list[current_holding_cheese][0]

    if is_holding_cheese == True:
      moves_of_____=possiblemoves.calculate_possible_moves(window, cheese_list, current_holding_cheese)
    if event.type == pygame.MOUSEBUTTONUP:
      if is_holding_cheese==True:
        current_cheese_pos = pygame.mouse.get_pos()
        print(current_holding_cheese)
        print(cheese_list[current_holding_cheese])
        print(moves_of_____)
        print(possiblemoves.calculate_possible_moves(window,cheese_list,current_holding_cheese))
        if current_cheese_pos[0] > 370 and current_cheese_pos[1] > 95  and current_cheese_pos[0] < 1200 and current_cheese_pos[1] <1250:
          is_holding_cheese=False
          false_move = True
          current_cheese_pos = ((current_cheese_pos[0] - (110) / 2) + 15), ((current_cheese_pos[1] - (110)/ 2) + 5)
          current_cheese_po = pygame.mouse.get_pos()
          current_cheese_po = ((current_cheese_po[0] - 360) // 110, (current_cheese_po[1] - 92) // 110)
          for move in moves_of_____:
            if current_cheese_po == move:
              cheese_list[current_holding_cheese][0] =past_current_cheese_pos
              cheese_list[current_holding_cheese][1].center = (past_current_cheese_pos[0] + 50,past_current_cheese_pos[1] + 50)
              false_move=False
          if false_move == False:
            cheese_list[current_holding_cheese][3] = current_cheese_po
          current_cheese_po = (current_cheese_po[0] *110+370, current_cheese_po[1]*110+85)

          #prinnt(current_cheese_pos)(0,572)
          # below is the visual image of the piece
          if false_move == False:
            cheese_list[current_holding_cheese][0] = (current_cheese_po)
          # below is the hitbox
          if false_move == False:
            cheese_list[current_holding_cheese][1].center = (current_cheese_po[0] + 50,current_cheese_po[1] + 50)

          if current_turn=="black" and cheese_list[current_holding_cheese][0] != past_current_cheese_pos and false_move == False:
            current_turn="white"

          elif current_turn=="white" and cheese_list[current_holding_cheese][0] != past_current_cheese_pos and false_move == False:
            current_turn="black"

          cheese_to_delete = []
          if false_move == False:
            for item in cheese_list:
              #white pawn
              if cheese_list[item][4] == 1 and cheese_list[item][3][1]==0:
                whiteQueen_hitbox= "whiteQueen_hitbox"+item[-1:]
                hitbox = whiteKnight.get_rect()
                hitbox.center = (cheese_list[item][0][0],cheese_list[item][0][1]+45-90)
                cheese_list[whiteQueen_hitbox][0]= (cheese_list[item][0][0]-45,cheese_list[item][0][1]-90)
                cheese_list[whiteQueen_hitbox][1]= hitbox
                cheese_list[whiteQueen_hitbox][3]= cheese_list[item][3]

                whiteKnight_hitbox= "whiteKnight_hitbox"+item[-1:]
                hitbox = whiteKnight.get_rect()
                hitbox.center = (cheese_list[item][0][0]+45+45,cheese_list[item][0][1]+45-90)
                cheese_list[whiteKnight_hitbox][0]= (cheese_list[item][0][0]+45,cheese_list[item][0][1]-90)
                cheese_list[whiteKnight_hitbox][1]= hitbox
                cheese_list[whiteKnight_hitbox][3]= cheese_list[item][3]
                cheese_to_delete.append(item)
              #black pawn
              if cheese_list[item][4] == 3 and cheese_list[item][3][1]==7:
                blackQueen_hitbox= "blackQueen_hitbox"+item[-1:]
                hitbox = blackKnight.get_rect()
                hitbox.center = (cheese_list[item][0][0],cheese_list[item][0][1]+45-90)
                cheese_list[blackQueen_hitbox][0]= (cheese_list[item][0][0]-45,cheese_list[item][0][1]-90)
                cheese_list[blackQueen_hitbox][1]= hitbox
                cheese_list[blackQueen_hitbox][3]= cheese_list[item][3]

                blackKnight_hitbox= "blackKnight_hitbox"+item[-1:]
                hitbox = blackKnight.get_rect()
                hitbox.center = (cheese_list[item][0][0]+45+45,cheese_list[item][0][1]+45-90)
                cheese_list[blackKnight_hitbox][0]= (cheese_list[item][0][0]+45,cheese_list[item][0][1]-90)
                cheese_list[blackKnight_hitbox][1]= hitbox
                cheese_list[blackKnight_hitbox][3]= cheese_list[item][3]
                cheese_to_delete.append(item)
              #white bishop
              if cheese_list[item][4] == BISHOP and cheese_list[item][3][1]==0 and cheese_list[item][2]=="white":
                if item[-2:]=="ft":
                  BISHOPPPPPPPPPPP="whiteBishop2_left"
                else:
                  BISHOPPPPPPPPPPP = "whiteBishop2_right"
                hitbox = blackKnight.get_rect()
                hitbox.center = (cheese_list[item][0][0]+45,cheese_list[item][0][1]+45)
                cheese_list[BISHOPPPPPPPPPPP][0]= (cheese_list[item][0][0],cheese_list[item][0][1])
                cheese_list[BISHOPPPPPPPPPPP][1]= hitbox
                cheese_list[BISHOPPPPPPPPPPP][3]= cheese_list[item][3]
                cheese_to_delete.append(item)
              #black bishop
              if cheese_list[item][4] == BISHOP and cheese_list[item][3][1]==7 and cheese_list[item][2]=="black":
                if item[-2:]=="ft":
                  BISHOPPPPPPPPPPP="blackBishop2_left"
                else:
                  BISHOPPPPPPPPPPP = "blackBishop2_right"
                hitbox = blackKnight.get_rect()
                hitbox.center = (cheese_list[item][0][0]+45,cheese_list[item][0][1]+45)
                cheese_list[BISHOPPPPPPPPPPP][0]= (cheese_list[item][0][0],cheese_list[item][0][1])
                cheese_list[BISHOPPPPPPPPPPP][1]= hitbox
                cheese_list[BISHOPPPPPPPPPPP][3]= cheese_list[item][3]
                cheese_to_delete.append(item)

              #white knight
              if cheese_list[item][4] == KNIGHT and cheese_list[item][3][1]==0 and cheese_list[item][2]=="white":
                if item[-2:]=="ft":
                  BISHOPPPPPPPPPKKKKKKNIGHTTTTTTTTTTTTTTTTTTTTTTTPP="whiteKnight2_left"
                else:
                  BISHOPPPPPPPPPKKKKKKNIGHTTTTTTTTTTTTTTTTTTTTTTTTPP = "whiteKnight2_right"
                hitbox = blackKnight.get_rect()
                hitbox.center = (cheese_list[item][0][0]+45,cheese_list[item][0][1]+45)
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTTTTTTTTTTTTTTTTTTTTTPP][0]= (cheese_list[item][0][0],cheese_list[item][0][1])
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTTTTTTTTTTTTTTTTTTTTTPP][1]= hitbox
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTTTTTTTTTTTTTTTTTTTTTPP][3]= cheese_list[item][3]
                cheese_to_delete.append(item)
              #black bishop
              if cheese_list[item][4] == KNIGHT and cheese_list[item][3][1]==7 and cheese_list[item][2]=="black":
                if item[-2:]=="ft":
                  BISHOPPPPPPPPPKKKKKKNIGHTTTTTTTTTTTTTTTTTTTTTTTTPP="blackKnight2_left"
                else:
                  BISHOPPPPPPPPPKKKKKKNIGHTTTTTTTTTTTTTTTTTTTTTTTTPP = "blackKnight2_right"
                hitbox = blackKnight.get_rect()
                hitbox.center = (cheese_list[item][0][0]+45,cheese_list[item][0][1]+45)
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTTTTTTTTTTTTTTTTTTTTTPP][0]= (cheese_list[item][0][0],cheese_list[item][0][1])
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTTTTTTTTTTTTTTTTTTTTTPP][1]= hitbox
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTTTTTTTTTTTTTTTTTTTTTPP][3]= cheese_list[item][3]
                cheese_to_delete.append(item)

              #white ROOK
              if cheese_list[item][4] == ROOK and cheese_list[item][3][1]==0 and cheese_list[item][2]=="white":
                if item[-2:]=="ft":
                  BISHOPPPPPPPPPKKKKKKNIGHTTTTROOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP="whiteRook2_left"
                else:
                  BISHOPPPPPPPPPKKKKKKNIGHTTTTROOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP = "whiteRook2_right"
                hitbox = blackKnight.get_rect()
                hitbox.center = (cheese_list[item][0][0]+45,cheese_list[item][0][1]+45)
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTROOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP][0]= (cheese_list[item][0][0],cheese_list[item][0][1])
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTROOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP][1]= hitbox
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTROOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP][3]= cheese_list[item][3]
                cheese_to_delete.append(item)
              #black rook
              if cheese_list[item][4] == ROOK and cheese_list[item][3][1]==7 and cheese_list[item][2]=="black":
                if item[-2:]=="ft":
                  BISHOPPPPPPPPPKKKKKKNIGHTTTTROOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP="blackRook2_left"
                else:
                  BISHOPPPPPPPPPKKKKKKNIGHTTTTROOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP = "blackRook2_right"
                hitbox = blackKnight.get_rect()
                hitbox.center = (cheese_list[item][0][0]+45,cheese_list[item][0][1]+45)
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTROOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP][0]= (cheese_list[item][0][0],cheese_list[item][0][1])
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTROOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP][1]= hitbox
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTROOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP][3]= cheese_list[item][3]
                cheese_to_delete.append(item)

              #white Queen
              if cheese_list[item][4] == QUEEN and cheese_list[item][3][1]==0 and cheese_list[item][2]=="white":
                BISHOPPPPPPPPPKKKKKKNIGHTTTTRQueeeeeeeeeeeeeeeeeeenOOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP="whiteQueen2"
                hitbox = blackKnight.get_rect()
                hitbox.center = (cheese_list[item][0][0]+45,cheese_list[item][0][1]+45)
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTRQueeeeeeeeeeeeeeeeeeenOOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP][0]= (cheese_list[item][0][0],cheese_list[item][0][1])
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTRQueeeeeeeeeeeeeeeeeeenOOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP][1]= hitbox
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTRQueeeeeeeeeeeeeeeeeeenOOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP][3]= cheese_list[item][3]
                cheese_to_delete.append(item)
              #black Queen
              if cheese_list[item][4] == QUEEN and cheese_list[item][3][1]==7 and cheese_list[item][2]=="black":
                BISHOPPPPPPPPPKKKKKKNIGHTTTTRQueeeeeeeeeeeeeeeeeeenOOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP="blackQueen2"
                hitbox = blackKnight.get_rect()
                hitbox.center = (cheese_list[item][0][0]+45,cheese_list[item][0][1]+45)
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTRQueeeeeeeeeeeeeeeeeeenOOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP][0]= (cheese_list[item][0][0],cheese_list[item][0][1])
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTRQueeeeeeeeeeeeeeeeeeenOOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP][1]= hitbox
                cheese_list[BISHOPPPPPPPPPKKKKKKNIGHTTTTRQueeeeeeeeeeeeeeeeeeenOOOOOOOOOOOOOOOOOOOOOOOOOOOOKTTTTTTTTTTTTTTTTTTTTPP][3]= cheese_list[item][3]
                cheese_to_delete.append(item)

              #white kimng
              if cheese_list[item][4] == KING and cheese_list[item][3][1]==0 and cheese_list[item][2]=="white":
                MR_dot_K="whiteKing2"
                hitbox = blackKnight.get_rect()
                hitbox.center = (cheese_list[item][0][0]+45,cheese_list[item][0][1]+45)
                cheese_list[MR_dot_K][0]= (cheese_list[item][0][0],cheese_list[item][0][1])
                cheese_list[MR_dot_K][1]= hitbox
                cheese_list[MR_dot_K][3]= cheese_list[item][3]
                cheese_list[item][4]=PKING
                cheese_to_delete.append(item)
              #black king
              if cheese_list[item][4] == KING and cheese_list[item][3][1]==7 and cheese_list[item][2]=="black":
                MR_dot_K="blackKing2"
                hitbox = blackKnight.get_rect()
                hitbox.center = (cheese_list[item][0][0]+45,cheese_list[item][0][1]+45)
                cheese_list[MR_dot_K][0]= (cheese_list[item][0][0],cheese_list[item][0][1])
                cheese_list[MR_dot_K][1]= hitbox
                cheese_list[MR_dot_K][3]= cheese_list[item][3]
                cheese_list[item][4]=PKING
                cheese_to_delete.append(item)



              if cheese_list[item][3] == cheese_list[current_holding_cheese][3] and item != current_holding_cheese and cheese_list[item][4] != IMMORTAL:
                cheese_to_delete.append(item)
              if cheese_list[item][4] == P_QUEEN_S or cheese_list[item][4] == P_KNIGHT_S:
                if cheese_list[item][5]==blackKnight or cheese_list[item][5]==whiteKnight:
                  cheese_list[item][4] = P_KNIGHT
                if cheese_list[item][5]==blackQueen or cheese_list[item][5]==whiteQueen:
                  cheese_list[item][4] = P_QUEEN
            for item in cheese_list:
              if cheese_list[item][4] == IMMORTAL and cheese_list[item][0] != None:
                if cheese_list[item][5]==blackKnight or cheese_list[item][5]==whiteKnight:
                  cheese_list[item][4] = P_KNIGHT_S
                if cheese_list[item][5]==blackQueen or cheese_list[item][5]==whiteQueen:
                  cheese_list[item][4] = P_QUEEN_S
                  if current_turn == "black":
                    current_turn = "white"
                  else:
                    current_turn = "black"

            if cheese_to_delete:
              for cheesuyjghdthe_to_delete in cheese_to_delete:
                if cheese_list[cheesuyjghdthe_to_delete][4] == KING or cheese_list[cheesuyjghdthe_to_delete][4] == KING2:
                  exit()
                else:
                  del (cheese_list[cheesuyjghdthe_to_delete])

              for item in cheese_list:
                print("A")
                print(item)
                print(cheese_list[item])
                if cheese_list[item][4] == IMMORTAL and cheese_list[item][0] != None:
                  if cheese_list[item][5] == whiteBishop2 or cheese_list[item][5] == blackBishop2:
                    cheese_list[item][4] = BISHOP2
                  if cheese_list[item][5] == whiteKnight2 or cheese_list[item][5] == blackKnight2:
                    cheese_list[item][4] = KNIGHT2
                  if cheese_list[item][5] == whiteRook2 or cheese_list[item][5] == blackRook2:
                    cheese_list[item][4] = ROOK2
                  if cheese_list[item][5] == whiteQueen2 or cheese_list[item][5] == blackQueen2:
                    cheese_list[item][4] = QUEEN2
                  if cheese_list[item][5] == whiteKing2 or cheese_list[item][5] == blackKing2:
                    cheese_list[item][4] = KING2
                print(cheese_list[item])





    #  pos = pygame.mouse.get_pos()
    # IME
#blackKnight2_right
#[(480, 855), <rect(480, 855, 90, 90)>, 'black', (1, 7), 9, <Surface(90x90x32 SW)>]
#[(480, 855), <rect(480, 855, 90, 90)>, 'black', (1, 7), 15, <Surface(90x90x32 SW)>]
#A
#blackKnight2_left
#[None, None, 'black', None, 9, <Surface(90x90x32 SW)>]
#[None, None, 'black', None, 9, <Surface(90x90x32 SW)>]
#A

#blackKnight2_right
#[(480, 855), <rect(480, 855, 90, 90)>, 'black', (1, 7), 9, <Surface(90x90x32 SW)>]
#[(480, 855), <rect(480, 855, 90, 90)>, 'black', (1, 7), 15, <Surface(90x90x32 SW)>]
#A
#blackKnight2_left
#[None, None, 'black', None, 9, <Surface(90x90x32 SW)>]
#[None, None, 'black', None, 9, <Surface(90x90x32 SW)>]
#A


  current_cheese_pos = pygame.mouse.get_pos()
  current_cheese_pos = ((current_cheese_pos[0]-(110)/2)+15), ((current_cheese_pos[1]-(110)/2)+5)
  #prinnt(current_cheese_pos)
  current_cheese_po = pygame.mouse.get_pos()
  current_cheese_po = (((current_cheese_po[0] - 360)+110)//110, ((current_cheese_po[1] - 92)+110)//110)
 #prinnt(current_cheese_po)


#chess squares(x580,y92, 110 by 110 )
  #prinnt(blackBishop, cheese_list["blackBishop_hitbox_left"])
  #cheese_list["blackBishop_hitbox_left"] != (735,100)

  for ahhah in cheese_list:
    if is_holding_cheese == True:
      if current_holding_cheese == ahhah:
        window.blit(cheese_list[ahhah][5], current_cheese_pos)
      else:
        if cheese_list[ahhah][1]:
          window.blit(cheese_list[ahhah][5],cheese_list[ahhah][0])
    else:
      if cheese_list[ahhah][1]:
        window.blit(cheese_list[ahhah][5], cheese_list[ahhah][0])


    if event.type == pygame.QUIT:
      window.blit(worm, (250, -200))


  #window.blit(whiteBishop2, (595, 950))
  #window.blit(whiteBishop2, (925, 950))
  #window.blit(whiteKing2, (815, 950))
  #window.blit(whiteKnight2, (1035, 950))
  #window.blit(whiteKnight2, (500, 950))
  #window.blit(whiteQueen2, (705, 950))
  #window.blit(whiteRook2, (375, 950))
  #window.blit(whiteRook2, (1145, 950))

  #window.blit(blackBishop2, (595, 0))
  #window.blit(blackBishop2, (925, 0))
  #window.blit(blackKing2, (815, 0))
  #window.blit(blackKnight2, (1035, 0))
  #window.blit(blackKnight2, (500, 0))
  #window.blit(blackQueen2, (705, 0))
  #window.blit(blackRook2, (375, 0))
  #window.blit(blackRook2, (1145, 0))
  #pygame.draw.rect(window, "red", (360,92,110,110))
  #pygame.draw.rect(window, "red", cheese_list["whiteRook_hitbox_left"][1])
  #pygame.draw.rect(window, "red", blackPawn_hitbox3)
  #pygame.draw.rect(window, "red", whiteQueen_hitbox)
  #pygame.draw.rect(window, "red", whiteKing_hitbox)
  #possible_pos=[0,1,2,3,4,5,6,7]
  """
  for tree_heartX in possible_pos:
    for tree_heartY in possible_pos:
      fis36yuitryuh=(tree_heartX*110+360, tree_heartY*110+85)
      heart = (fis36yuitryuh[0]+35, fis36yuitryuh[1]+35)
      window.blit(tree_heart, heart)
  """

  tree_heart_hitbox = blackBishop.get_rect()
  tree_heart_hitbox.topleft = (heart[0] - 25, heart[1] - 25)
  pygame.draw.rect(window, "red", tree_heart_hitbox)
  pygame.display.update()

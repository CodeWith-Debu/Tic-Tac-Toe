import cv2
import mediapipe as mp
import numpy as np
import math

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

board = [""] * 9
current_player = "X"
cell_size = 200
clicked = False

prev_x, prev_y = 0, 0
smooth = 6

def reset_game():
    global board, current_player
    board = [""] * 9
    current_player = "X"

def get_fingers(lm):
    fingers = []
    fingers.append(1 if lm[4].x < lm[3].x else 0)
    fingers.append(1 if lm[8].y < lm[6].y else 0)
    fingers.append(1 if lm[12].y < lm[10].y else 0)
    fingers.append(1 if lm[16].y < lm[14].y else 0)
    fingers.append(1 if lm[20].y < lm[18].y else 0)
    return fingers

def draw_board(img):
    for i in range(1,3):
        cv2.line(img,(i*cell_size,0),(i*cell_size,600),(255,255,255),5)
        cv2.line(img,(0,i*cell_size),(600,i*cell_size),(255,255,255),5)
    for i,val in enumerate(board):
        x=(i%3)*cell_size+70
        y=(i//3)*cell_size+130
        cv2.putText(img,val,(x,y),cv2.FONT_HERSHEY_SIMPLEX,4,(0,255,0),8)

def check_winner():
    wins=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,b,c in wins:
        if board[a]==board[b]==board[c] and board[a]!="":
            return board[a]
    return None

cap=cv2.VideoCapture(0)

while True:
    success,img=cap.read()
    img=cv2.flip(img,1)
    img=cv2.resize(img,(600,600))
    rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    result=hands.process(rgb)

    draw_board(img)

    if result.multi_hand_landmarks:
        for handLms in result.multi_hand_landmarks:
            lm=handLms.landmark
            h,w,_=img.shape
            fingers=get_fingers(lm)

            # 🤙 RESET
            if fingers == [1,0,0,0,1]:
                reset_game()
                cv2.putText(img,"GAME RESET",(130,320),
                            cv2.FONT_HERSHEY_SIMPLEX,2,(0,0,255),5)
                continue

            # ☝ MOVE
            if fingers == [0,1,0,0,0]:
                raw_x=int(lm[8].x*w)
                raw_y=int(lm[8].y*h)
                index_x=prev_x+(raw_x-prev_x)//smooth
                index_y=prev_y+(raw_y-prev_y)//smooth
                prev_x,prev_y=index_x,index_y
                cv2.circle(img,(index_x,index_y),10,(0,0,255),-1)

            # ✌️ CLICK
            if fingers == [0,1,1,0,0]:
                col=index_x//cell_size
                row=index_y//cell_size
                cell=row*3+col
                if not clicked and 0<=cell<9 and board[cell]=="":
                    board[cell]=current_player
                    current_player="O" if current_player=="X" else "X"
                    clicked=True
            else:
                clicked=False

            mp_draw.draw_landmarks(img,handLms,mp_hands.HAND_CONNECTIONS)

    winner=check_winner()
    if winner:
        cv2.putText(img,f"{winner} Wins!",(140,320),
                    cv2.FONT_HERSHEY_SIMPLEX,2.5,(0,255,255),6)

    cv2.imshow("Hand Gesture Tic Tac Toe",img)
    if cv2.waitKey(1)&0xFF==ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
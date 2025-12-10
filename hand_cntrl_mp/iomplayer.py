#Step 1: Import the necessary libraries and modules:
import pyautogui
import time
import cv2
import mediapipe as mp

#Step 2: Define Finger Counting Function:

#Takes a list of landmarks representing hand keypoints and counts the number of fingers raised.
#lst: This variable represents a list of hand landmarks.
#     Each landmark contains information about a specific point on the hand, such as its 3D coordinates.
def count_fingers(lst):
    cnt=0

    # Calculate a threshold value based on the vertical position of the hand landmarks
    thresh=(lst.landmark[0].y*100-lst.landmark[9].y*100)/2
    
    #lst.landmark[0].y: Refers to the y-coordinate of the first landmark in the list. 
    #                   In many hand tracking applications, the first landmark is often 
    #                   associated with the base of the hand or the base of the palm.

    #lst.landmark[9].y: Refers to the y-coordinate of the tenth landmark in the list. 
    #                   In hand tracking, the tenth landmark is typically associated 
    #                   with the base of the middle finger.

    #(lst.landmark[0].y * 100 - lst.landmark[9].y * 100): Calculates the vertical distance 
    #                   between the base of the palm and the base of the middle finger. 
    #                   Multiplying by 100 is done to scale the values.

    # /2: Divides the calculated vertical distance by 2, effectively finding the midpoint of 
    #               the distance between the top of the hand and the base of the middle finger.

    #  Therefore, thresh represents a threshold value that is half of the vertical distance between 
    #  the base of the palm and the base of the middle finger. 

    #  This threshold is then used in the finger counting logic to determine whether other 
    #  landmarks' vertical positions indicate raised fingers.

    #  In the context of the finger counting function, this threshold is employed to set a reference point 
    #  for determining when the fingers are considered raised. 
    #  If the vertical distance between certain landmarks exceeds this threshold,
    #  it is interpreted as the corresponding finger being raised.

    # Check if the vertical distance between certain landmarks is greater than the threshold:

    if(lst.landmark[5].y*100-lst.landmark[8].y*100) >thresh:
        cnt+=1

    if(lst.landmark[9].y*100-lst.landmark[12].y*100) >thresh:
        cnt+=1

    if(lst.landmark[13].y*100-lst.landmark[16].y*100) >thresh:
        cnt+=1

    if(lst.landmark[17].y*100-lst.landmark[20].y*100) >thresh:
        cnt+=1

    # Check if the horizontal distance between certain landmarks is greater than 5:
    if(lst.landmark[5].x*100-lst.landmark[4].x*100) >5:
        cnt+=1

    return cnt

#Step 3: Initialize Camera and Hand Tracking:

cap=cv2.VideoCapture(0)

drawing=mp.solutions.drawing_utils
hands=mp.solutions.hands
hand_obj=hands.Hands(max_num_hands=1)

start_init=False

prev=-1

while True:
    end_time=time.time()
    _, frm=cap.read()
    frm=cv2.flip(frm,1)
    #Step 4: Hand Tracking and Finger Counting:

    res=hand_obj.process(cv2.cvtColor(frm,cv2.COLOR_BGR2RGB))

    if res.multi_hand_landmarks:
        
        hand_keyPoints =res.multi_hand_landmarks[0]
        
        cnt=count_fingers(hand_keyPoints)
        
        if not(prev==cnt):
            if not(start_init):
                start_time=time.time()
                start_init=True
            
            elif(end_time-start_time) > 0.2 :
                if(cnt==1):
                    pyautogui.press("right")
                
                elif(cnt==2):
                    pyautogui.press("left")
                
                elif(cnt==3):
                    pyautogui.press("up")
                
                elif(cnt==4):
                    pyautogui.press("down")
                
                elif(cnt==5):
                    pyautogui.press("space")
                
                prev=cnt
                start_init=False
    
    #Step 5:Visualization and Display:
        drawing.draw_landmarks(frm, hand_keyPoints, hands.HAND_CONNECTIONS)

    cv2.imshow("window",frm)

    #Step 6:Exit Condition:
    if cv2.waitKey(1) & 0xFF==ord('q'):
        cv2.destroyAllWindows()
        cap.release()
        break
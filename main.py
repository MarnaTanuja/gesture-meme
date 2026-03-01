import cv2
import mediapipe as mp
import math
from playsound import playsound
import threading
import time

cooldown_time = 1.5  # seconds
last_trigger_time = 0

gesture_counter = 0
stable_gesture = None
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1)

# Load ALL your monkey memes
memes = {
    "silly": cv2.imread("silly1.jpg"),
    "smirk": cv2.imread("wat.jpg"),
    "middle": cv2.imread("sigma.jpg"),
    "tongue": cv2.imread("silly2.jpg"),
    "idea": cv2.imread("idea.jpg"),
    "think": cv2.imread("think1.jpg"),
    "what": cv2.imread("angry.jpg"),
    "done": cv2.imread("done.jpg"),
    "joy":cv2.imread("spiderman2.jpg")
}



def play_sound():
    threading.Thread(target=playsound, args=("sound.mp3",), daemon=True).start()
#used for pinch gesture
def distance(p1, p2):
    return math.hypot(p2.x - p1.x, p2.y - p1.y)

def fingers_up(hand_landmarks):
    lm = hand_landmarks.landmark
    fingers = []

    fingers.append(1 if lm[4].x < lm[3].x else 0)
    fingers.append(1 if lm[8].y < lm[6].y else 0)
    fingers.append(1 if lm[12].y < lm[10].y else 0)
    fingers.append(1 if lm[16].y < lm[14].y else 0)
    fingers.append(1 if lm[20].y < lm[18].y else 0)

    return fingers

cap = cv2.VideoCapture(0)

current_meme = None
last_meme = None

while True:

    detected_meme = None

    success, frame = cap.read()
    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    gesture_text = "Show Gesture"

    if results.multi_hand_landmarks:
        hand_landmarks = results.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

        fingers = fingers_up(hand_landmarks)
        lm = hand_landmarks.landmark


        # 👍 DONE
        if fingers == [1,0,0,0,0]:
            detected_meme = "done"
            gesture_text = "DONE"

        # ✌ COOL
        elif fingers == [0,1,1,0,0]:
            detected_meme = "silly"
            gesture_text = "COOL"

        # ✊ ANGRY
        elif fingers == [0,0,0,0,0]:
            detected_meme = "what"
            gesture_text = "ANGRY"

        # ☝ IDEA
        elif fingers == [0,1,0,0,0]:
            detected_meme = "idea"
            gesture_text = "IDEA"

        # 🤏 THINK (Pinch)
        elif distance(lm[8], lm[4]) < 0.03:
            detected_meme = "think"
            gesture_text = "super"

        # 🖕 MIDDLE FINGER
        elif fingers == [0,0,1,0,0]:
            detected_meme = "middle"
            gesture_text = "Sigma"

        # 😛 TONGUE OUT (All except thumb)
        elif fingers == [0,1,1,1,1]:
            detected_meme = "tongue"
            gesture_text = "Fantastic 4"

        # 😲 SURPRISE (All fingers up)
        elif fingers == [1,1,1,1,1]:
            detected_meme = "smirk"
            gesture_text = "wait"

        elif fingers[1:] ==[1,0,0,1]:
            detected_meme="joy"
            gesture_text="spider man"
        # Play sound only if meme changes
        current_time = time.time()

    if detected_meme == stable_gesture:
        gesture_counter += 1
    else:
        gesture_counter = 0
        stable_gesture = detected_meme

    if gesture_counter > 5 and detected_meme is not None:
        if current_time - last_trigger_time > cooldown_time:
            current_meme = memes[detected_meme]
            play_sound()
            last_trigger_time = current_time
        #print(detected_meme)
    cv2.putText(frame, gesture_text, (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    #print(detected_meme)
    #current_meme = memes["done"]
    # ---------- Overlay Meme On Camera ----------
    if current_meme is not None:
        meme_resized = cv2.resize(current_meme, (200, 200))
        mh, mw, _ = meme_resized.shape

        x = frame.shape[1] - mw - 10
        y = 10

        if y+mh <= frame.shape[0] and x+mw <= frame.shape[1]:
            frame[y:y+mh, x:x+mw] = meme_resized
    
    cv2.imshow("Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

import cv2
import mediapipe as mp
import numpy as np
import pygame

# Initialize pygame
pygame.mixer.init(frequency=44100, size=-16, channels=1)

# Function to generate beep sound
def make_beep(frequency, duration=300):
    sample_rate = 44100
    n_samples = int(round(duration * sample_rate / 1000))
    buf = np.zeros((n_samples, 2), dtype=np.int16)
    max_sample = 2**15 - 1
    for s in range(n_samples):
        t = float(s) / sample_rate
        val = int(max_sample * 0.5 * np.sin(2 * np.pi * frequency * t))
        buf[s][0] = val  # left
        buf[s][1] = val  # right
    return pygame.sndarray.make_sound(buf)

# Piano key frequencies (C major scale)
frequencies = [261, 293, 329, 349, 392, 440, 493, 523]  
piano_sounds = [make_beep(f, 300) for f in frequencies]

# Mediapipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

# Camera
cap = cv2.VideoCapture(0)

# Number of keys
num_keys = len(piano_sounds)

# Track last key
last_key = -1

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, c = frame.shape

    # Convert to RGB for Mediapipe
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    # Draw piano keys at bottom
    key_width = w // num_keys
    for i in range(num_keys):
        x1 = i * key_width
        x2 = (i + 1) * key_width
        cv2.rectangle(frame, (x1, h - 150), (x2, h), (255, 255, 255), -1)
        cv2.rectangle(frame, (x1, h - 150), (x2, h), (0, 0, 0), 2)
        cv2.putText(frame, f"Key {i+1}", (x1 + 10, h - 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Index finger tip (landmark 8)
            x = int(hand_landmarks.landmark[8].x * w)
            y = int(hand_landmarks.landmark[8].y * h)

            cv2.circle(frame, (x, y), 10, (0, 0, 255), -1)

            # Check if finger is on piano area
            if h - 150 < y < h:
                key = x // key_width
                if key != last_key:  # play only when finger moves to new key
                    piano_sounds[key].play()
                    last_key = key
            else:
                last_key = -1

    cv2.imshow("Air Piano", frame)

    if cv2.waitKey(1) & 0xFF == 13: 
        # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()

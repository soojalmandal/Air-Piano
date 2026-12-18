# 🎹 Air Piano

Play piano in the air! **Air Piano** uses your webcam and hand tracking to turn your index finger into a piano player. Move your fingertip over the on-screen keys and each key plays a note. No keyboard or MIDI device is needed.

Built with **Python**, **OpenCV**, **MediaPipe**, **NumPy** and **Pygame**.

---

## ✨ Features

- Real-time hand tracking with MediaPipe Hands
- 8 piano keys covering the C major scale (C4 to C5)
- Notes are generated in code (sine-wave tones), so no audio files are required
- A note plays only when your finger moves onto a new key, which avoids repeated retriggering
- Mirrored webcam view, so movement feels natural
- Hand landmarks and a fingertip marker are drawn live on screen

---

## 🎬 How It Works

1. OpenCV captures frames from your webcam and flips them horizontally.
2. MediaPipe detects the hand and returns 21 landmarks.
3. The **index fingertip** (landmark 8) is used as the "player" finger.
4. A row of virtual piano keys is drawn at the bottom of the frame.
5. When the fingertip enters a new key's area, the matching tone is played through Pygame.

| Key | Note | Frequency (Hz) |
|-----|------|----------------|
| 1 | C4 | 261 |
| 2 | D4 | 293 |
| 3 | E4 | 329 |
| 4 | F4 | 349 |
| 5 | G4 | 392 |
| 6 | A4 | 440 |
| 7 | B4 | 493 |
| 8 | C5 | 523 |

---

## 🧰 Requirements

- Python 3.9 to 3.11 (recommended)
- A working webcam
- Windows, macOS or Linux (developed and tested on Windows)

Python libraries:

- `opencv-python`
- `mediapipe`
- `numpy`
- `pygame`

---

## 🚀 Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/<your-username>/air-piano.git
   cd air-piano
   ```

2. **(Optional) Create a virtual environment**

   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   # source venv/bin/activate   # macOS / Linux
   ```

3. **Install dependencies**

   ```bash
   pip install opencv-python mediapipe numpy pygame
   ```

   Or, if you add a `requirements.txt`:

   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ Usage

```bash
python air_piano.py
```

1. Allow camera access if prompted.
2. Hold your hand in front of the camera so your index finger is visible.
3. Move your fingertip into the **white key area at the bottom** of the window.
4. Slide across the keys to play notes.
5. Press **Enter** in the video window to quit.

---

## 📁 Project Structure

```
air-piano/
├── air_piano.py      # Main application
├── requirements.txt  # Dependencies (optional)
└── README.md
```

---

## ⚙️ Customization

- **Change notes:** edit the `frequencies` list in `air_piano.py`.
- **Change note length:** adjust the `duration` (milliseconds) passed to `make_beep()`.
- **Change number of hands:** modify `max_num_hands` in `mp_hands.Hands(...)`.
- **Tune detection sensitivity:** change `min_detection_confidence` (default `0.7`).
- **Resize the keyboard:** change the `150` pixel key height used when drawing the keys and checking finger position.

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---------|-----|
| Camera window doesn't open | Try `cv2.VideoCapture(1)` if you have more than one camera |
| No sound | Check your system volume and that no other app is blocking the audio device |
| `mp.solutions` error | Install a compatible MediaPipe version, e.g. `pip install mediapipe==0.10.14` |
| Notes feel laggy | Use good lighting and close other apps that use the webcam |

---

## 🔮 Future Improvements

- Black keys (sharps and flats)
- Multi-finger and two-hand support
- Visual highlight on the pressed key
- Selectable instrument sounds and octaves
- Recording and playback

---

## 🤝 Contributing

Contributions, issues and feature requests are welcome. Feel free to fork the repo and open a pull request.

---

## 📄 License

This project is licensed under the MIT License. Add a `LICENSE` file to your repository to apply it.

---

## 👤 Author

**Soojal Mandal**
Python Full Stack Developer | MCA (AI & ML)

If you like this project, give it a ⭐ on GitHub!

# 🐒 Gesture Meme Cam

Show hand gestures to your webcam and trigger funny meme overlays with sound effects!  
Built with Python, MediaPipe, and OpenCV.

---

## ✋ Gesture → Meme Map

| Gesture | Fingers | Meme Triggered |
|---|---|---|
| 👍 Thumbs up | Thumb only | Done |
| ✌️ Peace sign | Index + Middle | Silly |
| ✊ Fist | All down | Angry |
| ☝️ Point up | Index only | Idea |
| 🤏 Pinch | Index + Thumb close | Think |
| 🖕 Middle finger | Middle only | Sigma |
| 🖐️ Four fingers | Index+Middle+Ring+Pinky | Fantastic 4 |
| 🖐️ Open palm | All five up | Wait/Smirk |
| 🤟 Spidey | Index + Ring + Pinky | Spider-Man |

---

## 🚀 Installation

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/gesture-meme-cam.git
cd gesture-meme-cam
```

### 2. Install dependencies
```bash
pip install opencv-python mediapipe playsound
```

> **Windows users:** `playsound` may need this fix:
> ```bash
> pip install playsound==1.2.2
> ```

### 3. Add your assets

Place these files in the project folder:

**Images:**
- `silly1.jpg` — Cool / Peace gesture
- `wat.jpg` — Wait / Smirk
- `sigma.jpg` — Middle finger / Sigma
- `silly2.jpg` — Fantastic 4
- `idea.jpg` — Idea / Point up
- `think1.jpg` — Think / Pinch
- `angry.jpg` — Angry / Fist
- `done.jpg` — Done / Thumbs up
- `spiderman2.jpg` — Spider-Man

**Sound:**
- `sound.mp3` — plays on every meme trigger

### 4. Run
```bash
python gesture_meme.py
```

Press **`Q`** to quit.

---

## ⚙️ Configuration

| Variable | Default | Description |
|---|---|---|
| `cooldown_time` | `1.5` | Seconds before the same meme can retrigger |
| `gesture_counter > 5` | `5` | Frames gesture must be held before triggering |
| Meme overlay size | `200x200` | Resize value in `cv2.resize()` |

---

## 📦 Requirements

- Python 3.8+
- Webcam
- Your own meme images + a sound file

```
opencv-python
mediapipe
playsound
```

---

## 📄 License

MIT License

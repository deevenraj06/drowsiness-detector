# 🚗 Driver Drowsiness Detection System

A real-time driver drowsiness detection system built with Python and OpenCV.
If the driver closes their eyes for more than 2 seconds, an alarm sound is
triggered — and only stops when their eyes open again.

Built as a portfolio project to demonstrate computer vision fundamentals.

---

## 📸 Demo

> Run the project and it opens a live camera window that monitors your eyes in real time.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.11/3.12 | Core programming language |
| OpenCV | Camera feed, face & eye detection |
| Haar Cascade Classifiers | Pre-trained eye detection models |
| Pygame | Alarm sound playback |
| NumPy | Numerical operations |

---

## 📁 Project Structure
```
drowsiness_detector/
├── detector.py       ← Main script
├── alarm.wav         ← Alarm sound (auto-generated)
├── alarm_gen.py      ← Script to generate alarm sound
└── README.md         ← You are here
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/drowsiness_detector.git
cd drowsiness_detector
```

### 2. Create and activate virtual environment
```bash
python3 -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install opencv-python pygame requests numpy
```

### 4. Generate alarm sound
```bash
python3 alarm_gen.py
```

### 5. Run the detector
```bash
python3 detector.py
```

---

## 🔧 Configuration

At the top of `detector.py` you can easily change these settings:
```python
CAMERA_SOURCE  = 0       # 0 = default | 1 = external | "http://IP:4747/video" = phone
ALARM_ENABLED  = True    # True = alarm on | False = alarm off
CLOSED_SECONDS = 2.0     # seconds before alarm triggers
```

---

## ⚠️ Known Limitations

- **Sunglasses:** Haar Cascade cannot detect eyes through dark sunglasses
- **Lighting:** Poor lighting reduces detection accuracy
- **Angle:** Works best when facing the camera directly
- **Single face:** Currently optimized for one driver at a time

---

## 🔮 Future Improvements

- [ ] Replace Haar Cascade with a deep learning model (dlib / MediaPipe)
- [ ] Add sunglasses-aware detection
- [ ] Add head tilt / nodding detection
- [ ] Mobile app version
- [ ] SMS/notification alert system

---

## 🤖 Built With AI Assistance

This project was built with guidance from *Claude (by Anthropic)* as an
AI pair-programming assistant. Claude helped with architecture decisions,
debugging, and code structure — while all understanding and implementation
was done hands-on.

---

## 👤 Author
Deeven raj
[GitHub]https://github.com/deevenraj06 •
[LinkedIn](https://www.linkedin.com/in/deeven-raj-sadhok-rayudu-56aa31310/)
# Tic-Tac-Toe
i developed an interactive Tic-Tac-Toe
# ✋ Hand Gesture Tic-Tac-Toe 🎮

A computer vision-based **Tic-Tac-Toe game** that allows players to control the game using **hand gestures** instead of a mouse or keyboard.

Built with **Python**, **OpenCV**, and **MediaPipe**, this project demonstrates real-time hand tracking and gesture recognition for an interactive gaming experience.

---

## 📸 Demo

> Add screenshots or a GIF here.

Example:

```
assets/demo.gif
```

or

```
![Demo](assets/demo.gif)
```

---

# 🚀 Features

- ✋ Control the game using hand gestures
- ☝️ Move cursor using your index finger
- ✌️ Select a cell using two fingers
- 🤙 Reset the game with a hand gesture
- 🎯 Real-time hand tracking using MediaPipe
- 🧠 Automatic winner detection
- ⚡ Smooth cursor movement
- 📷 Webcam-based interaction

---

# 🛠️ Technologies Used

- Python 3.x
- OpenCV
- MediaPipe
- NumPy

---

# 📂 Project Structure

```
Hand-Gesture-TicTacToe/
│
├── main.py
├── README.md
└── assets/
    ├── demo.gif
    └── screenshot.png
```

---

# 📦 Installation

## 1. Clone the Repository

```bash
git clone https://github.com/yourusername/Hand-Gesture-TicTacToe.git
```

```bash
cd Hand-Gesture-TicTacToe
```

---

## 2. Install Dependencies

```bash
pip install opencv-python mediapipe numpy
```

or

```bash
pip install -r requirements.txt
```

---

## 3. Run the Project

```bash
python main.py
```

---

# 🎮 Controls

| Gesture | Action |
|----------|--------|
| ☝️ Index Finger | Move Cursor |
| ✌️ Index + Middle Finger | Select Cell |
| 🤙 Thumb + Pinky | Reset Game |
| Q Key | Quit Game |

---

# 🧠 How It Works

### Step 1
The webcam captures live video.

### Step 2
MediaPipe detects the hand landmarks.

### Step 3
Finger positions are analyzed to recognize gestures.

### Step 4
The cursor moves smoothly according to the index finger.

### Step 5
A two-finger gesture places **X** or **O** on the selected grid.

### Step 6
The game checks for a winner after every move.

### Step 7
The thumb + pinky gesture resets the game instantly.

---

# 📋 Gesture Recognition Logic

## Move Cursor

```
☝️
Index Finger Up
```

Detected Finger State

```
[0,1,0,0,0]
```

---

## Click

```
✌️
Index + Middle Finger
```

Detected Finger State

```
[0,1,1,0,0]
```

---

## Reset

```
🤙
Thumb + Pinky
```

Detected Finger State

```
[1,0,0,0,1]
```

---

# 📷 Screenshot

Add your gameplay screenshot here.

```
assets/screenshot.png
```

---

# 📈 Future Improvements

- 🤖 Play against AI
- 👥 Multiplayer mode
- 🔊 Sound effects
- 🎨 Better UI
- 🌈 Animations
- 🏆 Scoreboard
- 🖐️ More gesture support
- 🎯 Hand tracking optimization

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository

2. Create your feature branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push

```bash
git push origin feature-name
```

5. Open a Pull Request

---

# ⭐ Show Your Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Devansh**

B.Tech Computer Science Engineering Student

Made with ❤️ using Python, OpenCV, and MediaPipe.

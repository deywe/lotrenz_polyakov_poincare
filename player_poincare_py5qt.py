"""
visualizador_pyqt5.py

🔭 SPHY Visualizer — Lorenz Attractor + Qubit Field Renderer

📦 Requirements:
- PyQt5
- pyqtgraph

🧿 Features:
- Loads .npy frames from 'lorenz_data/'
- Renders `qubit_positions` in blue and `body_positions` in white
- Uses OpenGL acceleration via pyqtgraph.opengl
- Controls: Play, Pause, Next, Previous, Slider

📁 Each .npy file should contain:
{
    'frame': int,
    'qubit_size': float,
    'qubit_positions': (N, 3),
    'body_positions': (M, 3)
}
"""

import os
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton, QHBoxLayout, QVBoxLayout,
    QSlider, QLabel
)
from PyQt5.QtCore import Qt, QTimer
import pyqtgraph.opengl as gl
import pyqtgraph as pg

# === HARPIA SIGNAL ===
print("🟡 KNOCK, KNOCK: WAKE UP THE HARPIA | Quantum FINDING YOU.")

# ============================
# CONFIGURATION
# ============================

FOLDER = 'lorenz_data'
FILES = sorted([f for f in os.listdir(FOLDER) if f.endswith('.npy')])
TOTAL = len(FILES)

if TOTAL == 0:
    print("❌ No frames found in 'lorenz_data/'")
    sys.exit()

# ============================
# MAIN WIDGET
# ============================

class VisualizadorLorenz(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SPHY Viewer — Lorenz Attractor Interactive")
        self.resize(1200, 900)

        # Frame state
        self.frame_index = 0
        self.timer = QTimer()
        self.timer.setInterval(1000 // 20)  # FPS
        self.timer.timeout.connect(self.proximo_frame)

        # OpenGL Widget
        self.widget_gl = gl.GLViewWidget()
        self.widget_gl.opts['distance'] = 100
        self.widget_gl.setBackgroundColor('k')

        # Axis
        axes = gl.GLAxisItem()
        axes.setSize(30, 30, 30)
        self.widget_gl.addItem(axes)

        self.qubit_plot = None
        self.body_plot = None

        # Controls
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setMinimum(0)
        self.slider.setMaximum(TOTAL - 1)
        self.slider.valueChanged.connect(self.ir_para_frame)

        self.label_frame = QLabel(f"Frame: {self.frame_index + 1}/{TOTAL}")

        self.btn_prev = QPushButton("⏮️")
        self.btn_next = QPushButton("⏭️")
        self.btn_play = QPushButton("▶️")

        self.btn_prev.clicked.connect(self.frame_anterior)
        self.btn_next.clicked.connect(self.proximo_frame)
        self.btn_play.clicked.connect(self.toggle_play)

        # Layout for controls (bottom UI)
        controls_layout = QHBoxLayout()
        controls_layout.addWidget(self.btn_prev)
        controls_layout.addWidget(self.btn_play)
        controls_layout.addWidget(self.btn_next)
        controls_layout.addWidget(self.slider)
        controls_layout.addWidget(self.label_frame)

        controls_container = QWidget()
        controls_container.setLayout(controls_layout)
        controls_container.setFixedHeight(80)

        # Vertical Layout (90% render, 10% UI)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        main_layout.addWidget(self.widget_gl, stretch=9)
        main_layout.addWidget(controls_container, stretch=1)

        self.setLayout(main_layout)
        self.carregar_frame(0)

    # ============================
    # NAVIGATION
    # ============================

    def frame_anterior(self):
        self.frame_index = max(0, self.frame_index - 1)
        self.carregar_frame(self.frame_index)

    def proximo_frame(self):
        self.frame_index = (self.frame_index + 1) % TOTAL
        self.carregar_frame(self.frame_index)

    def ir_para_frame(self, value):
        self.frame_index = value
        self.carregar_frame(value)

    def toggle_play(self):
        if self.timer.isActive():
            self.timer.stop()
            self.btn_play.setText("▶️")
        else:
            self.timer.start()
            self.btn_play.setText("⏸️")

    # ============================
    # LOAD AND DISPLAY FRAME
    # ============================

    def carregar_frame(self, index):
        path = os.path.join(FOLDER, FILES[index])
        data = np.load(path, allow_pickle=True).item()

        qubits = data['qubit_positions']
        corpos = data['body_positions']
        tamanho = data.get('qubit_size', 0.01)

        # Clear previous
        if self.qubit_plot:
            self.widget_gl.removeItem(self.qubit_plot)
        if self.body_plot:
            self.widget_gl.removeItem(self.body_plot)

        # Qubit cloud (blue translucent)
        self.qubit_plot = gl.GLScatterPlotItem(
            pos=qubits, size=tamanho*20, color=(0, 0.5, 1, 0.6), pxMode=False
        )
        self.widget_gl.addItem(self.qubit_plot)

        # Mass bodies (white solid)
        self.body_plot = gl.GLScatterPlotItem(
            pos=corpos, size=1.0, color=(1,1,1,1), pxMode=False
        )
        self.widget_gl.addItem(self.body_plot)

        self.label_frame.setText(f"Frame: {index + 1}/{TOTAL}")
        self.slider.setValue(index)

# ============================
# START APPLICATION
# ============================

if __name__ == '__main__':
    app = QApplication(sys.argv)
    viewer = VisualizadorLorenz()
    viewer.show()
    sys.exit(app.exec_())

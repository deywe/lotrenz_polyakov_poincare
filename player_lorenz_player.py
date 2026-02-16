import os
os.environ['PYOPENGL_PLATFORM'] = 'egl'  # ⚡ Força uso da renderização via EGL (GPU NVIDIA / otimizado)

from ursina import *
import numpy as np
import time

# =======================================
# CONFIGURAÇÕES
# =======================================

DATA_FOLDER = 'lorenz_data'
data_files = sorted([f for f in os.listdir(DATA_FOLDER) if f.endswith('.npy')])
TOTAL_FRAMES = len(data_files)

if TOTAL_FRAMES == 0:
    print("❌ Nenhum frame encontrado na pasta 'lorenz_data'!")
    exit()

print(f"📁 {TOTAL_FRAMES} frames disponíveis para visualização.")

# =======================================
# URSINA SETUP
# =======================================

app = Ursina()
window.color = color.black
window.title = 'Visualizador Lorenz Qubits'
window.fullscreen = False

# Câmera orbital
EditorCamera(rotation_speed=80, panning_speed=20)

current_frame = 0
play = False
play_speed = 15  # frames por segundo
time_last_update = time.time()

qubit_entities = []
body_entities = []

# =======================================
# FUNÇÃO PARA CARREGAR FRAME
# =======================================

def load_frame(index):
    global qubit_entities, body_entities

    frame_path = os.path.join(DATA_FOLDER, data_files[index])
    data = np.load(frame_path, allow_pickle=True).item()

    qubit_pos = data['qubit_positions']
    body_pos = data['body_positions']
    qubit_size = data.get('qubit_size', 0.01)

    # Apaga anteriores
    for e in qubit_entities:
        destroy(e)
    for e in body_entities:
        destroy(e)
    qubit_entities.clear()
    body_entities.clear()

    # Mostra qubits
    for pos in qubit_pos:
        q = Entity(model='sphere', scale=qubit_size, position=Vec3(*pos), color=color.azure)
        qubit_entities.append(q)

    # Mostra os corpos
    for pos in body_pos:
        b = Entity(model='sphere', scale=1, position=Vec3(*pos), color=color.white)
        body_entities.append(b)

    print(f"🧿 Frame {index + 1}/{TOTAL_FRAMES} carregado.")

# =======================================
# CONTROLES DE TECLADO
# =======================================

def input(key):
    global current_frame, play

    if key == 'right arrow':
        current_frame = min(current_frame + 1, TOTAL_FRAMES - 1)
        load_frame(current_frame)

    if key == 'left arrow':
        current_frame = max(current_frame - 1, 0)
        load_frame(current_frame)

    if key == 'space':
        play = not play
        print("▶️ Auto-play ativado" if play else "⏸️ Pausado.")

    if key == 'escape':
        application.quit()

# =======================================
# LOOP DE ATUALIZAÇÃO
# =======================================

def update():
    global current_frame, time_last_update

    if play and time.time() - time_last_update > 1 / play_speed:
        current_frame += 1
        if current_frame >= TOTAL_FRAMES:
            current_frame = 0
        load_frame(current_frame)
        time_last_update = time.time()

# =======================================
# INÍCIO
# =======================================

load_frame(current_frame)
app.run()

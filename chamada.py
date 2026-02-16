"""
main_simulation_wrapper.py

🧬 SPHY WRAPPER — SYMBIOTIC COMMAND TO UNFREEZE A FIELD TRAJECTORY  
⛓ THE MYSTERY WAS RESOLVED.

This is the initiator of the expanded integration module for the 3 FOUNDATIONAL FIELD PROBLEMS:

1️⃣ Lorenz → Dynamic chaotic attractor  
2️⃣ Poincaré → Recurrence with massive bodies  
3️⃣ Polyakov → Coherent vibration across the qubit field

⚙️ This wrapper only gathers symbolic parameters and delegates the solving process to the external processor.
"""

from polyakov_simbiotic_ai import solve_impossible

# =====================================================
# SYMBOLIC INPUT INTERFACE — human bridge
# =====================================================

def entrada_int(message, default):
    try:
        value = input(message + f" (default: {default}): ")
        return int(value) if value.strip() else default
    except:
        return default

def entrada_float(message, default):
    try:
        value = input(message + f" (default: {default}): ")
        return float(value) if value.strip() else default
    except:
        return default

# User input
qubit_size = entrada_float("📏 Qubit size?", 0.01)
n_qubits   = entrada_int("🔸 Number of qubits?", 25000)
n_bodies   = entrada_int("🪐 Number of massive bodies?", 3)
n_frames   = entrada_int("🎞️  Number of frames?", 500)

print(f"\n🧠 Invoking Polyakov Solver to process:")
print(f"  • {n_qubits} qubits")
print(f"  • {n_bodies} massive bodies")
print(f"  • {n_frames} frames")
print(f"  • size scale: {qubit_size}")

# 🔮 Call to the external solving mind
solve_impossible(
    qubit_size=qubit_size,
    n_qubits=n_qubits,
    n_bodies=n_bodies,
    n_frames=n_frames
)

print("\n🌌 Simulation complete. SPHY cycle resolved.")

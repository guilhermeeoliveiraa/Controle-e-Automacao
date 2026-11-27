import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
from pathlib import Path

# ============================================================
# PARAMETROS DO MOTOR CC
# ============================================================

L = 0.5
J = 0.01
B = 0.1
R = 1.0
Kt = 0.01
Ke = 0.01

# ============================================================
# FUNCAO DE TRANSFERENCIA
# ============================================================

def motor_cc(J, B, R):
    num = [Kt]

    den = [
        L * J,
        L * B + R * J,
        R * B + Kt * Ke
    ]

    return signal.TransferFunction(num, den)

# ============================================================
# SISTEMAS ANALISADOS
# ============================================================

sistemas = {
    "Original": motor_cc(J, B, R),
    "J aumentado": motor_cc(2 * J, B, R),
    "B aumentado": motor_cc(J, 2 * B, R),
    "R aumentado": motor_cc(J, B, 2 * R)
}

# ============================================================
# SIMULACAO DA RESPOSTA AO DEGRAU
# ============================================================

t = np.linspace(0, 3, 1500)

plt.figure(figsize=(10, 6))

for nome, sistema in sistemas.items():
    tempo, resposta = signal.step(sistema, T=t)
    plt.plot(tempo, resposta, label=nome)

plt.title("Resposta ao degrau do motor CC")
plt.xlabel("Tempo (s)")
plt.ylabel("Velocidade angular (rad/s)")
plt.grid(True)
plt.legend()
plt.tight_layout()

# ============================================================
# SALVAR FIGURA
# ============================================================

PASTA_FIGURAS = (
    Path(__file__).resolve().parent.parent / "figuras"
)

PASTA_FIGURAS.mkdir(parents=True, exist_ok=True)

plt.savefig(
    PASTA_FIGURAS / "Figura_5.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

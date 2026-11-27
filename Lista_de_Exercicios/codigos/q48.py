import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
from pathlib import Path

# ============================================================
# CONFIGURACOES
# ============================================================

L = 0.5
C = 0.01

wn = 1 / np.sqrt(L * C)

coeficientes = [0.2, 0.7, 1.0, 2.0]

# Diretorio de destino das figuras
PASTA_FIGURAS = Path(__file__).resolve().parent.parent / "figuras"
PASTA_FIGURAS.mkdir(parents=True, exist_ok=True)

# ============================================================
# CALCULO DOS POLOS
# ============================================================

polos_sistemas = {}

print("FREQUENCIA NATURAL")
print(f"wn = {wn:.4f} rad/s\n")

print("POLOS DOS SISTEMAS")

for zeta in coeficientes:

    # Denominador: s² + 2*zeta*wn*s + wn²
    denominador = [1, 2 * zeta * wn, wn**2]

    polos = np.roots(denominador)
    polos_sistemas[zeta] = polos

    print(f"\nzeta = {zeta}")
    for polo in polos:
        print(f"Polo: {polo.real:.4f} {polo.imag:+.4f}j")

# ============================================================
# FIGURA 3 - PLANO S
# ============================================================

plt.figure(figsize=(9, 6))

for zeta, polos in polos_sistemas.items():

    plt.scatter(
        polos.real,
        polos.imag,
        s=80,
        label=f"zeta = {zeta}"
    )

    for polo in polos:
        plt.annotate(
            f"({polo.real:.2f}, {polo.imag:.2f})",
            (polo.real, polo.imag),
            xytext=(6, 6),
            textcoords="offset points",
            fontsize=8
        )

plt.axhline(0, linestyle="--")
plt.axvline(0, linestyle="--")

plt.title("Figura 3 - Polos dos sistemas no plano s")
plt.xlabel("Parte real")
plt.ylabel("Parte imaginaria")
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig(
    PASTA_FIGURAS / "Figura_3.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ============================================================
# FIGURA 4 - RESPOSTAS AO DEGRAU
# ============================================================

tempo = np.linspace(0, 2.5, 3000)

plt.figure(figsize=(10, 6))

for zeta in coeficientes:

    numerador = [wn**2]
    denominador = [
        1,
        2 * zeta * wn,
        wn**2
    ]

    sistema = signal.TransferFunction(
        numerador,
        denominador
    )

    t, resposta = signal.step(
        sistema,
        T=tempo
    )

    plt.plot(
        t,
        resposta,
        label=f"zeta = {zeta}"
    )

plt.axhline(
    1.0,
    linestyle="--",
    label="Valor final"
)

plt.title("Figura 4 - Respostas ao degrau unitario")
plt.xlabel("Tempo (s)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig(
    PASTA_FIGURAS / "Figura_4.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nFiguras salvas em:", PASTA_FIGURAS)

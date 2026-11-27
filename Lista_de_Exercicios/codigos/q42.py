import numpy as np
import matplotlib.pyplot as plt

# Constantes de tempo
taus = {
    "G1(s) - tau = 0.05 s": 0.05,
    "G2(s) - tau = 0.10 s": 0.10,
    "G3(s) - tau = 0.50 s": 0.50
}

# Tempo de simulacao
t = np.linspace(0, 3, 1500)

plt.figure(figsize=(10, 5))

for nome, tau in taus.items():

    # Resposta ao degrau unitario
    y = 1 - np.exp(-t / tau)

    # Polo
    polo = -1 / tau

    # Tempo de acomodacao pelo criterio de 2%
    ts = -tau * np.log(0.02)

    print(nome)
    print(f"  Polo: {polo:.2f} rad/s")
    print(f"  Constante de tempo: {tau:.2f} s")
    print(f"  Tempo de acomodacao (2%): {ts:.4f} s")
    print()

    plt.plot(t, y, label=nome)

plt.axhline(1.0, linestyle="--",
            label="Valor final")

plt.title("Comparacao das respostas ao degrau")
plt.xlabel("Tempo (s)")
plt.ylabel("Saida y(t)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("figuras/Figura_2.png", dpi=300, bbox_inches="tight")
plt.show()

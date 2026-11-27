import numpy as np
import matplotlib.pyplot as plt

# Funcao de transferencia: G(s) = 1 / (0.1s + 1)
tau = 0.1

# Tempo de simulacao
t = np.linspace(0, 0.8, 1000)

# Resposta ao degrau unitario
y = 1 - np.exp(-t / tau)

# Parametros
valor_final = 1.0
valor_tau = 1 - np.exp(-1)
tempo_tau = tau

# Tempo de acomodacao pelo criterio de 2%
tempo_acomodacao = -tau * np.log(0.02)

# Resultados numericos
print(f"Constante de tempo: {tau:.3f} s")
print(f"Valor final: {valor_final:.4f}")
print(f"Valor em t = tau: {valor_tau:.4f}")
print(f"Tempo de acomodacao (2%): {tempo_acomodacao:.4f} s")
print("Sobressinal: 0%")

# Grafico
plt.figure(figsize=(10, 5))

plt.plot(t, y, label="Resposta ao degrau")

plt.axhline(valor_final, linestyle="--",
            label="Valor final")

plt.axvline(tempo_tau, linestyle=":",
            label="Uma constante de tempo")

plt.axvline(tempo_acomodacao, linestyle="-.",
            label="Acomodacao (2%)")

plt.axhspan(0.98, 1.02, alpha=0.15,
            label="Faixa de 2%")

plt.scatter(tempo_tau, valor_tau)

plt.title("Resposta ao degrau unitario - Sistema de primeira ordem")
plt.xlabel("Tempo (s)")
plt.ylabel("Saida y(t)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("figuras/Figura_1.png", dpi=300, bbox_inches="tight")
plt.show()

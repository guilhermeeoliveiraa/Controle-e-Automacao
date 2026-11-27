import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# ============================================================
# PARAMETROS DO SISTEMA TERMICO
# ============================================================

R_th = 2.0          # Resistencia termica (°C/W)
C_th = 500.0        # Capacitancia termica (J/°C)

P = 10.0            # Potencia aplicada (W)
T_amb = 25.0        # Temperatura ambiente (°C)

# ============================================================
# PARAMETROS DO MODELO
# ============================================================

tau = R_th * C_th
K = R_th

numerador = [K]
denominador = [tau, 1]

polos = np.roots(denominador)
zeros = np.roots(numerador)

T_final = T_amb + K * P
theta_final = K * P

# ============================================================
# SIMULACAO TEMPORAL
# ============================================================

tempo = np.linspace(0, 5 * tau, 1500)

# Elevacao de temperatura
theta = K * P * (1 - np.exp(-tempo / tau))

# Temperatura absoluta
temperatura = T_amb + theta

# Potencia dissipada para o ambiente
P_dissipada = theta / R_th

# Taxa de aquecimento
taxa_aquecimento = (P - P_dissipada) / C_th

# Energia termica armazenada em relacao ao ambiente
energia = C_th * theta

# ============================================================
# INDICADORES DO SISTEMA
# ============================================================

print("=" * 55)
print("ANALISE DO SISTEMA TERMICO")
print("=" * 55)

print("\nFUNCAO DE TRANSFERENCIA:")
print(f"G(s) = {K:.2f} / ({tau:.2f}s + 1)")

print("\nPOLOS:")
for polo in polos:
    print(f"{polo:.6f}")

print("\nZEROS:")
if len(zeros) == 0:
    print("Nenhum zero finito")

print("\nPARAMETROS:")
print(f"Resistencia termica: {R_th:.2f} °C/W")
print(f"Capacitancia termica: {C_th:.2f} J/°C")
print(f"Constante de tempo: {tau:.2f} s")
print(f"Ganho estatico: {K:.2f} °C/W")
print(f"Temperatura inicial: {T_amb:.2f} °C")
print(f"Temperatura final: {T_final:.2f} °C")
print(f"Elevacao final: {theta_final:.2f} °C")
print(f"Potencia aplicada: {P:.2f} W")

print("\nINDICADORES DE DESEMPENHO:")
print(f"Tempo de 63,2%: {tau:.2f} s")
print(f"Tempo de 95%: {-tau * np.log(0.05):.2f} s")
print(f"Tempo de 98%: {-tau * np.log(0.02):.2f} s")
print("Sobressinal: 0%")

# ============================================================
# TABELA EM MULTIPLOS DA CONSTANTE DE TEMPO
# ============================================================

print("\n" + "=" * 100)
print("RESPOSTA TEMPORAL EM MULTIPLOS DA CONSTANTE DE TEMPO")
print("=" * 100)

print(
    f"{'Tempo(s)':>10} "
    f"{'Temperatura':>15} "
    f"{'Elevacao':>13} "
    f"{'Pot. dissipada':>16} "
    f"{'Taxa aquec.':>15} "
    f"{'Energia(J)':>14}"
)

for n in range(6):

    t = n * tau

    theta_t = K * P * (1 - np.exp(-t / tau))
    temp_t = T_amb + theta_t
    p_diss = theta_t / R_th
    taxa = (P - p_diss) / C_th
    energia_t = C_th * theta_t

    print(
        f"{t:10.1f} "
        f"{temp_t:15.2f} "
        f"{theta_t:13.2f} "
        f"{p_diss:16.2f} "
        f"{taxa:15.5f} "
        f"{energia_t:14.2f}"
    )

# ============================================================
# GRAFICOS
# ============================================================

fig, ax = plt.subplots(2, 2, figsize=(13, 9))

# ------------------------------------------------------------
# Grafico 1: Temperatura
# ------------------------------------------------------------

ax[0, 0].plot(
    tempo,
    temperatura,
    linewidth=2,
    label="Temperatura do corpo"
)

ax[0, 0].axhline(
    T_final,
    linestyle="--",
    label="Temperatura final"
)

ax[0, 0].axvline(
    tau,
    linestyle=":",
    label="1 constante de tempo"
)

ax[0, 0].set_title("Temperatura do corpo")
ax[0, 0].set_xlabel("Tempo (s)")
ax[0, 0].set_ylabel("Temperatura (°C)")
ax[0, 0].grid(True)
ax[0, 0].legend()

# ------------------------------------------------------------
# Grafico 2: Potencia fornecida e dissipada
# ------------------------------------------------------------

ax[0, 1].plot(
    tempo,
    np.full_like(tempo, P),
    linestyle="--",
    label="Potencia fornecida"
)

ax[0, 1].plot(
    tempo,
    P_dissipada,
    linewidth=2,
    label="Potencia dissipada"
)

ax[0, 1].set_title("Balanço de potência térmica")
ax[0, 1].set_xlabel("Tempo (s)")
ax[0, 1].set_ylabel("Potência (W)")
ax[0, 1].grid(True)
ax[0, 1].legend()

# ------------------------------------------------------------
# Grafico 3: Taxa de aquecimento
# ------------------------------------------------------------

ax[1, 0].plot(
    tempo,
    taxa_aquecimento,
    linewidth=2,
    label="Taxa de aquecimento"
)

ax[1, 0].set_title("Taxa de variação da temperatura")
ax[1, 0].set_xlabel("Tempo (s)")
ax[1, 0].set_ylabel("Taxa (°C/s)")
ax[1, 0].grid(True)
ax[1, 0].legend()

# ------------------------------------------------------------
# Grafico 4: Energia armazenada
# ------------------------------------------------------------

ax[1, 1].plot(
    tempo,
    energia,
    linewidth=2,
    label="Energia armazenada"
)

ax[1, 1].axhline(
    C_th * theta_final,
    linestyle="--",
    label="Energia final"
)

ax[1, 1].set_title("Energia térmica armazenada")
ax[1, 1].set_xlabel("Tempo (s)")
ax[1, 1].set_ylabel("Energia (J)")
ax[1, 1].grid(True)
ax[1, 1].legend()

# ============================================================
# FINALIZACAO E SALVAMENTO
# ============================================================

fig.suptitle(
    "Analise Dinamica de um Sistema Termico de Primeira Ordem",
    fontsize=14
)

plt.tight_layout()

PASTA_FIGURAS = Path(__file__).resolve().parent.parent / "figuras"
PASTA_FIGURAS.mkdir(parents=True, exist_ok=True)

caminho = PASTA_FIGURAS / "Figura_6.png"

plt.savefig(caminho, dpi=300, bbox_inches="tight")

plt.show()

print("\nGrafico salvo em:", caminho)

# ============================================================
# VERIFICACAO DO REGIME PERMANENTE
# ============================================================

print("\nVERIFICACAO DO REGIME PERMANENTE")
print(f"Potencia fornecida: {P:.4f} W")
print(f"Potencia dissipada no final: {P_dissipada[-1]:.4f} W")
print(f"Taxa de aquecimento final: {taxa_aquecimento[-1]:.8f} °C/s")
print(f"Energia armazenada no final: {energia[-1]:.2f} J")

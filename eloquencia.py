import matplotlib.patches as patches
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider


def gerar_fibonacci(n):
  seq = [1, 1]
  for i in range(2, n):
    seq.append(seq[-1] + seq[-2])
  return seq


passos_iniciais = 10
max_passos = 20
fib_completo = gerar_fibonacci(max_passos)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
plt.subplots_adjust(bottom=0.22)


def atualizar_grafico(val):
  passos = int(slider_passos.val)
  fib = fib_completo[:passos]

  ax1.clear()
  ax2.clear()

  min_x, max_x = 0, 1
  min_y, max_y = 0, 1

  angulos = [(270, 360), (0, 90), (90, 180), (180, 270)]
  centros = [(0, 1), (0, 0), (1, 0), (1, 1)]

  for i, lado in enumerate(fib):
    if i == 0:
      x, y = 0, 0
      dir_idx = 0
    else:
      dir_idx = i % 4
      if dir_idx == 0:
        x, y = max_x, min_y
        max_x += lado
      elif dir_idx == 1:
        x, y = min_x, max_y
        max_y += lado
      elif dir_idx == 2:
        min_x -= lado
        x, y = min_x, min_y
      elif dir_idx == 3:
        min_y -= lado
        x, y = min_x, min_y

    quadrado = patches.Rectangle(
        (x, y),
        lado,
        lado,
        facecolor="#e3f2fd",
        edgecolor="#1565c0",
        linewidth=1.5,
    )
    ax1.add_patch(quadrado)

    if lado >= fib[-1] * 0.06:
      ax1.text(
          x + lado / 2,
          y + lado / 2,
          str(lado),
          ha="center",
          va="center",
          fontsize=9,
          color="#0d47a1",
          fontweight="bold",
      )

    cx = x + centros[dir_idx][0] * lado
    cy = y + centros[dir_idx][1] * lado
    t1, t2 = angulos[dir_idx]
    arco = patches.Arc(
        (cx, cy), lado * 2, lado * 2, theta1=t1, theta2=t2, color="#d32f2f", lw=2
    )
    ax1.add_patch(arco)

  margem_x = (max_x - min_x) * 0.05
  margem_y = (max_y - min_y) * 0.05
  ax1.set_xlim(min_x - margem_x, max_x + margem_x)
  ax1.set_ylim(min_y - margem_y, max_y + margem_y)
  ax1.set_aspect("equal")
  ax1.set_title(f"Espiral de Fibonacci ({passos} passos)")
  ax1.grid(True, linestyle="--", alpha=0.4)

  ax2.plot(
      range(1, passos + 1),
      fib,
      marker="o",
      color="#2e7d32",
      linewidth=2,
      markersize=6,
  )
  ax2.set_title("Crescimento da Sequência")
  ax2.set_xlabel("Passo (n)")
  ax2.set_ylabel("Valor")
  ax2.grid(True, linestyle="--", alpha=0.4)

  fig.canvas.draw_idle()


ax_slider = fig.add_axes([0.25, 0.08, 0.5, 0.04])
slider_passos = Slider(
    ax=ax_slider,
    label="Passos (n) ",
    valmin=2,
    valmax=max_passos,
    valinit=passos_iniciais,
    valstep=1,
)

slider_passos.on_changed(atualizar_grafico)
atualizar_grafico(passos_iniciais)
plt.show()

import numpy as np
import math
import matplotlib.cm as cm
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.widgets import Button, Slider
from matplotlib import colors as mcolors



def assignment_history_frame(ax, assignment, profit, m, n):
    ax.clear()

    # Координати задач
    grid_size = int(math.ceil(math.sqrt(n)))
    task_positions = []
    for j in range(n):
        row = j // grid_size
        col = j % grid_size
        x = col * 3
        y = row * 3
        task_positions.append((x, y))

    # Висота й ширина графа
    max_x = grid_size * 3
    max_y = grid_size * 3

    # Позиції агентів
    agent_x = -4
    agent_y = np.linspace(0, max_y - 3, m)

    # Кольори агентів
    if m <= 10:
        agent_colors = ['red', 'blue', 'orange', 'purple', 'brown', 
                        'pink', 'cyan', 'magenta', 'navy', 'gold'][:m]
    else:
        cmap = cm.get_cmap('tab20', m)
        agent_colors = [cmap(i) for i in range(m)]

    # Малюємо агентів
    for i in range(m):
        base_color = agent_colors[i]
        r, g, b = mcolors.to_rgb(base_color)

        rect = patches.Rectangle((agent_x - 0.6, agent_y[i] - 0.6), 1.2, 1.2, facecolor=base_color, edgecolor="black")
        ax.add_patch(rect)

        # Автовибір чорного/білого тексту для контрастності
        brightness = (r*0.299 + g*0.587 + b*0.114)
        text_color = "black" if brightness > 0.6 else "white"

        ax.text(agent_x, agent_y[i], f"A{i}", ha="center", va="center", fontsize=10, color=text_color)

    # Малюємо завдання поверх стрілок
    for j, (x, y) in enumerate(task_positions):
        agent_id = assignment[j]
        base_color = agent_colors[agent_id]
        r, g, b = mcolors.to_rgb(base_color)

        circ = patches.Circle(
            (x, y),
            0.6,
            facecolor=(r, g, b),
            edgecolor="black",
            linewidth=1.0,
            zorder=6
        )
        ax.add_patch(circ)

        brightness = (r*0.299 + g*0.587 + b*0.114)
        text_color = "black" if brightness > 0.6 else "white"

        ax.text(x, y, f"T{j}", ha="center", va="center",
                fontsize=8, color=text_color, zorder=7)

    # Малюємо стрілки
    arrows = []
    for j, agent_id in enumerate(assignment):
        tx, ty = task_positions[j]
        arrow = ax.annotate(
            "",
            xy=(tx - 0.6, ty),
            xytext=(agent_x + 0.6, agent_y[agent_id]),
            arrowprops=dict(arrowstyle="->", color=agent_colors[agent_id], lw=1.5)
        )
        arrows.append(arrow)

    # Параметри візуалізації
    ax.set_xlim(agent_x - 5, max_x + 3)
    ax.set_ylim(-3, max_y + 3)
    ax.set_aspect("equal")
    ax.axis("off")

    # Відображення profit
    if profit is not None:
        ax.text(0, 0.86, f"Profit: {profit}", transform=ax.transAxes,
                ha="center", va="bottom", fontsize=16, color="darkred")

    return arrows



def assignment_history_animate(assignments_history, profits_history, m, n):
    plt.ion()
    fig, ax = plt.subplots(figsize=(20, 10))
    plt.subplots_adjust(top=1.1)

    num_frames = len(assignments_history)
    current_frame = [0]

    # Малюємо перший кадр
    arrows_visible = [True]
    arrows = assignment_history_frame(ax, assignments_history[0], profits_history[0], m, n)

    # Слайдер
    ax_slider = plt.axes([0.15, 0.1, 0.7, 0.04])
    slider = Slider(ax_slider, "Iteration", 0, num_frames - 1,
                    valinit=0, valstep=1)

    # Кнопки
    playing = [False]

    ax_prev = plt.axes([0.05, 0.03, 0.15, 0.07])
    b_prev = Button(ax_prev, "Previous")

    ax_next = plt.axes([0.80, 0.03, 0.15, 0.07])
    b_next = Button(ax_next, "Next")

    ax_play = plt.axes([0.425, 0.03, 0.15, 0.07])
    b_play = Button(ax_play, "Play / Pause")

    ax_arrow = plt.axes([0.6, 0.03, 0.1, 0.07])
    b_arrow = Button(ax_arrow, "Show/Hide Arrows")

    # Оновлення кадру
    def update_frame(idx):
        nonlocal arrows
        arrows = assignment_history_frame(ax, assignments_history[idx], profits_history[idx], m, n)
        for arr in arrows:
            arr.set_visible(arrows_visible[0])
        fig.canvas.draw_idle()

    def on_slider(val):
        current_frame[0] = int(slider.val)
        update_frame(current_frame[0])

    slider.on_changed(on_slider)

    # Логіка кнопок
    def prev(event):
        if current_frame[0] > 0:
            current_frame[0] -= 1
            slider.set_val(current_frame[0])

    def next(event):
        if current_frame[0] < num_frames - 1:
            current_frame[0] += 1
            slider.set_val(current_frame[0])

    def play(event):
        playing[0] = not playing[0]
        while playing[0] and current_frame[0] < num_frames - 1:
            current_frame[0] += 1
            slider.set_val(current_frame[0])
            plt.pause(0.2)

    def toggle_arrows(event):
        arrows_visible[0] = not arrows_visible[0]
        for arr in arrows:
            arr.set_visible(arrows_visible[0])
        fig.canvas.draw_idle()

    b_prev.on_clicked(prev)
    b_next.on_clicked(next)
    b_play.on_clicked(play)
    b_arrow.on_clicked(toggle_arrows)

    plt.show(block=True)

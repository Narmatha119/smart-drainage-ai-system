import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def simulate_flood(dtm, path="output/maps/flood_animation.gif"):
    dtm = np.nan_to_num(dtm)

    frames = []
    water = np.zeros_like(dtm)

    fig, ax = plt.subplots()

    def update(frame):
        ax.clear()

        # water rises step by step
        threshold = np.percentile(dtm, 20 + frame*2)

        flood = dtm < threshold
        water[flood] += 0.05

        ax.imshow(dtm, cmap='terrain')
        ax.imshow(water, cmap='Blues', alpha=0.6)

        ax.set_title(f"Flood Simulation Step {frame}")

    ani = animation.FuncAnimation(fig, update, frames=20, repeat=False)

    ani.save(path, writer='pillow', fps=2)
    plt.close()

    print("Flood animation saved!")
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Rectangle, Circle

t = np.linspace(0, 3.65, 1000, endpoint=True)

def yball(t):
    return 12 + 18*t - 0.5*9.81*t*t

def vball(t):
    return 18 - 9.81*t

def yelev(t):
    return 5 + 2*t

def velev(t):
    return 2.0

fig, ax = plt.subplots()
ax.set_aspect('equal', adjustable='box')
ax.tick_params(axis='x', which='both', bottom=False, top=False, labelbottom=False)

ax.set_xlim(-5, 5)
ax.set_ylim(0, 35)

ballrad = 0.6
ball = ax.add_patch(Circle((0, yball(0) + ballrad), radius=ballrad))

elevwidth = 5
elevheight = 0.5
elev = ax.add_patch(Rectangle((0 - elevwidth/2, yelev(0) - elevheight),
                              elevwidth, elevheight, color='purple', alpha=0.7))

# Velocity vector setup (scale=3 means 3 m/s = 1 axis unit)
vel_scale = 1.5
ball_vel_arrow = ax.quiver(
    0, yball(0) + ballrad, 0, vball(0),
    angles='xy', scale_units='xy', scale=vel_scale,
    color='tab:red', width=0.015, zorder=5
)
elev_vel_arrow = ax.quiver(
    1.5, yelev(0), 0, velev(0),
    angles='xy', scale_units='xy', scale=vel_scale,
    color='purple', width=0.015, zorder=5
)

axtext = fig.add_axes([0.4, 0.9, 0.2, 0.05])
axtext.axis("off")
time_text = axtext.text(0.5, 0.5, "t=0.0", ha="center", va="top")

def update(t):
    time_text.set_text(f"t={t:.2f}")
    
    ye = yelev(t)
    ve = velev(t)
    elev.set_xy((0 - elevwidth/2, ye - elevheight))
    
    if yball(t) < ye:
        yb = ye + ballrad
        vb = ve  # Ball moves with the elevator after landing
    else:
        yb = yball(t) + ballrad
        vb = vball(t)
        
    ball.set_center((0, yb))
    
    # Update velocity arrows (position and U, V components)
    ball_vel_arrow.set_offsets([[0, yb]])
    ball_vel_arrow.set_UVC(0, vb)
    
    elev_vel_arrow.set_offsets([[1.5, ye]])
    elev_vel_arrow.set_UVC(0, ve)
    
    return time_text, ball, elev, ball_vel_arrow, elev_vel_arrow

fps = 60
duration = t[-1] - t[0]
n_frames = int(duration * fps) + 1

ani = animation.FuncAnimation(
    fig,
    func=update,
    blit=True,
    interval=1000.0 / fps,
    frames=np.linspace(t[0], t[-1], n_frames, endpoint=True)
)

Writer = animation.writers['ffmpeg']
writer = Writer(fps=fps, metadata=dict(artist='Kevin Dusling'), bitrate=1800)

# Save the animation
ani.save('SP1-3.mp4', writer=writer)

plt.show()
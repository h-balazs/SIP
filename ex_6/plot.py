
import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("Results_low.csv")

# Remove summary rows (Min, Max, Mean, SD)
data = data[data["Label"].isna()]

# Create figure
fig, ax = plt.subplots(figsize=(10, 10))

# Plot individual trajectories
for trajectory_id, trajectory in data.groupby("Trajectory"):

    # Sort by frame
    trajectory = trajectory.sort_values("Frame")

    x = trajectory["x"].values
    y = trajectory["y"].values

    # Plot trajectory
    ax.plot(x, y, alpha=0.25, linewidth=0.8)

    # Starting point
    ax.scatter(x[0], y[0], color="green", s=8, zorder=3)

    # Ending point
    ax.scatter(x[-1], y[-1], color="red", s=8, zorder=3)

# Formatting
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_title("Particle Trajectories")
ax.set_aspect("equal", adjustable="box")
ax.grid(True, alpha=0.3)

plt.tight_layout()

# Save and display
plt.savefig("trajectories.png", dpi=300)
plt.show()

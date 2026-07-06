import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Random number generator (fixed seed for reproducibility)
rng = np.random.default_rng(seed=42)

# Generate 500 days of observations
days = np.arange(500)

# Simulate normalized stellar brightness with Gaussian noise
flux = rng.normal(loc=1.0, scale=0.0001, size=500)

# Simulate a 1.5% planetary transit
flux[200:220] *= 0.985

# Create a DataFrame
df = pd.DataFrame({
    "Day": days,
    "Flux": flux
})

# Save synthetic data
df.to_csv("data/fake_star.csv", index=False)

# Plot the light curve
plt.figure(figsize=(12, 5))
plt.plot(df["Day"], df["Flux"], linewidth=1)

plt.title("Synthetic Stellar Light Curve")
plt.xlabel("Observation Day")
plt.ylabel("Normalized Flux")

plt.grid(True)
plt.ylim(0.98, 1.01)

# Highlight the transit region
plt.axvspan(200, 220, alpha=0.2)

# Save and display the figure
plt.savefig("images/light_curve.png", dpi=300)
plt.show()
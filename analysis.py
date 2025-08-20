# marimo notebook
# email: 24f2001915@ds.study.iitm.ac.in

import marimo as mo

app = mo.App()

# --- Cell 1: Input widget ---
# User selects a sample size using a slider
@app.cell
def slider_input():
    slider = mo.ui.slider(10, 200, step=10, value=50, label="Sample Size")
    return slider

# --- Cell 2: Generate data depending on slider ---
# The data here depends on the slider input above
@app.cell
def generate_data(slider_input):
    import numpy as np
    x = np.linspace(0, 10, slider_input.value)
    y = np.sin(x) + np.random.normal(0, 0.1, len(x))
    return x, y

# --- Cell 3: Visualization ---
# Visualization depends on generated data
@app.cell
def plot_data(generate_data):
    import matplotlib.pyplot as plt
    x, y = generate_data
    fig, ax = plt.subplots()
    ax.plot(x, y, label="Noisy Sine Curve")
    ax.legend()
    return fig

# --- Cell 4: Dynamic Markdown ---
# Markdown updates based on slider value
@app.cell
def dynamic_text(slider_input):
    return mo.md(f"### Current Sample Size: {slider_input.value} 🔢")

if __name__ == "__main__":
    app.run()

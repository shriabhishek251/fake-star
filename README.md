# ⭐ Fake Star – Synthetic Exoplanet Transit Simulation

Project 1 of the **ExoFusion** roadmap.

This project simulates the light curve of a star by generating synthetic brightness observations and injecting a planetary transit. It serves as an introduction to time-series data manipulation, visualization, and scientific data handling using Python.

---

## 📌 Objective

Create a synthetic stellar light curve by:

- Generating 500 days of normalized brightness observations
- Simulating realistic telescope noise
- Injecting a 1.5% planetary transit
- Organizing the data using Pandas
- Visualizing the resulting light curve with Matplotlib

---

## 🛠️ Tech Stack

- Python
- NumPy
- Pandas
- Matplotlib

---

## 📂 Project Structure

```
fake-star/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   └── fake_star.csv
│
└── images/
    └── light_curve.png
```

---

## 📊 Output

The project generates:

- A synthetic dataset (`fake_star.csv`)
- A plotted stellar light curve (`light_curve.png`)

The highlighted region represents a simulated planetary transit where the observed stellar brightness decreases by approximately **1.5%**.

---

## 🚀 How to Run

Clone the repository:

```bash
git clone https://github.com/your-username/fake-star.git
cd fake-star
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

---

## 📖 Concepts Learned

- NumPy random number generation
- Gaussian noise simulation
- Time-series data
- Data manipulation with Pandas
- Data visualization using Matplotlib
- Exporting datasets to CSV

---

## 🔮 Future Improvements

- Generate realistic U-shaped transit profiles
- Simulate multiple planetary transits
- Introduce stellar variability
- Detect transits automatically using signal processing techniques
- Replace synthetic data with real Kepler/TESS observations

---

## 📷 Preview

Add the generated plot here after running the project.

```
![Synthetic Light Curve](images/light_curve.png)
```

---

## 👨‍💻 Author

**Abhishek Kumar**

Built as part of the **ExoFusion** learning roadmap for exoplanet detection and the Bharat Antariksh Hackathon.
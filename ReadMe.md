# 🌤️ Weather & Activities App

🌍 Real-time weather via Open‑Meteo, with activity suggestions and a modern Streamlit UI.

![Python](https://img.shields.io/badge/Python-3.13-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

**A lightweight Python app with both CLI and web dashboard that fetches live weather and suggests activities based on current conditions.**

🎥 Optional demo: **[Video](https://youtu.be/h_1Ll4w68Gs)**

---

## 🌟 Overview

The **Weather & Activities App** is available in CLI and **Streamlit web interface** versions:

- Fetches current weather using the **Open‑Meteo API**
- Approximates **local time** based on city longitude
- Suggests **indoor/outdoor activities** tailored to the weather
- Features an **interactive web dashboard** built with Streamlit

---

## ✨ Features

- **Real-time Weather**: Open‑Meteo Geocoding & Forecast APIs
- **Weather Codes**: Maps raw codes to human-friendly conditions
- **Activity Suggestions**: Indoor/outdoor based on current conditions
- **Local Time Approximation**: `longitude / 15` hour offset
- **Interactive UI**: Plotly charts and polished Streamlit design

---

## 📂 Project Structure

```plaintext
Weather-Activities-App/
├── project.py        # CLI application
├── app.py            # Streamlit web application 🌐
├── test_project.py   # Unit tests (activities, time conversion, weather codes)
├── requirements.txt  # Python dependencies
└── ReadMe.md         # Project documentation
```

---

## ⚙️ Installation (Windows PowerShell)

```powershell
# (optional) create and activate a virtual environment
python -m venv .venv
& ".\.venv\Scripts\Activate.ps1"

# install dependencies
pip install -r .\requirements.txt
```

---

## 🚀 Usage

### Web Application (Recommended)

```powershell
# using Streamlit on PATH
streamlit run .\app.py

# if Streamlit isn’t on PATH, run via Python
python -m streamlit run .\app.py
```

Open your browser at `http://localhost:8501`.

### CLI Application

```powershell
python .\project.py
```

---

## 🧪 Testing

```powershell
# using pytest (if installed)
pytest .\test_project.py

# using Python’s unittest (built-in)
python -m unittest .\test_project.py
```

---

## 📄 License

MIT — see the [LICENSE](LICENSE) file.

---

## 👨‍💻 Author

**[A. Jayavanth](https://github.com/jayavanth18)**

[GitHub](https://github.com/jayavanth18) · [LinkedIn](https://www.linkedin.com/in/jayavanth18/)

⭐ If this repo helped you, consider giving it a star!

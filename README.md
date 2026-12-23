# 🏎️ Telemetry Dash

Collect, analyze and visualize car data through the OBD-II port.

## 📋 About This Project

I'm a student who got hooked on the world of engines, and I'm building this in my spare time to understand how my car behaves. I have little experience in this field, so I'm learning as I go.

**This project is developed with the assistance of AI.**

## 🧩 Architecture

Telemetry Dash has a **mixed Python + C# architecture**. This README covers the **Python part only**, which handles data logging, analysis and plotting.

## 🚗 Test Setup

- Fiat Grande Punto 1.3 Multijet (2005)
- ELM327 USB adapter
- Windows

## ✨ Features (Python part)

> ⚠️ Not yet tested on the car.

- Logs engine RPM to a CSV file, one file per session (`data/session_YYYYMMDD_HHMMSS.csv`)
- Computes average, minimum and maximum
- Plots RPM over time, with an average line
- Compares two sessions
- Lists the PIDs supported by the car

## 🚀 Getting Started

1. Install the dependencies:
```
pip install -r requirements.txt
```
2. Check the port and data folder settings in `config.py`.
3. With the engine running, list the supported PIDs (saved to `pid_supportati.txt`):
```
python list_pids.py
```
4. Use `main.py` with one of these commands: `log`, `plot`, `compare`.

## 🗂️ Project Structure (Python part)

| File | What it does |
|------|--------------|
| `main.py` | Entry point: `log`, `plot`, `compare` |
| `config.py` | Port and data folder |
| `logger.py` | Reads RPM and saves it to CSV |
| `analysis.py` | Loads CSV files and computes average/min/max |
| `plots.py` | Session plot and two-session comparison |
| `list_pids.py` | Lists the PIDs supported by the car |
| `requirements.txt` | `obd`, `pandas`, `matplotlib` |

## 🔄 Roadmap

- [ ] First test on the car
- [ ] Turbo boost pressure (`boost_kpa`), once the supported PIDs are known
- [ ] Telemetry dashboard
- [ ] Preliminary vehicle performance analysis

## 👤 Author

Developed by [@zPinguzz](https://github.com/zPinguzz) as a personal learning project.

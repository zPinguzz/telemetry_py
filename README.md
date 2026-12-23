🏎️ Car OBD Data Analysis

A small Python tool that records engine speed from my car’s OBD-II diagnostics port and lets me compare drives on a graph.
📋 About This Project
I started this project to learn how to work with real vehicle data. My first question was simple: how does engine speed change over the course of a drive? I’m building the tool one step at a time, starting with RPM (engine revolutions per minute).
✨ What It Does Right Now
Records RPM from the car and saves each session as a separate CSV file.
Plots a session with elapsed time on the horizontal axis and a dashed red line showing the average.
Compares drives by overlaying their readings, with each session starting at zero seconds.
Calculates basic statistics through the Python function `summary()` in `analysis.py`: mean, minimum and maximum for each available metric.
The logger currently records RPM. If you already have a CSV with a `boost_kpa` column, the analysis and plotting tools can also use those boost pressure readings.
🔧 What You Need
Python 3.9 or newer and the three packages below.
For live recording: a vehicle that supports OBD-II engine RPM readings and a compatible OBD-II adapter, such as an ELM327 connected to your computer.
For reviewing a session: a CSV with `time_s` and `rpm` is enough. You can do this with the adapter unplugged.
From the folder containing `main.py`, install the packages:
```bash
python -m pip install obd pandas matplotlib
```
🚀 How to Use It
Start the tool from your terminal:
```bash
   python main.py
   ```
Record a session. Connect the adapter, then type `log` at the program’s prompt. Press Ctrl+C to finish recording and return to the prompt. The logger prints the path to your CSV under `data/`. Each row contains the elapsed time in seconds and the engine speed in RPM.
Plot a session. At the same prompt, type `graph` followed by the path printed by the logger. For example:
```text
   graph data/session_20261223_093000.csv
   ```
Compare two sessions. Replace these example paths with your own:
```text
   compare data/session_20261223_093000.csv data/session_20261223_101500.csv
   ```
The graph lines up the recordings by elapsed time, so you can compare what the engine was doing, for example, ten seconds into each session.
Adapter connection: The logger tries to find the port automatically. If you know the port, you can set it in `config.py` (for example, `PORT = "COM3"` on Windows).
🧩 Project Structure
File	What it does
`main.py`	Runs the interactive prompt for recording, plotting and comparing sessions.
`logger.py`	Connects to the adapter, reads RPM and writes timestamped CSV files.
`analysis.py`	Loads session data with pandas and calculates summary statistics.
`graph.py`	Draws single-session and comparison plots with Matplotlib.
`config.py`	Sets the adapter port and the folder where recordings are saved.
📅 What’s Next
[ ] Build an initial telemetry dashboard.
[ ] Use recorded sessions for a first look at vehicle performance.
👤 Author
Developed by @zPinguzz. This is a personal learning project in automotive telemetry and data analysis, built with AI assistance.

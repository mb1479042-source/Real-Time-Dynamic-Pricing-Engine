# 🚀 Real-Time E-Commerce Dynamic Pricing Engine

[![Python Version](https://img.shields.io/badge/python-3.14+-blue.svg)](https://www.python.org/)
[![Streamlit Framework](https://img.shields.io/badge/frontend-Streamlit-FF4B4B.svg)](https://streamlit.io/)
[![Machine Learning](https://img.shields.io/badge/ML--Model-XGBoost-0172B2.svg)](https://xgboost.readthedocs.io/)
[![Database](https://img.shields.io/badge/Database-SQLite-003B57.svg)](https://www.sqlite.org/)

An intelligent, end-to-end data pipeline that simulates a live e-commerce marketplace and applies **Machine Learning (XGBoost)** to dynamically optimize product prices in real-time based on competitor rates, live demand scores, and inventory stock levels.

---

## 🎯 Key Features

* **Real-Time Data Simulation:** Continuously generates live market streams (competitor pricing fluctuations and rapid demand shifts) using an independent background pipeline.
* **Machine Learning Core:** Uses an **XGBoost Regressor** model to analyze shifting market parameters and instantly calculate optimal price points.
* **Interactive Visual Dashboard:** A responsive web application built with **Streamlit** featuring glowing metric cards, real-time running line graphs tracking price history, and live database tables.
* **Lightweight Storage Architecture:** Utilizes an in-built, thread-safe **SQLite** database pipeline, eliminating the need for heavy external database configurations.

---

## ⚙️ Architecture & Data Flow

```text
  [ simulation.py ]  ──(Writes Live Updates)──►  [ market.db (SQLite) ]
         │                                               ▲
         ▼                                               │
  Generates Competitor Prices                     Fetches Live Feeds
  & Real-Time Demand Scores                              │
                                                         ▼
                                                 [ train_model.py ]
                                                         │
                                               Trains XGBoost Model
                                                         │
                                                         ▼
  [ Browser Dashboard ] ◄──(Pushes Data View)───  [ app.py (Streamlit) ]

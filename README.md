# RAKSHA - Defence Network Security & Covert Channel Monitor

## About Project

The RAKSHA platform uses the **UNSW-NB15** network intrusion benchmark dataset (`UNSW_NB15_testing-set.csv`), created by the Cyber Range Lab at UNSW Canberra. It captures real modern normal network activities alongside nine contemporary attack families (`Generic`, `Exploits`, `Fuzzers`, `DoS`, `Reconnaissance`, `Analysis`, `Backdoor`, `Shellcode`, `Worms`).

Inside RAKSHA, this dataset powers a machine learning intrusion classifier (`RandomForestClassifier` at 95.04% accuracy and 0.9544 F1) that monitors dedicated non-internet military communication bearers connecting Indian Armed Forces commands, forward postings, family welfare hubs, and overseas defence attache missions, with AES-256-GCM encryption, ephemeral key rotation, autonomous channel failover, and SHA-256 Proof-of-Work auditing.

## Key Features

- **proto / service / state:** Transport protocol, network service, and connection state indicators.
- **dur / spkts / dpkts / sbytes / dbytes:** Flow duration, packet counts, and byte volumes across source and destination.
- **rate / sttl / dttl / sload / dload:** Packet transmission rate, Time-to-Live values, and directional bitrates.
- **sjit / djit / smean / dmean:** Source/destination jitter and mean packet sizes.
- **attack_cat / label:** Attack family classification and binary intrusion target (`0` = Normal, `1` = Intrusion).

## Potential Applications

- Real-time network security monitoring for air-gapped and dedicated defence communication networks.
- Automated anomaly detection, ephemeral key rotation, and autonomous bearer failover for personnel and family hubs.
- Immutable SHA-256 Proof-of-Work audit logging and batch flow CSV telemetry screening.

## Learning Objectives

- Build an end-to-end, reproducible Python and Jupyter (`EDA.ipynb`) machine learning workflow on UNSW-NB15.
- Compare `LogisticRegression`, `RandomForestClassifier`, and `XGBClassifier` using Accuracy, Precision, Recall, F1 Score, and Confusion Matrix.
- Deploy a dark-mode Network Security Monitoring dashboard (`app.py`) on Streamlit Community Cloud.

## Project Characteristics

- **Rows:** 82,332 network flow records (`data/UNSW_NB15_testing-set.csv`)
- **Columns:** 45 features and target labels
- **Format:** CSV (`data/UNSW_NB15_testing-set.csv` and `cleaned_unsw_nb15.csv`)
- **Domain:** Network Intrusion Detection, Defence Communications, and Cyber Forensics

This project is structured for reproducible exploration and clean deployment on Streamlit Community Cloud.

## Live App

[https://anand0295-raksha-app-q1tsol.streamlit.app/](https://anand0295-raksha-app-q1tsol.streamlit.app/)

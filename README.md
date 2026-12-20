# RAKSHA - Defence Network Security & Covert Channel Monitor

## About Dataset

The RAKSHA platform uses the **UNSW-NB15** network intrusion benchmark dataset (`UNSW_NB15_testing-set.csv`), created by the Cyber Range Lab of the Australian Centre for Cyber Security (ACCS) at UNSW Canberra. It captures real modern normal network activities alongside nine synthetic contemporary attack families: `Generic`, `Exploits`, `Fuzzers`, `DoS`, `Reconnaissance`, `Analysis`, `Backdoor`, `Shellcode`, and `Worms`.

Inside RAKSHA, this dataset powers the machine learning intrusion classifier that monitors dedicated non-internet military communication bearers connecting Indian Armed Forces commands, forward postings, family welfare hubs, and overseas defence attaché missions. When packet-level anomalies indicate probing or channel compromise, RAKSHA triggers autonomous bearer failover and counter-intrusion tracing.

## Dataset Features

- **proto:** Transport protocol used by the flow (e.g., `tcp`, `udp`, `arp`, `ospf`).
- **service:** Network service identified on the flow (e.g., `http`, `ftp`, `ssh`, `dns`, `none`).
- **state:** Connection state indicator (e.g., `FIN`, `INT`, `CON`, `REQ`, `RST`).
- **dur:** Total duration of the network flow in seconds.
- **spkts / dpkts:** Source-to-destination and destination-to-source packet counts.
- **sbytes / dbytes:** Source-to-destination and destination-to-source byte counts.
- **rate:** Packet transmission rate per second.
- **sttl / dttl:** Source and destination Time-to-Live (TTL) values.
- **sload / dload:** Source and destination bits per second.
- **sloss / dloss:** Source and destination packets retransmitted or dropped.
- **sjit / djit:** Source and destination jitter in milliseconds.
- **smean / dmean:** Mean packet size transmitted by source and destination.
- **ct_srv_src / ct_state_ttl / ct_dst_ltm / ct_src_ltm:** Connection-tracking behavioral counters across recent flows.
- **attack_cat:** Specific attack category (`Normal`, `Generic`, `Exploits`, `Fuzzers`, `DoS`, `Reconnaissance`, `Analysis`, `Backdoor`, `Shellcode`, `Worms`).
- **label:** Binary intrusion target (`0` = Normal, `1` = Intrusion).

## Potential Applications

- Real-time network security monitoring for air-gapped and dedicated defence communication networks.
- Automated anomaly detection and instant bearer failover for military personnel and family welfare channels in India and overseas.
- Counter-intrusion forensics and adversary geolocation logging onto an immutable SHA-256 Proof-of-Work ledger.
- Interactive ML benchmarking and operational readiness simulation via Streamlit Community Cloud.

## Learning Objectives

- Build an end-to-end, reproducible Python and Jupyter (`EDA.ipynb`) machine learning workflow on the real UNSW-NB15 dataset using `ColumnTransformer` and `Pipeline`.
- Compare `LogisticRegression`, `RandomForestClassifier`, and `XGBClassifier` using Accuracy, Precision, Recall, F1 Score, and Confusion Matrix.
- Implement AES-256-GCM payload encryption, SHA-256 Proof-of-Work blockchain auditing, and autonomous channel failover in Python.
- Deploy a dark-mode Network Security Monitoring dashboard (`app.py`) on Streamlit Community Cloud with version-resilient model loading.

## Dataset Characteristics

- **Rows:** 82,332 network flow records (`data/UNSW_NB15_testing-set.csv`)
- **Columns:** 45 features and target labels
- **Format:** CSV (`data/UNSW_NB15_testing-set.csv` and `cleaned_unsw_nb15.csv`)
- **Domain:** Network Intrusion Detection, Defence Communications, and Cyber Forensics

This dataset and application provide a complete Python and Jupyter conversion of the RAKSHA concept, ready for interactive deployment on Streamlit Community Cloud.

## Live App

[https://anand0295-raksha-python-app-m3sdnv.streamlit.app/](https://anand0295-raksha-python-app-m3sdnv.streamlit.app/)

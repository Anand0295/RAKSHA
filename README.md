# RAKSHA

non-internet military comms, channel failover, and reverse-hack forensics in python + streamlit. 95% F1 on 82k UNSW-NB15 flows.

## what it does
covert network security monitor for personnel and families across india and overseas. encrypts dispatches with aes-256-gcm, logs events to a sha-256 proof-of-work chain, and predicts channel intrusions using a random forest trained on 82,332 unsw-nb15 flows (95.04% accuracy, 0.9544 f1).

## what's not working / current limits
channel breaks and reverse-hack attacker ip/geo traces are simulated in software—it does not tap live satcom modems or real hardware rf links yet. uses a static demo passphrase instead of hsm-backed key rotation.

## live app
[https://anand0295-raksha-app-q1tsol.streamlit.app/](https://anand0295-raksha-app-q1tsol.streamlit.app/)

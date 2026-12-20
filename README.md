# RAKSHA

non-internet military comms, channel failover, ephemeral key rotation, and 95% F1 UNSW-NB15 intrusion detection on streamlit.

## what it does
covert network security monitor for personnel and families across india and overseas. encrypts dispatches with aes-256-gcm (with live 256-bit key rotation), logs events to a sha-256 proof-of-work chain, scores uploaded flow csvs in batch, and predicts channel intrusions on 82,332 unsw-nb15 flows (95.04% accuracy, 0.9544 f1).

## what's not working / current limits
no live hardware satcom/rf modem attached—channel breaks and reverse-hack attacker traces run in software simulation.

## live app
[https://anand0295-raksha-app-q1tsol.streamlit.app/](https://anand0295-raksha-app-q1tsol.streamlit.app/)

"""Core security, encryption, blockchain ledger, and channel failover engine for RAKSHA."""

from __future__ import annotations

import base64
import hashlib
import json
import os
import secrets
import time
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


DEMO_USERS: dict[str, dict[str, str]] = {
    "admin@mod.gov.in": {
        "password_hash": hashlib.sha256(b"demo123").hexdigest(),
        "name": "Brig. A. K. Sharma",
        "role": "Admin",
        "clearance": "TOP SECRET // SI",
        "posting": "New Delhi HQ (South Block)",
    },
    "analyst@mod.gov.in": {
        "password_hash": hashlib.sha256(b"analyst123").hexdigest(),
        "name": "Maj. R. Verma",
        "role": "Analyst",
        "clearance": "SECRET // COMINT",
        "posting": "Leh Northern Command",
    },
    "operator@mod.gov.in": {
        "password_hash": hashlib.sha256(b"operator123").hexdigest(),
        "name": "Capt. S. Nair",
        "role": "Operator",
        "clearance": "SECRET // TAC",
        "posting": "Mumbai Western Naval",
    },
    "family@mod.gov.in": {
        "password_hash": hashlib.sha256(b"family123").hexdigest(),
        "name": "M. Deshmukh",
        "role": "Family Liaison",
        "clearance": "RESTRICTED // WELFARE",
        "posting": "Pune Family Welfare Hub",
    },
}

PROTECTED_NODES: list[dict[str, Any]] = [
    {"node_name": "New Delhi HQ (South Block)", "region": "India", "latitude": 28.6139, "longitude": 77.2090, "unit_type": "Command"},
    {"node_name": "Leh Northern Command", "region": "India", "latitude": 34.1526, "longitude": 77.5771, "unit_type": "Personnel"},
    {"node_name": "Siachen Forward Post", "region": "India", "latitude": 35.4212, "longitude": 77.1095, "unit_type": "Personnel"},
    {"node_name": "Mumbai Western Naval", "region": "India", "latitude": 18.9220, "longitude": 72.8347, "unit_type": "Personnel"},
    {"node_name": "Jodhpur Air Force Stn", "region": "India", "latitude": 26.2511, "longitude": 73.0489, "unit_type": "Personnel"},
    {"node_name": "Tezpur Eastern Sector", "region": "India", "latitude": 26.6528, "longitude": 92.7926, "unit_type": "Personnel"},
    {"node_name": "Port Blair Tri-Service", "region": "India", "latitude": 11.6234, "longitude": 92.7265, "unit_type": "Personnel"},
    {"node_name": "Pune Family Welfare Hub", "region": "India", "latitude": 18.5204, "longitude": 73.8567, "unit_type": "Family"},
    {"node_name": "Bengaluru Family Node", "region": "India", "latitude": 12.9716, "longitude": 77.5946, "unit_type": "Family"},
    {"node_name": "London Defence Attache", "region": "Overseas", "latitude": 51.5074, "longitude": -0.1278, "unit_type": "Family"},
    {"node_name": "Abu Dhabi Mission Link", "region": "Overseas", "latitude": 24.4539, "longitude": 54.3773, "unit_type": "Family"},
    {"node_name": "Singapore Naval Liaison", "region": "Overseas", "latitude": 1.3521, "longitude": 103.8198, "unit_type": "Personnel"},
    {"node_name": "Tokyo Embassy Channel", "region": "Overseas", "latitude": 35.6762, "longitude": 139.6503, "unit_type": "Family"},
    {"node_name": "Moscow Defence Wing", "region": "Overseas", "latitude": 55.7558, "longitude": 37.6173, "unit_type": "Personnel"},
    {"node_name": "Washington Attache Net", "region": "Overseas", "latitude": 38.9072, "longitude": -77.0369, "unit_type": "Family"},
]

DEDICATED_CHANNELS: list[dict[str, Any]] = [
    {
        "channel_id": "SATCOM-IRNSS-01",
        "transport": "Dedicated Geo-Satellite Ka-Band (Non-Internet)",
        "encryption": "QKD-HYBRID-256",
        "frequency_band": "26.5 - 40.0 GHz",
        "priority": 1,
        "base_latency_ms": 34.0,
        "health_pct": 98.4,
        "status": "ACTIVE",
    },
    {
        "channel_id": "AFNET-OPTIC-02",
        "transport": "Air-Gapped Defence Optical Fiber Ring",
        "encryption": "AES-256-GCM",
        "frequency_band": "DWDM 1550 nm",
        "priority": 2,
        "base_latency_ms": 18.0,
        "health_pct": 99.1,
        "status": "STANDBY",
    },
    {
        "channel_id": "TAC-MESH-03",
        "transport": "Tactical Frequency-Hopping VHF/UHF Mesh",
        "encryption": "CHACHA20-POLY1305",
        "frequency_band": "225 - 400 MHz",
        "priority": 3,
        "base_latency_ms": 46.0,
        "health_pct": 95.8,
        "status": "STANDBY",
    },
    {
        "channel_id": "EMBASSY-VPN-04",
        "transport": "Diplomatic Point-to-Point MPLS Tunnel",
        "encryption": "QKD-HYBRID-256",
        "frequency_band": "Dedicated L2 Circuit",
        "priority": 4,
        "base_latency_ms": 58.0,
        "health_pct": 96.5,
        "status": "STANDBY",
    },
    {
        "channel_id": "NAVAL-ELF-05",
        "transport": "Maritime Satellite & ELF/VLF Relay",
        "encryption": "AES-256-GCM",
        "frequency_band": "3 - 30 kHz / X-Band",
        "priority": 5,
        "base_latency_ms": 64.0,
        "health_pct": 94.2,
        "status": "STANDBY",
    },
]

ADVERSARY_PROFILES: list[dict[str, Any]] = [
    {
        "origin_city": "Rawalpindi",
        "origin_country": "Pakistan",
        "origin_lat": 33.5651,
        "origin_lon": 73.0169,
        "asn": "AS17557 PTCL-AS",
        "attacker_ip": "119.155.42.198",
        "attack_vector": "Rogue Baseband & SS7 Signal Injection",
        "threat_actor": "APT-36 (Transparent Tribe)",
    },
    {
        "origin_city": "Chengdu",
        "origin_country": "China",
        "origin_lat": 30.5728,
        "origin_lon": 104.0668,
        "asn": "AS4134 CHINANET-BACKBONE",
        "attacker_ip": "182.148.77.214",
        "attack_vector": "Satellite Downlink Spoofing & MITM Relay",
        "threat_actor": "APT-41 / Unit 61398",
    },
    {
        "origin_city": "St. Petersburg",
        "origin_country": "Russia",
        "origin_lat": 59.9311,
        "origin_lon": 30.3609,
        "asn": "AS12389 ROSTELECOM",
        "attacker_ip": "95.161.224.83",
        "attack_vector": "Credential Replay & TLS Downgrade Probe",
        "threat_actor": "Sandworm Telemetry Unit",
    },
    {
        "origin_city": "Karachi",
        "origin_country": "Pakistan",
        "origin_lat": 24.8607,
        "origin_lon": 67.0011,
        "asn": "AS9541 CYBERNET-PK",
        "attacker_ip": "202.163.112.44",
        "attack_vector": "DNS/MPLS Route Hijack Attempt",
        "threat_actor": "SideCopy Proxy Relay",
    },
]


class EncryptionManager:
    """AES-256-GCM encryption, ephemeral key rotation, and SHA-256 hashing utility."""

    def __init__(self, passphrase: str = "RAKSHA_DEFENSE_KEY_2026_SECURE") -> None:
        salt = b"INDIAN_ARMY_MOD_SALT_V2"
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100_000,
        )
        self._key = kdf.derive(passphrase.encode("utf-8"))
        self._aes = AESGCM(self._key)
        self.key_epoch = 1

    def rotate_key(self) -> int:
        """Rotate to a fresh 256-bit ephemeral AES-GCM session key."""
        self._key = os.urandom(32)
        self._aes = AESGCM(self._key)
        self.key_epoch += 1
        return self.key_epoch

    def encrypt(self, payload: Any) -> dict[str, str]:
        """Encrypt JSON-serializable payload with AES-256-GCM."""
        iv = os.urandom(12)
        plaintext = json.dumps(payload, sort_keys=True).encode("utf-8")
        ciphertext = self._aes.encrypt(iv, plaintext, None)
        return {
            "iv": base64.b64encode(iv).decode("ascii"),
            "ciphertext": base64.b64encode(ciphertext).decode("ascii"),
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "algorithm": "AES-256-GCM",
        }

    def decrypt(self, encrypted_obj: dict[str, str]) -> Any:
        """Decrypt an AES-256-GCM payload dictionary."""
        iv = base64.b64decode(encrypted_obj["iv"])
        ciphertext = base64.b64decode(encrypted_obj["ciphertext"])
        plaintext = self._aes.decrypt(iv, ciphertext, None)
        return json.loads(plaintext.decode("utf-8"))

    @staticmethod
    def sha256_hash(data: Any) -> str:
        """Compute deterministic SHA-256 hex digest."""
        encoded = json.dumps(data, sort_keys=True).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()

    @staticmethod
    def generate_secure_token(length_bytes: int = 16) -> str:
        """Generate a cryptographically random hex token."""
        return secrets.token_hex(length_bytes)


@dataclass
class Block:
    """Single immutable block in the RAKSHA audit blockchain."""

    index: int
    timestamp: str
    data: dict[str, Any]
    previous_hash: str
    nonce: int = 0
    hash: str = ""

    def calculate_hash(self) -> str:
        raw = (
            f"{self.index}|{self.previous_hash}|{self.timestamp}|"
            f"{json.dumps(self.data, sort_keys=True)}|{self.nonce}"
        )
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()

    def mine_block(self, difficulty: int = 2) -> None:
        target = "0" * difficulty
        self.hash = self.calculate_hash()
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.calculate_hash()


class SecureLinkBlockchain:
    """Proof-of-Work SHA-256 ledger for secure links, failovers, and reverse-hack traces."""

    def __init__(self, difficulty: int = 2) -> None:
        self.difficulty = difficulty
        genesis = Block(
            index=0,
            timestamp=datetime.now(timezone.utc).isoformat(),
            data={"event": "GENESIS", "authority": "Indian Army HQ - Signals Directorate"},
            previous_hash="0" * 64,
        )
        genesis.mine_block(self.difficulty)
        self.chain: list[Block] = [genesis]

    def add_block(self, data: dict[str, Any]) -> Block:
        prev = self.chain[-1]
        blk = Block(
            index=len(self.chain),
            timestamp=datetime.now(timezone.utc).isoformat(),
            data=data,
            previous_hash=prev.hash,
        )
        blk.mine_block(self.difficulty)
        self.chain.append(blk)
        return blk

    def is_chain_valid(self) -> bool:
        for i in range(1, len(self.chain)):
            curr = self.chain[i]
            prev = self.chain[i - 1]
            if curr.hash != curr.calculate_hash():
                return False
            if curr.previous_hash != prev.hash:
                return False
        return True

    def to_records(self) -> list[dict[str, Any]]:
        rows = []
        for blk in reversed(self.chain):
            rows.append(
                {
                    "Block #": blk.index,
                    "Timestamp (UTC)": blk.timestamp[:19].replace("T", " "),
                    "Event": blk.data.get("event", "RECORD"),
                    "Detail": blk.data.get("summary", json.dumps(blk.data)),
                    "Nonce": blk.nonce,
                    "Hash": blk.hash[:18] + "...",
                    "Prev Hash": blk.previous_hash[:18] + "...",
                }
            )
        return rows


def execute_failover_and_reverse_trace(
    compromised_channel: str,
    target_node: str,
    channels_state: list[dict[str, Any]],
    seed_offset: int = 0,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """
    Shift active communication off a compromised/broken channel onto the healthiest
    clean non-internet channel, while executing a counter-intrusion trace to extract
    infiltrator forensics and geolocation.
    """
    updated = [dict(ch) for ch in channels_state]
    for ch in updated:
        if ch["channel_id"] == compromised_channel:
            ch["status"] = "COMPROMISED"
            ch["health_pct"] = round(max(12.0, ch["health_pct"] - 54.0), 1)
        elif ch["status"] == "ACTIVE":
            ch["status"] = "STANDBY"

    candidates = [
        ch for ch in updated
        if ch["channel_id"] != compromised_channel and ch["status"] != "COMPROMISED"
    ]
    candidates.sort(key=lambda c: c["health_pct"], reverse=True)
    new_channel = candidates[0] if candidates else updated[0]
    new_channel["status"] = "ACTIVE"

    profile = ADVERSARY_PROFILES[(int(time.time()) + seed_offset) % len(ADVERSARY_PROFILES)]
    trace_report = {
        "incident_id": f"TRC-{secrets.token_hex(3).upper()}",
        "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "target_node": target_node,
        "compromised_channel": compromised_channel,
        "failover_channel": new_channel["channel_id"],
        "failover_transport": new_channel["transport"],
        "failover_latency_ms": round(14.0 + secrets.randbelow(24), 1),
        "attacker_ip": profile["attacker_ip"],
        "asn": profile["asn"],
        "device_mac": ":".join(f"{secrets.randbelow(256):02X}" for _ in range(6)),
        "os_fingerprint": "Hardened Kali / Custom SDR Baseband Relay",
        "spoofed_callsign": f"RELAY-{secrets.token_hex(2).upper()}",
        "attack_vector": profile["attack_vector"],
        "threat_actor": profile["threat_actor"],
        "origin_city": profile["origin_city"],
        "origin_country": profile["origin_country"],
        "origin_lat": profile["origin_lat"],
        "origin_lon": profile["origin_lon"],
        "confidence_pct": round(91.5 + (secrets.randbelow(75) / 10.0), 1),
    }
    return updated, trace_report

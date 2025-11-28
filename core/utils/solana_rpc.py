from __future__ import annotations
import os
import random
from typing import Dict, List
from .logger import log


RPC_URL = os.getenv("SOLANA_RPC_URL", "https://api.mainnet-beta.solana.com")


def fetch_token_transfers(mint: str) -> List[Dict]:
    """Mock implementation.

    In a real deployment this would hit QuickNode / Helius / Triton etc.
    Here we simulate a small transfer stream to keep the project self-contained.
    """
    random.seed(hash(mint) % (2**32))
    n = random.randint(5, 80)
    transfers: List[Dict] = []
    wallets = [f"Wallet{i}" for i in range(1, 40)]

    for i in range(n):
        transfers.append(
            {
                "slot": 10_000 + i,
                "wallet": random.choice(wallets),
                "amount": random.uniform(10, 5_000),
                "type": "buy" if random.random() > 0.25 else "sell",
            }
        )

    log("debug", "mock_transfers_generated", mint=mint, count=len(transfers))
    return transfers

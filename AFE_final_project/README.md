# AI Assisted Financial Engineering - Final Project

Name: CHENHAO YU  
Student ID: 2022148035

This repository contains two required parts for the final project.

## 1. KIS-Compatible Auto Trading System

Folder: `kis_auto_trader/`

This part implements an auto-trading system based on the Korea Investment Securities Open API structure used in class.  
The project is safe by default because it runs in mock/simulation mode and does not send real orders.

Main components:

1. **KIS authentication structure**
   - `KISClient.get_approval_key()` follows the KIS approval key flow.
   - In mock mode, it generates a safe mock approval key.
   - In live mode, it can request a real approval key when valid credentials are provided.

2. **WebSocket market data streaming**
   - `KISWebSocketStreamer` follows the WebSocket structure:
     - `on_open()` sends subscription messages.
     - `on_message()` receives and parses real-time market messages.
   - Mock mode replays KIS-style futures/options messages.

3. **Futures and options parser**
   - The parser handles pipe (`|`) and caret (`^`) separated KIS-style real-time data.
   - It extracts symbol, timestamp, price, and volume.

4. **Put-Call Parity strategy**
   - The strategy calculates:

```text
(C - P) - (F - K)
```

   - If the deviation is large, it creates a simulated trading signal.

5. **Simulated order layer**
   - The project converts trading signals into simulated orders.
   - No real buy/sell order is sent.

Run demo:

```bash
python -m kis_auto_trader.main
```

Optional `.env` file for real KIS credentials:

```bash
KIS_APP_KEY=your_app_key_here
KIS_APP_SECRET=your_app_secret_here
KIS_ACCOUNT_NO=your_account_number_here
KIS_PAPER=true
KIS_MOCK=true
```

For security reasons, the `.env` file is not uploaded to GitHub.

## 2. GPT 2.0 From Scratch

Folder: `gpt2_from_scratch/`

This part implements a small GPT-style model from scratch using PyTorch.

Main components:

1. Character-level tokenizer
2. Token embedding and positional embedding
3. Causal self-attention
4. Transformer block
5. MLP block
6. Next-token prediction loss
7. Text generation

Run small training demo:

```bash
python -m gpt2_from_scratch.train --steps 20
```

## Installation

```bash
pip install -r requirements.txt
```

## Test

```bash
pytest -q
```

Expected result:

```text
9 passed
```

## Project Summary

This project connects two topics from the course: financial API-based trading systems and GPT-style neural networks.  
The KIS part demonstrates authentication, WebSocket streaming, market data parsing, put-call parity strategy, and safe simulated execution.  
The GPT part demonstrates causal self-attention and next-token prediction.

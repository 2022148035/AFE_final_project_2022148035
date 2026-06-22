# AI Assisted Financial Engineering - Final Project

Name: CHENHAO YU  
Student ID: 2022148035

This repository contains two required parts for the final project.

## 1. KIS-Compatible Auto Trading System

Folder: `kis_auto_trader/`

This part implements an auto-trading system based on the Korea Investment Securities Open API structure used in class.  
Because I do not have a real Korea Investment Securities trading account, the project runs in **safe mock / backtest mode** by default. It does not send real orders.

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

Trading record for interview:

```text
interview_materials/auto_trading_record.csv
interview_materials/auto_trading_record.txt
```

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

The model is trained on a **financial engineering text dataset**, not tiny Shakespeare.

Dataset:

```text
gpt2_from_scratch/datasets/financial_engineering_dataset.txt
```

Run small training demo:

```bash
python -m gpt2_from_scratch.train --steps 20
```

Training result for interview:

```text
interview_materials/gpt2_training_result.txt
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
The GPT part demonstrates causal self-attention and next-token prediction on a finance-related dataset.

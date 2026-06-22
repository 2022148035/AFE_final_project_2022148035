# Interview Preparation Notes

## 1. Short Project Introduction

This final project has two parts.

First, I implemented a KIS-compatible auto trading system. It follows the Korea Investment Open API structure used in class: authentication, WebSocket-style market data, parsing, strategy, and simulated order execution. Since I do not have a real Korea Investment Securities account, I used a safe mock/backtest environment. The system still shows the whole trading pipeline and produces a simulated trading record.

Second, I implemented a small GPT 2.0 style model from scratch. It includes a tokenizer, token embedding, positional embedding, causal self-attention, transformer blocks, training, and generation. I trained it on a financial engineering text dataset instead of tiny Shakespeare, as required.

## 2. Auto Trading Workflow

Market data -> Parser -> OptionSnapshot -> Put-call parity strategy -> Trading signal -> Simulated order -> Trading record

## 3. Files to Show

- `kis_auto_trader/strategy.py`: put-call parity strategy
- `kis_auto_trader/backtest.py`: simulated trading/backtest
- `interview_materials/auto_trading_record.csv`: trading record
- `gpt2_from_scratch/model.py`: GPT model
- `gpt2_from_scratch/train.py`: training loop
- `gpt2_from_scratch/datasets/financial_engineering_dataset.txt`: dataset
- `interview_materials/gpt2_training_result.txt`: training result

## 4. Important Answers

Q: Why mock mode?
A: I did not have access to a real Korea Investment Securities trading account, so I implemented the system in a safe mock/backtest mode. This avoids real orders while keeping the KIS-style structure.

Q: What is the strategy?
A: It monitors put-call parity. The formula used is `(Call - Put) - (Futures - Strike)`. If the deviation is large, the system creates a simulated trading signal.

Q: What is GPT 2.0 part?
A: It is a small GPT-style decoder-only transformer. It uses causal self-attention and predicts the next token.

Q: What dataset did you use?
A: I used a financial engineering text dataset in `gpt2_from_scratch/datasets/financial_engineering_dataset.txt`, not tiny Shakespeare.

Q: What result can you show?
A: I can show the trading record in `interview_materials/auto_trading_record.csv` and the GPT training result in `interview_materials/gpt2_training_result.txt`.

import argparse
import torch
from torch.utils.data import DataLoader
from .model import GPT, GPTConfig
from .tokenizer import CharTokenizer
from .data import TextDataset

DEFAULT_TEXT = """
AI assisted financial engineering connects data, models, and trading systems.
A small GPT model learns the next character from a sequence of text.
The transformer uses causal self attention, layer normalization, and an MLP block.
Financial data systems use APIs, WebSocket streams, and risk-aware strategies.
""" * 20

def train_tiny(steps: int = 20, block_size: int = 32, device: str | None = None):
    device = device or ("cuda" if torch.cuda.is_available() else "cpu")
    tokenizer = CharTokenizer(DEFAULT_TEXT)
    dataset = TextDataset(tokenizer.encode(DEFAULT_TEXT), block_size)
    loader = DataLoader(dataset, batch_size=16, shuffle=True, drop_last=True)
    config = GPTConfig(vocab_size=tokenizer.vocab_size, block_size=block_size, n_layer=1, n_head=2, n_embd=32, dropout=0.1)
    model = GPT(config).to(device)
    opt = torch.optim.AdamW(model.parameters(), lr=3e-4)
    model.train()
    it = iter(loader)
    losses = []
    for step in range(steps):
        try:
            x, y = next(it)
        except StopIteration:
            it = iter(loader)
            x, y = next(it)
        x, y = x.to(device), y.to(device)
        logits, loss = model(x, y)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        losses.append(float(loss.item()))
    return model, tokenizer, losses

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=20)
    parser.add_argument("--prompt", type=str, default="AI ")
    args = parser.parse_args()
    model, tok, losses = train_tiny(steps=args.steps)
    device = next(model.parameters()).device
    idx = torch.tensor([tok.encode(args.prompt)], dtype=torch.long, device=device)
    out = model.generate(idx, max_new_tokens=3, temperature=0.9, top_k=20)[0].tolist()
    print("initial_loss", round(losses[0], 4), "final_loss", round(losses[-1], 4))
    print(tok.decode(out))

if __name__ == "__main__":
    main()

import torch
from .train import train_tiny

def main():
    model, tok, losses = train_tiny(steps=40)
    device = next(model.parameters()).device
    prompt = "Financial "
    idx = torch.tensor([tok.encode(prompt)], dtype=torch.long, device=device)
    out = model.generate(idx, max_new_tokens=5, temperature=0.9, top_k=20)[0].tolist()
    print(tok.decode(out))

if __name__ == "__main__":
    main()

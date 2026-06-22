import torch
from gpt2_from_scratch.model import GPT, GPTConfig
from gpt2_from_scratch.tokenizer import CharTokenizer
from gpt2_from_scratch.data import TextDataset


def test_tokenizer_roundtrip():
    text = "hello finance"
    tok = CharTokenizer(text)
    assert tok.decode(tok.encode(text)) == text


def test_dataset_shapes():
    text = "abcdefgabcdefg"
    tok = CharTokenizer(text)
    ds = TextDataset(tok.encode(text), block_size=4)
    x, y = ds[0]
    assert x.shape[0] == 4
    assert y.shape[0] == 4


def test_gpt_forward_and_generate():
    config = GPTConfig(vocab_size=20, block_size=8, n_layer=1, n_head=2, n_embd=16)
    model = GPT(config)
    idx = torch.randint(0, 20, (2, 8))
    logits, loss = model(idx, idx)
    assert logits.shape == (2, 8, 20)
    assert loss.item() > 0
    out = model.generate(idx[:, :2], max_new_tokens=3)
    assert out.shape == (2, 5)

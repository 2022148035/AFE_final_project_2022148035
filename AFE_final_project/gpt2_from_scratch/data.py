import torch
from torch.utils.data import Dataset

class TextDataset(Dataset):
    def __init__(self, encoded: list[int], block_size: int):
        if len(encoded) <= block_size:
            raise ValueError("Text is too short for the selected block_size")
        self.data = torch.tensor(encoded, dtype=torch.long)
        self.block_size = block_size

    def __len__(self):
        return len(self.data) - self.block_size

    def __getitem__(self, idx):
        chunk = self.data[idx: idx + self.block_size + 1]
        return chunk[:-1], chunk[1:]

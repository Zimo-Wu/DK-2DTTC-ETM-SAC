"""Illustrate the order of operations in dual-branch history encoding."""

import torch
from torch import nn


def dual_branch_features(history, encode_even, encode_odd, encode_local):
    """Fuse the branches for a history shaped (batch, 10, features)."""
    even = encode_even(history[:, ::2])
    odd = encode_odd(history[:, 1::2])
    interleaved = torch.stack((even, odd), dim=2).flatten(1, 2)
    local = encode_local(history.transpose(1, 2)).transpose(1, 2)
    return history + interleaved + local


def main():
    # Small example layers make this forward pass runnable on synthetic input.
    torch.manual_seed(0)
    history = torch.randn(1, 10, 14)
    even_encoder = nn.Linear(14, 14)
    odd_encoder = nn.Linear(14, 14)
    local_encoder = nn.Conv1d(14, 14, kernel_size=3, padding=1, groups=14)
    mean_head = nn.Linear(14, 2)
    with torch.no_grad():
        features = dual_branch_features(history, even_encoder, odd_encoder, local_encoder)
        acceleration = 5 * mean_head(features[:, -1]).tanh()
    print("Example longitudinal and lateral accelerations (m/s^2):", acceleration[0].tolist())


if __name__ == "__main__":
    main()

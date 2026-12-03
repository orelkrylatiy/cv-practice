"""Небольшая первая практика с тензорами PyTorch."""
import torch


def main():
    x = torch.arange(12, dtype=torch.float32).reshape(3, 4)
    print("x =\n", x)
    print("shape:", tuple(x.shape), "dtype:", x.dtype, "device:", x.device)
    print("second column:", x[:, 1])
    print("mean by columns:", x.mean(dim=0))
    print("mean by rows:", x.mean(dim=1))

    values = torch.tensor([1.0, 2.0, 3.0], requires_grad=True)
    loss = values.square().sum()
    loss.backward()
    print("gradient of sum(x²):", values.grad)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print("available training device:", device)


if __name__ == "__main__":
    main()

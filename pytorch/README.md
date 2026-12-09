# PyTorch experiments

Notebooks and scripts for learning PyTorch (`loeber/`, `first.py`, `myself.py`).

## Setup

Python 3 with PyTorch and torchvision (Jupyter for the notebooks):

```sh
python -m venv .venv
source .venv/bin/activate
jupyter lab            # or: jupyter notebook
```

## Datasets (not committed)

Training data is too large for GitHub, so `MNIST-data/` and `CIFAT10-data/` are
git-ignored and must be downloaded locally. The notebooks use relative paths
(`root='./MNIST-data'`, `root='./CIFAT10-data'`), so **run them from inside
`loeber/`** and let torchvision download the data:

```python
import torchvision
torchvision.datasets.MNIST(root='./MNIST-data', download=True)
torchvision.datasets.CIFAR10(root='./CIFAT10-data', download=True)
```

Model weights (`*.pth`, `*.onnx`) are also ignored; retrain or fetch them separately.

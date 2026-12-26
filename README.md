# Network intrusion detection with deep learning

[Explore the notebook](notebooks/cryptographic-protection.ipynb) · [Try the demo](#try-the-demo) · [Train the network](#train-the-network) · [MIT license](LICENSE)

A TensorFlow network reads a connection record and decides whether to flag it as an attack. On **18,896 held-out connections**, it missed 56 attacks and raised 51 false alarms. Changing one cutoff shifts the balance between those two errors.

![At a cutoff of 0.50 the network missed 56 attacks and raised 51 false alarms. Increasing the cutoff catches more attacks and raises more false alarms.](thresholds.svg)

## Try the demo

Use Python 3 to explore the scores stored in the notebook. The [demo](demo.py) reads the saved predictions directly and needs no packages, dataset or trained model.

```sh
git clone https://github.com/s-youssefelsaid/cryptographic-protection.git nsl-kdd
cd nsl-kdd
python demo.py --cutoff 0.75
```

The network estimates the probability of **normal traffic**. It flags a connection when that score is at or below the cutoff. Raising the cutoff from 0.50 to 0.75 catches 29 more attacks at the cost of 37 additional false alarms.

| Normal score cutoff | Missed attacks | False alarms | Accuracy |
| ---: | ---: | ---: | ---: |
| 0.25 | 133 | 17 | 99.21% |
| **0.50** | **56** | **51** | **99.43%** |
| 0.75 | 27 | 88 | 99.39% |

## What the network learned

The model uses 122 inputs derived from 41 connection attributes. One-hot encoding expands the protocol, service and flag fields. Four dense layers (256, 128, 64 and 32 units) lead to a single sigmoid output. Training uses class weights, dropout, early stopping and a learning rate schedule.

The saved run reports **0.9994 ROC AUC**. At the original 0.50 cutoff, the confusion matrix reads as follows.

| Actual traffic | Flagged as attack | Cleared as normal |
| --- | ---: | ---: |
| Attack | 8,739 | 56 |
| Normal | 51 | 10,050 |

**Evaluation scope.** All partitions came from `KDDTrain+.txt` with 88,181 training rows, 18,896 validation rows and 18,896 test rows. The official `KDDTest+` and `KDDTest-21` sets remain separate. The encoder maps attack to 0 and normal to 1, so Keras precision and recall refer to normal traffic.

## Train the network

1. Download [NSL-KDD](https://www.kaggle.com/datasets/hassan06/nslkdd) and put `KDDTrain+.txt` in the repository's `data/` directory. To use another folder, set `NSL_KDD_DIR`.
2. From the cloned directory, start a Python 3.12 environment with the [training requirements](requirements.txt). On Windows, activate it with `.venv\Scripts\activate`.
3. Run the notebook in order. Local runs write the converted files and `best_model.keras` to `artifacts/`. Run the final cells in Jupyter to interact with the Plotly charts.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt notebook
python -m notebook notebooks/cryptographic-protection.ipynb
```

**Next experiment.** Fit the encoder on training rows only, choose a cutoff on validation data and report attack recall and false alarms separately on each official test file.

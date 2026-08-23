# Network Intrusion Detection using Deep Learning (NSL-KDD)

A deep learning project for network intrusion detection built on the **NSL-KDD** dataset. The model uses a Keras/TensorFlow neural network to classify network connections as normal or attack traffic, with a full evaluation dashboard (confusion matrix, ROC curve, precision-recall curve, and probability distribution).

## Project Structure

```
.
├── notebooks/
│   └── cryptographic-protection.ipynb   # Main analysis & training notebook
├── requirements.txt
├── LICENSE
├── .gitignore
└── README.md
```

## Dataset

This project uses the [NSL-KDD dataset](https://www.unb.ca/cic/datasets/nsl.html), an improved version of the classic KDD Cup 99 dataset for network intrusion detection research.

The notebook expects the raw NSL-KDD files (`KDDTrain+.txt`, `KDDTest+.txt`, `KDDTest-21.txt`). Update the file paths in the notebook to point to wherever you place the dataset locally (the original notebook was written for a Kaggle environment).

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

### 2. Create a virtual environment and install dependencies
```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Download the dataset
Download the NSL-KDD dataset and place the files in a `data/` folder (or update the paths inside the notebook accordingly).

### 4. Run the notebook
```bash
jupyter notebook notebooks/cryptographic-protection.ipynb
```

## Pipeline Overview

1. **Data loading & preprocessing** – reads the NSL-KDD text files, encodes categorical features (`protocol_type`, `service`, `flag`), and scales numerical features.
2. **Model** – a Keras `Sequential` neural network trained with early stopping and class weighting to handle class imbalance.
3. **Evaluation** – classification report, confusion matrix, ROC-AUC score, and an interactive Plotly dashboard summarizing model performance.

## Requirements

See `requirements.txt`. Key libraries:
- TensorFlow / Keras
- scikit-learn
- pandas / numpy
- matplotlib / seaborn / plotly

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

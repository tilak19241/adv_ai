"""Train a PyOD autoencoder and evaluate fraud alerts on later transactions."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from pyod.models.auto_encoder import AutoEncoder
from sklearn.metrics import average_precision_score, confusion_matrix, roc_auc_score


def main(csv_path: Path) -> None:
    frame = pd.read_csv(csv_path).sort_values("Time", kind="stable")
    # Time sets the split boundaries. Neither time nor the fraud label is a feature.
    features = [f"V{i}" for i in range(1, 29)] + ["Amount"]
    if not frame["Class"].isin([0, 1]).all():
        raise ValueError("Class must contain only 0 (legitimate) and 1 (fraud).")
    values = frame[features].to_numpy(dtype=np.float32)
    if not np.isfinite(values).all():
        raise ValueError("Resolve missing or infinite feature values before training.")
    labels = frame["Class"].to_numpy()
    times = frame["Time"].to_numpy()
    # Keep equal timestamps together at each chronological boundary.
    first, second = np.searchsorted(times, times[[len(times)*6//10, len(times)*8//10]])
    train = values[:first][labels[:first] == 0]
    calibration = values[first:second][labels[first:second] == 0]
    test_labels = labels[second:]

    torch.set_num_threads(2)
    model = AutoEncoder(hidden_neuron_list=[24, 8], epoch_num=8, batch_size=512,
                        preprocessing=True, random_state=42, device="cpu", verbose=0)
    # PyOD learns standardization and network weights from legitimate training rows.
    model.fit(train)
    # Fix the cutoff using ordinary calibration transactions before scoring the test set.
    threshold = np.quantile(model.decision_function(calibration), 0.995)
    scores = model.decision_function(values[second:])
    tn, fp, fn, tp = confusion_matrix(test_labels, scores > threshold, labels=[0, 1]).ravel()
    precision = tp / max(1, tp + fp)
    recall = tp / (tp + fn)
    print("PyOD AutoEncoder | Credit card fraud detection")
    print(f"Transactions: {len(frame):,}   Confirmed frauds: {labels.sum():,}")
    print(f"Normal rows: {len(train):,} training / {len(calibration):,} calibration")
    print(f"Test rows: {len(scores):,}   Test frauds: {tp + fn:,}")
    print(f"Reconstruction-error cutoff (99.5th percentile): {threshold:.4f}")
    print(f"True positives:  {tp:>6,}    False positives: {fp:>6,}")
    print(f"False negatives: {fn:>6,}    True negatives:  {tn:>6,}")
    print(f"Precision: {precision:.2%}   Recall: {recall:.2%}")
    print(f"Average precision: {average_precision_score(test_labels, scores):.4f}")
    print(f"ROC AUC: {roc_auc_score(test_labels, scores):.4f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).resolve().parent / "data" / "creditcard.csv")
    main(parser.parse_args().data)

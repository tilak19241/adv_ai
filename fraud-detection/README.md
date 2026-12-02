# Credit card fraud detection with a PyOD autoencoder

## Run in Visual Studio Code

1. Install Python 3.12 and Microsoft's Python extension for VS Code.
2. Open the extracted folder containing fraud_detection.py using File > Open Folder.
3. Download and unzip the [assignment dataset](https://www.kaggle.com/datasets/whenamancodes/fraud-detection). Create a folder named data inside the project and place creditcard.csv inside it.
4. In the Command Palette, choose Python: Create Environment, Venv, and Python 3.12. Select requirements.txt if prompted.
5. Open Terminal > New Terminal. Run the following commands one at a time:

       python -m pip install -r requirements.txt
       python fraud_detection.py

For a CSV elsewhere, run python fraud_detection.py --data "/path/to/creditcard.csv".
The first run may take a few minutes. Training uses CPU. Metrics appear in the terminal.

## How the experiment works

The script sorts transactions by time and uses approximately the first 60% for training, the next 20% for calibration and the final 20% for testing. Equal timestamps stay together. The label selects legitimate training/calibration examples and evaluates the test set. The 28 anonymized features and transaction amount are model inputs. PyOD standardizes them using the training set. The encoder compresses 29 inputs to 24 and then 8 units before decoding. Transactions with reconstruction error above the 99.5th percentile of legitimate calibration scores trigger an alert. This percentile is an assumed alert policy. Precision measures the share of alerts that are fraud; recall measures the share of frauds caught. Average precision summarizes the ranking across thresholds. Different hardware and library builds may produce small differences.

## Share your code

In VS Code Source Control, choose Publish to GitHub (or initialize the repository and then publish). Commit the source, requirements.txt, README.md and .gitignore. Choose visibility that allows your instructor access. Paste the published repository URL into the Word report. The dataset and environment are excluded from Git.

[PyOD AutoEncoder documentation](https://pyod.readthedocs.io/en/latest/pyod.models.html#module-pyod.models.auto_encoder)

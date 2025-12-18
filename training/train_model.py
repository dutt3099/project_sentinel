from data_loader import load_sequences
from model import build_model
import numpy as np

DATA_PATH = "/Users/sys404/Documents/PythonProject/data/combined_training_data.csv"

X = load_sequences(
    DATA_PATH,
    entity_col="engine_id",
    time_col="cycle",
    window=50
)
model = build_model(X.shape[1], X.shape[2])

model.fit(X, X, epochs=5, batch_size=128)
model.save("../artifacts/sentinel_model.h5")

recon = model.predict(X, verbose=0)
errors = ((X - recon) ** 2).mean(axis=(1,2))

np.save("../artifacts/errors.npy", errors)

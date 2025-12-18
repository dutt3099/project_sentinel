import numpy as np
import json

errors = np.load("../artifacts/errors.npy")

artifacts = {
    "warning": float(np.percentile(errors, 90)),
    "critical": float(np.percentile(errors, 97)),
    "max_expected_error": float(errors.max())
}

with open("../artifacts/anomaly_thresholds.json", "w") as f:
    json.dump(artifacts, f, indent=2)

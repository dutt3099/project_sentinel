AboutMe: Daksh Dutt, GH1036783, GISMA University of applied Sciences



Project Sentinel

AI-Powered Predictive Maintenance System

Project Sentinel is an AI-driven industrial monitoring system designed to detect early signs of machine failure using time-series sensor data. The system focuses on predictive maintenance, enabling organizations to move from reactive “fix after failure” approaches to proactive, data-driven decision making.

The project follows industry-grade architecture, separating offline model training from real-time monitoring and visualization.


Why Project Sentinel?

Industrial failures are expensive, disruptive, and often avoidable.
Project Sentinel addresses this by:

- Learning normal machine behavior

- Detecting anomalies before failure occurs

- Providing clear, actionable health indicators

- Remaining lightweight and deployment-friendly


Key Capabilities

- Unsupervised anomaly detection using an LSTM Autoencoder

- Time-series modeling of multivariate sensor data

- Health score computation for monitored assets

- Critical and warning alert thresholds

- Enterprise-style monitoring dashboard

- Cloud-ready training workflow (Google Colab supported)

Dataset Overview
https://www.kaggle.com/datasets/behrad3d/nasa-cmaps
The dataset used in Project Sentinelis from kaggle and consists of multivariate time-series sensor data collected from multiple industrial machines over sequential operating cycles.

Each record represents a single time step for a specific machine and includes:

    - A machine identifier (engine_id)

    - A time index (cycle)

    - Multiple continuous sensor measurements

The data is unlabeled, making it suitable for unsupervised anomaly detection. It reflects real industrial conditions, including missing values, varying sequence lengths, and machine-to-machine variability.

This dataset is used to learn normal operational behavior and detect deviations that may indicate early signs of machine failure.


Architecture Overview
      
       Offline Training (TensorFlow)
                   ↓
       Model & Threshold Artifacts
                   ↓
          Backend API (FastAPI)
                   ↓
      Monitoring Dashboard (Streamlit)

Design Rationale

- Training is isolated from runtime services

- Heavy ML dependencies never run in production

- Backend remains stable and fast

- cDashboard focuses on decisions, not raw ML outputs

Technology Stack

  - Machine Learning

      Python 3.10

      TensorFlow / Keras

      LSTM Autoencoder

      Scikit-learn

  - Backend

      FastAPI

      Pydantic

      Uvicorn

 -  Frontend

      Streamlit

      Plotly

Project Structure
project_sentinel/
├── sentinel_train_colab.py
├── data/
│   └── combined_training_data.csv
├── artifacts/
│   ├── sentinel_model.h5
│   └── anomaly_thresholds.json
├── backend/
├── frontend/
└── README.md


Model Training (Local Execution)

Model training was performed locally on the development machine using historical multivariate sensor data collected from industrial assets.

The objective of the training phase was not to predict a specific failure type, but to learn normal operational behavior of machinery and identify deviations that may indicate early-stage faults.


Training Workflow

- Data Ingestion
  The combined training dataset is loaded from disk and grouped by individual assets using a unique machine identifier.

- Temporal Ordering
  For each asset, sensor readings are ordered chronologically to preserve the temporal structure of the data.

- Sequence Generation
  Sensor data is transformed into fixed-length sliding windows, enabling the model to learn temporal dependencies across multiple time steps.

- Feature Consistency Enforcement
  Only sensor features that are consistently available across all assets are retained. This ensures homogeneous input tensors and prevents instability during training.

- Normalization
  Sensor values are scaled on a per-asset basis to remove magnitude bias and stabilize model convergence.

- Data Quality Filtering
  Assets or sequences containing insufficient data, missing values, or non-informative signals are excluded from training to maintain numerical stability.


Model Architecture

An LSTM Autoencoder was selected due to its suitability for multivariate time-series data.


Architecture Overview

     Encoder:

        - LSTM layer with 64 hidden units

        - Compresses temporal information into a latent representation

     Decoder:

        - Repeat vector to restore temporal dimension

        - LSTM layer with 64 units

        - TimeDistributed dense layer for reconstruction

The model is trained to reconstruct its input sequences. Under normal operating conditions, reconstruction error remains low. As system behavior deviates from learned patterns, reconstruction error increases, indicating potential anomalies.


Training Configuration

Training was executed locally using CPU resources with the following configuration:

- Window size: 50 time steps

- Batch size: 128

- Epochs: 5

- Loss function: Mean Squared Error (MSE)

- Optimizer: Adam

To ensure practical training time and system stability, a representative subset of the generated sequences was used during training. This approach is common during prototyping and does not affect the validity of the methodology.


Anomaly Scoring and Thresholds

After training, the model was applied to the training data to compute reconstruction errors for each sequence.

From the error distribution:

- A warning threshold was derived using a high-percentile value

- A critical threshold was derived using an extreme-percentile value

These thresholds define clear operational boundaries and allow anomaly scores to be translated into actionable maintenance alerts.


Generated Artifacts

The training process produces the following artifacts:

- Trained model file (sentinel_model.h5)
  Contains the learned parameters of the LSTM Autoencoder.

- Threshold configuration (anomaly_thresholds.json)
  Stores warning and critical anomaly thresholds used during runtime.

Only these artifacts are required by the monitoring system. The training environment itself is not needed after this stage.


Backend Integration

At runtime, the backend service does not perform model training or inference. Instead, it loads the precomputed thresholds and applies deterministic logic to:

- Classify asset health status

- Compute health scores

- Expose results through a REST API

This design ensures:

- Low runtime overhead

- Stable deployment

- Clear separation between AI training and system operation


Monitoring Dashboard

The monitoring dashboard provides a real-time overview of asset health and anomaly trends.

Key elements include:

- Asset-level health scores

- Active warning and critical alerts

- Anomaly score evolution over time

- Sensor-level diagnostic visualizations

The dashboard is designed for operational users, focusing on clarity and decision support rather than raw model outputs.


Design Rationale

Several deliberate design choices were made:

- Unsupervised learning was used due to the lack of labeled failure data in industrial environments.

- Offline training reduces runtime complexity and dependency risks.

- Lightweight runtime logic improves reliability and scalability.

- Threshold-based alerts enhance interpretability for engineers and managers.

These decisions align with real-world predictive maintenance systems.


Limitations and Future Work

- Integration of real-time sensor streams

- Automated model retraining pipelines

- Advanced explainability techniques

- Integration with maintenance management systems


Conclusion

Project Sentinel demonstrates how AI can be applied pragmatically to industrial monitoring by combining robust time-series modeling with deployment-aware system design.

The project prioritizes reliability, interpretability, and architectural clarity, reflecting best practices used in production-grade predictive maintenance solutions.

from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, LSTM, RepeatVector, TimeDistributed, Dense

def build_model(timesteps, features):
    inputs = Input(shape=(timesteps, features))
    encoded = LSTM(64, activation="relu")(inputs)
    decoded = RepeatVector(timesteps)(encoded)
    decoded = LSTM(64, activation="relu", return_sequences=True)(decoded)
    outputs = TimeDistributed(Dense(features))(decoded)

    model = Model(inputs, outputs)
    model.compile(optimizer="adam", loss="mse")
    return model

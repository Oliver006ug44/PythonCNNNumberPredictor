from keras.models import load_model
import numpy as np

model = load_model('model.keras')
def PredictNumber(data):
    return
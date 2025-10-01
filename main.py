from flask import Flask, request, jsonify, render_template
from keras.models import load_model
import numpy as np

model = load_model('model.keras')
app = Flask(__name__)

@app.route('/', methods=['GET','POST'])
def index():
    if request.method == 'POST':
        data = request.get_json()
        pixels = np.array(data["pixels"]).reshape(1, 28, 28, 1)
        prediction = model.predict(pixels)  # shape: (1, 10)

        predicted_class = int(np.argmax(prediction, axis=1)[0])
        confidence = float(prediction[0][predicted_class])  # probability of predicted class

        print(pixels.shape)
        return jsonify({
            "prediction": predicted_class,
            "confidence": round(confidence * 100, 2)  # percentage
        })
    else:
        return render_template('index.html', prediction_text="")

if __name__ == '__main__':
    app.run(debug=True)
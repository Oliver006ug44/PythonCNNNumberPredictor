# from keras.models import Sequential
# from keras.layers import Conv2D, MaxPool2D
# from keras.layers import Activation, Dropout, Flatten, Dense
# import numpy as np
# from sklearn.model_selection import train_test_split
# from keras.utils import to_categorical
# from keras.datasets import mnist
# from keras.callbacks import EarlyStopping

# (x_train, y_train), (x_test, y_test) = mnist.load_data()
# x_train=x_train.reshape(x_train.shape[0],28,28,1)
# x_test=x_test.reshape(x_test.shape[0],28,28,1)
# x_train=x_train.astype('float32')/255.0
# x_test=x_test.astype('float32')/255.0

# y_train=to_categorical(y_train,10)
# y_test=to_categorical(y_test,10)

# model = Sequential()

# model.add(Conv2D(32, kernel_size=(3, 3), activation="relu", input_shape=(28, 28, 1)))
# model.add(MaxPool2D(pool_size=(2,2)))
# model.add(Flatten())
# model.add(Dense(128, activation="relu"))
# model.add(Dense(10, activation="softmax"))

# ES = EarlyStopping(patience=5)

# model.compile(optimizer="adam", metrics=["accuracy"], loss=["categorical_crossentropy"])

# model.fit(x_train, y_train, batch_size=128, epochs=10, validation_data=(x_test, y_test), callbacks=[ES])

# loss, acc = model.evaluate(x_test, y_test)

# print(f"Accuracy : {acc*100:.2f}%")
# model.save("model.keras")
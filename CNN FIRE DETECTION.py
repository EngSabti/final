import tensorflow as tf
import numpy as np
from tensorflow import keras
import os
import  cv2
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.preprocessing import image
import matplotlib as plt
tf.config.list_physical_devices('GPU')
# its important to split the training and testing - Data set is stored in the path specified.
train = ImageDataGenerator(rescale=1 / 255)
test = ImageDataGenerator(rescale=1 / 255)

train_dataset = train.flow_from_directory("C:/Users/hp/Desktop/forest_fire/Training and Validation/",
                                          target_size=(150, 150),
                                          batch_size=32,
                                          class_mode='binary')

test_dataset = test.flow_from_directory("C:/Users/hp/Desktop/forest_fire/Testing/",
                                        target_size=(150, 150),
                                        batch_size=32,
                                        class_mode='binary')

print(test_dataset.class_indices)

# We shall build the model here!
# Simple CNN shall do the task, You can try other tech as well.
# Try with other activation functions also.
model = keras.Sequential()
model.add(keras.layers.Conv2D(32,(3,3),activation='relu',input_shape=(150,150,3)))
model.add(keras.layers.MaxPool2D(2,2))
model.add(keras.layers.Conv2D(64,(3,3),activation='relu'))
model.add(keras.layers.MaxPool2D(2,2))
model.add(keras.layers.Conv2D(128,(3,3),activation='relu'))
model.add(keras.layers.MaxPool2D(2,2))
model.add(keras.layers.Conv2D(128,(3,3),activation='relu'))
model.add(keras.layers.MaxPool2D(2,2))
model.add(keras.layers.Flatten())
model.add(keras.layers.Dense(512,activation='relu'))
model.add(keras.layers.Dense(1,activation='sigmoid'))



# It is time to compile the model, let us compile.
model.compile(optimizer='adam',loss='binary_crossentropy',metrics=['accuracy'])



# let's get the model fit.
r = model.fit(train_dataset, epochs = 5, validation_data = test_dataset)
# Epochs you can vary!

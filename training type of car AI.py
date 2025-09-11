import tensorflow as tf
from tensorflow.keras import layers ,models
import matplotlib.pyplot as plt
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import EarlyStopping


car_dataset_path="car dataset"
img_size=(244,244)
batch_size=32

datagen = ImageDataGenerator(
    rescale=1./255,
    validation_split=0.2,
    rotation_range=25,
    zoom_range=0.3,
    shear_range=0.2,
    brightness_range=(0.8, 1.2),
    horizontal_flip=True,
    width_shift_range=0.2,
    height_shift_range=0.2
)
train_ds=datagen.flow_from_directory(
    car_dataset_path,
    subset="training",
    seed=123,
    class_mode='categorical',
    target_size=img_size,
    batch_size=batch_size
)

val_ts=datagen.flow_from_directory(
    car_dataset_path,
    subset="validation",
    seed=123,
    class_mode='categorical',
    target_size=img_size,
    batch_size=batch_size


)




model=models.Sequential([
    layers.Rescaling(1./255,input_shape=(244,244,3)),
    layers.Conv2D(16,3,activation="relu"),
    layers.MaxPooling2D(2,2),
    layers.Conv2D(32,3,activation="relu"),
    layers.MaxPooling2D(2,2),
    layers.Conv2D(64,3,activation="relu"),
    layers.MaxPooling2D(2,2),
    layers.Flatten(),
    layers.Dense(128,activation="relu"),
    layers.Dropout(0.5),
    layers.Dense(train_ds.num_classes,activation="softmax")
])


model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)
early_stop = EarlyStopping(monitor='val_accuracy', patience=3, restore_best_weights=True)

history = model.fit(
    train_ds,
    validation_data=val_ts,
    epochs=20,
    callbacks=[early_stop]
)
model.save("car_type_classifier.keras")

plt.plot(history.history['accuracy'], label='Training Accuracy')
plt.plot(history.history['val_accuracy'], label='Validation Accuracy')
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.title("Model Accuracy")
plt.legend()
plt.grid(True)
plt.show()

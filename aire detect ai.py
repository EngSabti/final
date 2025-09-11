import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import GlobalAveragePooling2D, Dense, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam





image_size=(224,224)
batch_Size=32
EPochs=10
data_se="dataset_fire"

data_gen=ImageDataGenerator(
    rescale=1./255,
    validation_split=0.2,
    horizontal_flip=True,
    rotation_range=20,
    zoom_range=0.2
)

train_gen=data_gen.flow_from_directory(
    data_se,
    target_size=image_size,
    batch_size=batch_Size,
    class_mode="categorical",
    subset="training"
)


vald_gen=data_gen.flow_from_directory(
    data_se,
    target_size=image_size,
    batch_size=batch_Size,
    class_mode="categorical",
    subset="validation"
)

base_model=MobileNetV2(
    input_shape=image_size+(3,),include_top=False,weights='imagenet'
)
base_model.trainable=False


x=base_model.output
x=GlobalAveragePooling2D()(x)
x=Dropout(0.3)(x)
x=Dense(128,activation='relu')(x)
x=Dense(3,activation='softmax')(x)



model=Model(inputs=base_model.input,outputs=x)

model.compile(
    optimizer=Adam(learning_rate=0.0001),loss='categorical_crossentropy',
    metrics=['accuracy']
)


history=model.fit(
    train_gen,
    validation_data=vald_gen,
    epochs=EPochs
)


model.save("fire_detect_model.keras")

print("done save model")




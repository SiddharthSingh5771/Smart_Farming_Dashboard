import tensorflow as tf
import os

# --- 1. SETUP & PATH VERIFICATION ---

base_dir = 'dataset'

print(f"🔍 Looking for image folders in: {os.path.abspath(base_dir)}")

if not os.path.exists(base_dir):
    print("❌ ERROR: 'dataset' folder not found!")
    exit()

# Get class folders
classes = os.listdir(base_dir)
classes = [c for c in classes if os.path.isdir(os.path.join(base_dir, c))]

if len(classes) == 0:
    print("❌ ERROR: No folders found inside 'dataset'.")
    exit()

print(f"✅ Found {len(classes)} classes: {classes}")

# --- 2. IMAGE LOADING ---

IMG_SIZE = (224, 224)
BATCH_SIZE = 32

datagen = tf.keras.preprocessing.image.ImageDataGenerator(
    rescale=1./255,
    validation_split=0.2
)

print("\n📂 Loading Training Data...")
train_generator = datagen.flow_from_directory(
    base_dir,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='training'
)

print("\n📂 Loading Validation Data...")
validation_generator = datagen.flow_from_directory(
    base_dir,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='validation'
)

# --- 3. BUILD MODEL (Transfer Learning) ---

print("\n🧠 Building Model...")

base_model = tf.keras.applications.MobileNetV2(
    weights='imagenet',
    include_top=False,
    input_shape=(224, 224, 3)
)

# Freeze base model
base_model.trainable = False

# Custom layers
x = base_model.output
x = tf.keras.layers.GlobalAveragePooling2D()(x)
x = tf.keras.layers.Dense(128, activation='relu')(x)
predictions = tf.keras.layers.Dense(len(classes), activation='softmax')(x)

model = tf.keras.models.Model(inputs=base_model.input, outputs=predictions)

# Compile model
model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

model.summary()

# --- 4. TRAIN MODEL ---

print("\n🚀 Starting Training...")

history = model.fit(
    train_generator,
    epochs=5,
    validation_data=validation_generator
)

# --- 5. FINAL EVALUATION ---

print("\n📊 Evaluating model on validation data...")
loss, accuracy = model.evaluate(validation_generator)

print(f"\n✅ Final Model Accuracy: {accuracy * 100:.2f}%")
print(f"📉 Final Loss: {loss:.4f}")

# --- 6. SAVE MODEL ---

model.save('disease_model.h5')
print("\n💾 Model saved as 'disease_model.h5'")
#!/usr/bin/env python3
"""
DermAI SkinCheck - Skin Lesion Classification Training
Train a CNN model on the HAM10000 dataset for melanoma vs. benign classification
Export to TensorFlow.js format for use in the web app

Requirements:
- Python 3.8+
- TensorFlow 2.10+
- NumPy
- Pandas
- scikit-learn
- matplotlib

Install with:
pip install tensorflow numpy pandas scikit-learn matplotlib
"""

import tensorflow as tf
import numpy as np
import pandas as pd
import os
import json
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import matplotlib.pyplot as plt
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint

print("TensorFlow version:", tf.__version__)

# Configuration
IMAGE_SIZE = (224, 224)  # MobileNetV2 input size
BATCH_SIZE = 32
NUM_CLASSES = 2  # melanoma vs benign
EPOCHS = 50
DATA_DIR = "HAM10000"
MODEL_PATH = "skin_model.h5"
TFJS_MODEL_DIR = "tfjs_model"
TRAINING_HISTORY_FILE = "training_history.json"

# HAM10000 lesion type mapping
HAM10000_CLASSES = {
    'nv': 'melanocytic nevus',      # Benign
    'mel': 'melanoma',              # Malignant
    'bkl': 'benign keratosis',      # Benign
    'bcc': 'basal cell carcinoma',   # Malignant
    'akiec': 'actinic keratosis',   # Benign
    'vasc': 'vascular lesion',      # Benign
    'df': 'dermatofibroma'          # Benign
}

# For binary classification, we'll use:
# Malignant: 'mel', 'bcc'
# Benign: 'nv', 'bkl', 'akiec', 'vasc', 'df'

def load_ham10000_data():
    """Load HAM10000 dataset and prepare for binary classification"""
    print("Loading HAM10000 dataset...")

    # Load metadata
    metadata = pd.read_csv(os.path.join(DATA_DIR, "HAM10000_metadata.csv"))

    # Create binary labels
    def get_binary_label(dx):
        if dx in ['mel', 'bcc']:
            return 1  # Malignant
        else:
            return 0  # Benign

    metadata['binary_label'] = metadata['dx'].apply(get_binary_label)
    metadata['binary_dx'] = metadata['binary_label'].map({0: 'benign', 1: 'malignant'})

    print(f"Dataset size: {len(metadata)} images")
    print(f"Class distribution:")
    print(metadata['binary_dx'].value_counts())

    # Split data
    train_df, val_df = train_test_split(metadata, test_size=0.2, stratify=metadata['binary_label'], random_state=42)

    return train_df, val_df

def create_data_generators(train_df, val_df):
    """Create data generators with augmentation"""
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True,
        fill_mode='nearest'
    )

    val_datagen = ImageDataGenerator(rescale=1./255)

    train_generator = train_datagen.flow_from_dataframe(
        train_df,
        directory=DATA_DIR,
        x_col='image_id',
        y_col='binary_label',
        target_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='binary',
        shuffle=True
    )

    val_generator = val_datagen.flow_from_dataframe(
        val_df,
        directory=DATA_DIR,
        x_col='image_id',
        y_col='binary_label',
        target_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='binary',
        shuffle=False
    )

    return train_generator, val_generator

def build_model():
    """Build MobileNetV2-based model"""
    print("Building model...")

    # Load pre-trained MobileNetV2
    base_model = MobileNetV2(
        weights='imagenet',
        include_top=False,
        input_shape=(IMAGE_SIZE[0], IMAGE_SIZE[1], 3)
    )

    # Freeze base model layers
    base_model.trainable = False

    # Add custom head
    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    x = Dense(256, activation='relu')(x)
    x = Dropout(0.5)(x)
    predictions = Dense(1, activation='sigmoid')(x)

    model = Model(inputs=base_model.input, outputs=predictions)

    # Compile model
    model.compile(
        optimizer=Adam(learning_rate=0.001),
        loss='binary_crossentropy',
        metrics=['accuracy', tf.keras.metrics.AUC()]
    )

    return model

def fine_tune_model(model, train_generator, val_generator):
    """Fine-tune the model"""
    print("Fine-tuning model...")

    # Unfreeze top layers
    base_model = model.layers[0]
    base_model.trainable = True

    # Freeze all layers except the last 20
    for layer in base_model.layers[:-20]:
        layer.trainable = False

    # Recompile with lower learning rate
    model.compile(
        optimizer=Adam(learning_rate=0.0001),
        loss='binary_crossentropy',
        metrics=['accuracy', tf.keras.metrics.AUC()]
    )

    # Callbacks
    callbacks = [
        EarlyStopping(patience=5, restore_best_weights=True),
        ModelCheckpoint(
            MODEL_PATH,
            monitor='val_loss',
            save_best_only=True,
            verbose=1
        )
    ]

    # Train
    history = model.fit(
        train_generator,
        epochs=EPOCHS,
        validation_data=val_generator,
        callbacks=callbacks
    )

    return model, history

def save_tfjs_model(model):
    """Convert and save model to TensorFlow.js format"""
    print("Converting to TensorFlow.js format...")

    # Create directory
    os.makedirs(TFJS_MODEL_DIR, exist_ok=True)

    # Convert model
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    converter.optimizations = [tf.lite.Optimize.DEFAULT]

    tflite_model = converter.convert()

    # Save TFLite model
    tflite_path = os.path.join(TFJS_MODEL_DIR, "model.tflite")
    with open(tflite_path, "wb") as f:
        f.write(tflite_model)

    # Save model architecture as JSON
    model_json = model.to_json()
    json_path = os.path.join(TFJS_MODEL_DIR, "model.json")
    with open(json_path, "w") as f:
        f.write(model_json)

    # Save class information
    class_info = {
        "classes": ["benign", "malignant"],
        "image_size": IMAGE_SIZE,
        "model_type": "MobileNetV2",
        "dataset": "HAM10000 (binary)"
    }
    class_info_path = os.path.join(TFJS_MODEL_DIR, "class_info.json")
    with open(class_info_path, "w") as f:
        json.dump(class_info, f, indent=2)

    print(f"Model saved to {TFJS_MODEL_DIR}")
    print(f"Files created:")
    print(f"  - {tflite_path}")
    print(f"  - {json_path}")
    print(f"  - {class_info_path}")

def plot_training_history(history):
    """Plot and save training history"""
    plt.figure(figsize=(12, 4))

    # Accuracy
    plt.subplot(1, 2, 1)
    plt.plot(history.history['accuracy'], label='Training Accuracy')
    plt.plot(history.history['val_accuracy'], label='Validation Accuracy')
    plt.title('Model Accuracy')
    plt.xlabel('Epoch')
    plt.ylabel('Accuracy')
    plt.legend()

    # Loss
    plt.subplot(1, 2, 2)
    plt.plot(history.history['loss'], label='Training Loss')
    plt.plot(history.history['val_loss'], label='Validation Loss')
    plt.title('Model Loss')
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.legend()

    plt.tight_layout()
    plt.savefig('training_history.png')
    plt.close()

    # Save history as JSON
    with open(TRAINING_HISTORY_FILE, 'w') as f:
        json.dump(history.history, f, indent=2)

    print("Training history saved to training_history.png and training_history.json")

def main():
    """Main training function"""
    print("Starting DermAI SkinCheck model training...")

    # Check if data directory exists
    if not os.path.exists(DATA_DIR):
        print(f"Error: {DATA_DIR} not found.")
        print("Please download HAM10000 dataset from:")
        print("https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000")
        return

    # Load data
    train_df, val_df = load_ham10000_data()

    # Create data generators
    train_generator, val_generator = create_data_generators(train_df, val_df)

    # Build model
    model = build_model()

    # Fine-tune model
    model, history = fine_tune_model(model, train_generator, val_df)

    # Save model
    model.save(MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}")

    # Convert to TensorFlow.js format
    save_tfjs_model(model)

    # Plot training history
    plot_training_history(history)

    print("\nTraining complete!")
    print(f"Final validation accuracy: {history.history['val_accuracy'][-1]:.4f}")
    print(f"Final validation loss: {history.history['val_loss'][-1]:.4f}")

if __name__ == "__main__":
    main()
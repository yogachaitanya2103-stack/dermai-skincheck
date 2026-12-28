# DermAI SkinCheck - Model Training Setup

## Overview
This guide walks you through training a real skin lesion classification model using the HAM10000 dataset and integrating it into your web app.

## Step 1: Get the Dataset

### Option A: Google Colab (Recommended)
1. Go to https://colab.research.google.com
2. Create a new notebook
3. Run these commands in a cell:
```python
!pip install kaggle
from google.colab import files
files.upload()  # Upload your kaggle.json
!mkdir -p ~/.kaggle
!cp kaggle.json ~/.kaggle/
!chmod 600 ~/.kaggle/kaggle.json
!kaggle datasets download -d kmader/skin-cancer-mnist-ham10000
!unzip skin-cancer-mnist-ham10000.zip
```

### Option B: Kaggle
1. Go to https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000
2. Download the dataset
3. Extract it to a folder named `HAM10000`

### Option C: Local Download
1. Download from: https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000
2. Extract and create a folder named `HAM10000` in the same directory as `train_skin_model.py`

## Step 2: Install Dependencies

### Colab/Kaggle (no installation needed)
The platforms already have TensorFlow installed.

### Local Machine
```bash
pip install tensorflow numpy pandas scikit-learn matplotlib
```

## Step 3: Run the Training

### Colab/Kaggle
1. Upload `train_skin_model.py` to your notebook
2. Run the cell:
```python
%run train_skin_model.py
```

### Local Machine
```bash
python train_skin_model.py
```

## What Happens During Training

1. **Data Loading**: Reads HAM10000 metadata and creates binary labels (benign vs malignant)
2. **Data Augmentation**: Creates training/validation splits with image augmentation
3. **Model Building**: Uses MobileNetV2 pre-trained on ImageNet
4. **Fine-tuning**: Trains the model for ~50 epochs
5. **Export**: Saves model in multiple formats:
   - `skin_model.h5` - Keras format
   - `tfjs_model/` - TensorFlow.js format
   - `training_history.png` - Training curves

## Expected Results

- **Training time**: 1-2 hours on GPU, 4-8 hours on CPU
- **Final accuracy**: ~85-90% on validation set
- **Model size**: ~15-20MB (compressed)

## Step 4: Update Your Web App

Replace the simulated ML code in your HTML with the real model:

1. Copy the `tfjs_model` folder to your project
2. Update the HTML to load the real model:

```javascript
// Replace the loadMLModel() function with:
async function loadMLModel() {
  if (modelLoaded) return;
  try {
    // Load real model
    const model = await tf.loadLayersModel('tfjs_model/model.json');
    mlModel = model;
    modelLoaded = true;
    console.log('Real ML model loaded successfully');
  } catch (e) {
    console.warn('Failed to load real model:', e);
    modelLoaded = false;
  }
}
```

## Step 5: Test the Real Model

1. Open your web app
2. Upload a skin lesion image
3. The app will now use the trained model for real predictions

## Important Notes

1. **Dataset Limitations**: HAM10000 is mostly light skin (Fitzpatrick I-III). For darker skin, you'd need additional datasets like Fitzpatrick17k.

2. **Clinical Validation**: This is a research model, not clinically validated. For real medical use, you'd need:
   - FDA/CE approval
   - Prospective clinical trials
   - Bias testing across skin types
   - PCCP for model updates

3. **Performance**: The model classifies "benign" vs "malignant" based on HAM10000 labels. Real dermatologists would use more nuanced criteria.

## Troubleshooting

- **Out of memory**: Reduce BATCH_SIZE to 16 or 8
- **Slow training**: Use GPU (Colab/Kaggle)
- **Model not loading**: Check file paths and ensure tfjs_model folder exists

## Next Steps for Production

1. Add bias testing across Fitzpatrick skin types
2. Implement PCCP for model updates
3. Add clinical validation data
4. Include uncertainty estimates
5. Build a CI/CD pipeline for model retraining
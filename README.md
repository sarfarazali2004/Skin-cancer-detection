# Skin Cancer Detection Using CNN

## 📌 Project Overview

This project focuses on detecting skin cancer using Deep Learning and Convolutional Neural Networks (CNN).

The model analyzes skin lesion images and classifies them into two categories:

- **Benign (0):** Non-cancerous skin lesions.
- **Malignant (1):** Cancerous skin lesions.

The objective is to build an image classification model that can distinguish between benign and malignant skin lesions with good classification performance.

## 🎯 Objectives

- Build a CNN-based image classification model.
- Preprocess and analyze skin lesion images.
- Train a deep learning model to classify skin lesions.
- Evaluate model performance using accuracy and a confusion matrix.
- Deploy the trained model locally for image-based predictions.

## 🛠️ Technologies Used

- Python
- TensorFlow / Keras
- Convolutional Neural Networks (CNN)
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Image Processing

## 📂 Project Workflow

1. Dataset Collection
2. Data Preprocessing
3. Image Resizing and Normalization
4. CNN Model Development
5. Model Training
6. Model Evaluation
7. Model Saving
8. Local Deployment

## 📊 Model Performance

The trained CNN model achieved approximately **88% test accuracy** on 2,000 test images.

### Confusion Matrix

| Actual / Predicted | Benign | Malignant |
|---|---:|---:|
| Benign | 906 | 94 |
| Malignant | 142 | 858 |

### Performance Summary

- Test Accuracy: 88%
- Correctly Classified Images: 1,764
- Total Test Images: 2,000

The confusion matrix helps evaluate how effectively the model distinguishes between benign and malignant skin lesions.

## 🔍 Prediction Classes

| Class Label | Prediction |
|---|---|
| 0 | Benign |
| 1 | Malignant |

## 🚀 Key Features

- CNN-based skin lesion image classification.
- Automatic image preprocessing.
- Binary classification of skin lesions.
- Model evaluation using a confusion matrix.
- Local deployment for image-based predictions.

## 💻 Installation and Setup

**1. Clone the repository**

```bash
git clone <your-github-repository-url>
```

**2. Navigate to the project directory**

```bash
cd Skin-Cancer-Detection
```

**3. Create a virtual environment (optional)**

```bash
python -m venv venv
```

**4. Activate the environment**

Windows:

```bash
venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the application**

Run the application using the appropriate entry-point script included in the project.

## 📈 Future Improvements

- Improve model accuracy through hyperparameter tuning.
- Experiment with transfer learning architectures such as ResNet and EfficientNet.
- Increase model generalization using data augmentation.
- Improve deployment and user interface.
- Evaluate the model on additional independent datasets.

## ⚠️ Disclaimer

This project is developed for educational and research purposes only. It is not intended to replace professional medical diagnosis. Predictions should not be used as the sole basis for medical decisions.

## 👨‍💻 Author

Developed as a Deep Learning project focused on medical image classification using Convolutional Neural Networks (CNN).

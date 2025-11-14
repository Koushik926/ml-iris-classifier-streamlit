# 🌸 ML Iris Classifier with Streamlit

An interactive machine learning web application that predicts Iris flower species using Random Forest Classification. Built with Streamlit and scikit-learn for real-time predictions with an intuitive user interface.

## 🎯 Project Overview

This project demonstrates:
- **Machine Learning**: Random Forest Classifier trained on the classic Iris dataset
- **Interactive Web App**: Real-time predictions with adjustable input sliders
- **Data Visualization**: Model accuracy metrics and prediction probabilities
- **Portfolio-Ready**: Professional UI with comprehensive documentation

## ✨ Features

- 📊 **Live Predictions**: Adjust flower measurements and see instant species predictions
- 🎯 **Confidence Scores**: View prediction probabilities for all three species
- 📊 **High Accuracy**: Random Forest model with ~96%+ accuracy
- 📋 **Dataset Explorer**: View sample data and statistical summaries
- 🎨 **Modern UI**: Clean, responsive interface with emoji icons

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **ML Library**: scikit-learn
- **Data Processing**: Pandas, NumPy
- **Model**: Random Forest Classifier
- **Dataset**: Iris Dataset (150 samples, 4 features, 3 classes)

## 💾 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Steps

1. **Clone the repository**
```bash
git clone https://github.com/Koushik926/ml-iris-classifier-streamlit.git
cd ml-iris-classifier-streamlit
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
streamlit run app.py
```

4. **Access the app**
- Open your browser and navigate to `http://localhost:8501`
- The app will automatically open in your default browser

## 📝 Usage

1. **Adjust Input Features**:
   - Use the sliders to set Sepal Length, Sepal Width, Petal Length, and Petal Width
   - Values are constrained to realistic ranges from the dataset

2. **View Predictions**:
   - See the predicted species (Setosa, Versicolor, or Virginica)
   - Check the confidence percentage for the prediction
   - Review probability distribution across all three species

3. **Explore Dataset**:
   - View sample data from the Iris dataset
   - Check statistical summaries (mean, std, min, max, etc.)

## 📊 Dataset Information

The Iris dataset contains:
- **150 samples** (50 per species)
- **4 features**:
  - Sepal length (cm)
  - Sepal width (cm)
  - Petal length (cm)
  - Petal width (cm)
- **3 classes**:
  - Iris Setosa
  - Iris Versicolor
  - Iris Virginica

## 🧪 Model Details

- **Algorithm**: Random Forest Classifier
- **Number of Estimators**: 100 trees
- **Train/Test Split**: 80/20
- **Expected Accuracy**: ~96-97%
- **Training**: Model trains automatically on app startup using cached resources

## 🚀 Deployment

### Deploy to Streamlit Cloud (Recommended)

1. **Push to GitHub**: Ensure your code is in a GitHub repository

2. **Go to Streamlit Cloud**: Visit [share.streamlit.io](https://share.streamlit.io)

3. **Deploy App**:
   - Click "New app"
   - Select your repository
   - Set main file path: `app.py`
   - Click "Deploy"

4. **Access Your App**: Get a public URL like `https://your-app.streamlit.app`

### Local Deployment
```bash
# Run on custom port
streamlit run app.py --server.port 8502

# Run with auto-reload on file changes
streamlit run app.py --server.runOnSave true
```

## 📝 Project Structure

```
ml-iris-classifier-streamlit/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
└── .gitignore            # Git ignore file
```

## 👨‍💻 Author

**Koushik**
- GitHub: [@Koushik926](https://github.com/Koushik926)
- Project: REVA University Day-0 Hands-On Project

## 📜 License

This project is open source and available under the MIT License.

## 🚀 Future Enhancements

- [ ] Add more ML models (SVM, KNN, Neural Networks)
- [ ] Model comparison dashboard
- [ ] Feature importance visualization
- [ ] Export predictions to CSV
- [ ] Add confusion matrix visualization
- [ ] Upload custom datasets

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 💖 Acknowledgments

- Iris Dataset: Ronald Fisher (1936)
- Streamlit Team for the amazing framework
- scikit-learn for ML tools
- REVA University for project guidance

---

<div align="center">
  <p>Built with ❤️ using Streamlit & scikit-learn</p>
  <p>🌸 Happy Predicting! 🌸</p>
</div>

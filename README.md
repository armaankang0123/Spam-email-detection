# Email Spam Detection

This is a machine learning project that detects whether a given email or message is **Spam** or **Ham** (Not Spam). It features a trained model using natural language processing techniques and a simple web interface built with Flask for making real-time predictions.
https://spam-email-detection-5m75.onrender.com/
## Project Structure

- `app.py`: The main Flask application that serves the web interface and handles predictions.
- `email-detection.ipynb`: A Jupyter Notebook containing the data exploration, preprocessing, and model training code.
- `spam.csv`: The dataset used to train the machine learning model.
- `spam_model.pkl`: The saved (pickled) trained machine learning model.
- `vectorizer.pkl`: The saved text vectorizer used to transform input text into numerical features for the model.
- `templates/`: Contains the HTML templates for the web interface (e.g., `index.html`).
- `static/`: Contains static assets like CSS styles or images.

## Prerequisites

Make sure you have Python installed. You will need the following libraries:
- `flask`
- `scikit-learn`
- `pandas` (for the Jupyter notebook)
- `jupyter` (if you want to run the notebook)

You can install the required packages using pip:

```bash
pip install flask scikit-learn pandas jupyter
```

## How to Run the Web App

1. Open your terminal or command prompt.
2. Navigate to the project directory.
3. Run the Flask application:
   ```bash
   python app.py
   ```
4. Open your web browser and go to `http://127.0.0.1:5000/`.
5. Enter a message in the text area and submit to see if it's Spam or Ham!

## How to Train the Model

If you want to re-train the model or explore the data:
1. Start Jupyter Notebook in the project directory:
   ```bash
   jupyter notebook
   ```
2. Open `email-detection.ipynb`.
3. Run the cells to process `spam.csv`, train the model, and export new `spam_model.pkl` and `vectorizer.pkl` files.

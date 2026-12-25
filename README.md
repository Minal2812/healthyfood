# Healthy Food: Health Prediction and Food Recommendation

A Flask web app that takes a person’s basic details and blood test values, predicts whether they are **Healthy** or **Not Healthy**, and suggests foods using Decision Tree classifiers.

> **Disclaimer:** This is an educational project. It is not a medical tool and must not be used for diagnosis or treatment.

## Features

- Login page leading to the prediction form
- Health status prediction (Healthy / Not Healthy), with the model’s test accuracy
- Food suggestions and related conditions based on a predicted class (1–10)
- Highlights for input values outside the thresholds set in the code
- Informational pages about predictive analytics and common diseases

## How It Works

| Model | Dataset | Records | Output |
|-------|---------|---------|--------|
| Decision Tree (entropy, max depth 5) | `healthfood.csv` | 403 | Healthy / Not Healthy |
| Decision Tree (default settings) | `bloodupdated.xlsx` | 5,979 | Class 1–10, mapped to foods and conditions |

Both models are trained on an 80/20 split each time a prediction is requested.

## Tech Stack

- **Backend:** Python, Flask
- **Machine learning:** scikit-learn, pandas, NumPy
- **Frontend:** HTML, CSS, JavaScript, Bootstrap, Jinja templates (UI based on a MACode ID template)

## Project Structure

```
Healthy/WebApp/
├── main.py               # Flask routes and models
├── healthfood.csv        # Health status dataset
├── bloodupdated.xlsx     # Food class dataset
├── static/               # CSS, JavaScript, images, fonts
└── templates/            # HTML pages
```

## Getting Started

1. Clone the repository
   ```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>/Healthy/WebApp
   ```
2. Create and activate a virtual environment
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS / Linux
   ```
3. Install the dependencies
   ```bash
   pip install flask flask-material pandas numpy scikit-learn scikit-image openpyxl
   ```
4. Run the app from the `WebApp` folder
   ```bash
   python main.py
   ```
5. Open http://127.0.0.1:5000/

The demo login details are set in `main.py`.

## Known Limitations

- The login is hardcoded, and the prediction page can be opened without logging in.
- The food model uses a fixed platelet value instead of the one entered.
- Input values are not validated on the server.
- Debug mode is enabled.

## Future Improvements

- Add proper authentication and server-side validation
- Train the models once and save them
- Use the entered platelet value in both models

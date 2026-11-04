# Rising Waters – Machine Learning Flood Prediction System

A machine learning system that predicts **flood** and **no-flood** conditions from rainfall and
environmental data. Four classification models (Decision Tree, Random Forest, KNN, XGBoost) are trained
and compared with standard evaluation metrics, and the best model is served by a **Flask** API to a
**React** frontend. The app shows short flood safety steps when a flood is predicted, and a brief safety note when it is not.

![Flood prediction result](docs/flood_result.png)

## Tech stack
Python · Pandas · NumPy · Scikit-learn · XGBoost · Matplotlib · Flask · React (Vite)

## Folder structure
```
RisingWaters/
├── data/
│   └── flood.csv                 # Kaggle Flood Prediction dataset (50,000 rows)
├── ml/
│   ├── eda.py                    # exploratory data analysis
│   ├── eda_charts/               # 8 EDA charts
│   └── train_model.py            # preprocessing, training, model comparison
├── backend/                      # Flask REST API
│   ├── app.py                    # /api/factors, /api/model, /api/predict
│   ├── factors.py                # factor labels and result messages
│   ├── model/                    # flood_model.pkl, model_info.json, model_comparison.csv
│   └── requirements.txt
├── frontend/                     # React UI (Vite)
│   ├── index.html
│   ├── vite.config.js            # forwards /api to Flask on port 5000
│   ├── package.json
│   └── src/
│       ├── App.jsx
│       ├── api.js                # calls to the backend
│       ├── styles.css
│       ├── data/examples.js      # sample high-risk and low-risk inputs
│       └── components/
│           ├── Header.jsx
│           ├── FactorForm.jsx
│           ├── FactorInput.jsx
│           ├── ResultPanel.jsx
│           └── ModelComparison.jsx
├── docs/                         # screenshots
└── README.md
```

## Dataset
**Flood Prediction Dataset (Kaggle)**: 50,000 regions, 20 risk factors each scored 0 (low risk) to 10 (high risk),
and a `FloodProbability` value.

| Group | Factors |
|---|---|
| Rainfall and climate | MonsoonIntensity, ClimateChange, CoastalVulnerability |
| Land and environment | TopographyDrainage, Deforestation, Siltation, Landslides, Watersheds, WetlandLoss, AgriculturalPractices |
| Water infrastructure | RiverManagement, DamsQuality, DrainageSystems, DeterioratingInfrastructure |
| People and planning | Urbanization, Encroachments, PopulationScore, IneffectiveDisasterPreparedness, InadequatePlanning, PoliticalFactors |

**Target:** `Flood = 1` if `FloodProbability ≥ 0.5`, else `0` (25,513 flood, 24,487 no flood).

## EDA findings (`python ml/eda.py`)
- **Data quality:** 50,000 rows, all numeric, no missing values, no duplicates.
- **Outliers:** 1.4% of values are above the expected maximum of 10 (up to 22). They are capped at 10 in training.
- **Class balance:** 51% flood, 49% no flood, so no resampling is needed.
- **Target:** FloodProbability ranges from 0.285 to 0.725 and is centred on 0.50.
- **Correlation with flood probability:** every factor is positively correlated (0.215–0.229), so no single factor dominates.
- **Multicollinearity:** the highest correlation between any two factors is 0.013, so the factors are independent.
- **Key insight:** the sum of all 20 factors correlates almost perfectly (1.0) with flood probability.
  Flood risk comes from many pressures adding up, not from any one factor.

## Preprocessing
1. Drop missing values and duplicates.
2. Cap factor values to the 0–10 range.
3. Create the binary `Flood` target from `FloodProbability`.
4. 80/20 stratified train/test split (40,000 / 10,000).
5. StandardScaler inside each model's pipeline (important for KNN).

## Model comparison (test set of 10,000)
| Model | Accuracy | Precision | Recall | F1 | ROC-AUC | 5-fold CV |
|---|---|---|---|---|---|---|
| **XGBoost** | **94.5%** | **94.7%** | **94.5%** | **94.6%** | **99.0%** | **94.4%** |
| Random Forest | 90.3% | 89.9% | 91.3% | 90.6% | 97.1% | 90.5% |
| KNN | 89.7% | 95.5% | 83.8% | 89.2% | 97.5% | 89.6% |
| Decision Tree | 67.8% | 69.8% | 65.2% | 67.4% | 73.4% | 68.5% |

XGBoost is selected by F1 score. A single decision tree struggles because flood risk depends on all
20 factors adding up, which one tree splitting a few features at a time cannot capture well.
Ensembles (Random Forest, XGBoost) combine many trees and capture it much better.

## How to run
You need Python 3.9+ and Node.js 18+.

**1. Backend (terminal 1)**
```bash
cd backend
pip install -r requirements.txt
python app.py                  # runs on http://127.0.0.1:5000
```

**2. Frontend (terminal 2)**
```bash
cd frontend
npm install
npm run dev                    # open http://localhost:5173
```

**Optional: re-run EDA and training (from the project root)**
```bash
python ml/eda.py
python ml/train_model.py       # retrains and overwrites backend/model/
```

## How the app works
1. The user types a whole number from 0 (low risk) to 10 (high risk) into each of the 20 entry boxes.
   "High risk" and "Low risk" buttons fill sample values for a quick demo.
2. The app checks that every box is filled and every value is 0–10, then sends the values to `POST /api/predict`.
3. Flask validates the values again, runs the XGBoost model and returns the prediction, flood probability and a short message.
4. **Flood:** a red card shows "Flood likely", the probability and four short safety steps.
   **No flood:** a green card shows "No flood", the probability and two short tips.
5. The model comparison table at the bottom is loaded from `GET /api/model`.

![No flood result](docs/no_flood_result.png)

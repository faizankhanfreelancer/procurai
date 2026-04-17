# AI-Powered Crop Recommendation Agent

A production-grade, international-level AI system that recommends the most suitable crops based on soil, weather, and environmental conditions. Built with Machine Learning, Data Science, and modern full-stack development.

![Crop Recommendation Agent](https://img.shields.io/badge/AI-Crop%20Recommendation-green)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-teal)
![React](https://img.shields.io/badge/React-18+-cyan)
![ML](https://img.shields.io/badge/ML-Random%20Forest%20%7C%20XGBoost%20%7C%20MLP-orange)

## Features

### Core Functionality
- **Multi-Model ML Pipeline**: Random Forest, XGBoost, and Neural Network classifiers
- **Hyperparameter Tuning**: GridSearchCV for optimal model performance
- **Cross-Validation**: 5-fold stratified cross-validation
- **Model Explainability**: SHAP values for feature importance analysis
- **22 Crop Classes**: Rice, Maize, Cotton, Banana, Apple, and more

### Smart Features
- **Crop Prediction**: AI-powered recommendations with confidence scores
- **Fertilizer Recommendations**: NPK deficit analysis and suggestions
- **Profitability Analysis**: ROI, profit margins, and market price integration
- **Weather Integration**: Real-time weather data fetching
- **Explainable AI**: Human-readable reasoning for recommendations

### Production Features
- **RESTful API**: FastAPI with automatic Swagger documentation
- **JWT Authentication**: Secure user authentication
- **Input Validation**: Pydantic models for data validation
- **Docker Support**: Containerized deployment
- **Responsive UI**: React + Tailwind CSS frontend

## Project Structure

```
crop-recommendation-agent/
├── backend/               # FastAPI backend
│   ├── main.py           # Main API application
│   └── requirements.txt  # Python dependencies
├── frontend/             # React frontend
│   ├── src/             # Source code
│   ├── public/          # Static assets
│   └── package.json     # Node dependencies
├── models/              # Trained ML models
│   ├── random_forest_model.pkl
│   ├── xgboost_model.pkl
│   ├── mlp_model.pkl
│   ├── scaler.pkl
│   ├── label_encoder.pkl
│   └── *.png           # Visualization plots
├── data/                # Dataset
│   └── crop_recommendation.csv
├── notebooks/           # Jupyter notebooks
├── docker/              # Docker configurations
│   ├── Dockerfile.backend
│   ├── Dockerfile.frontend
│   └── nginx.conf
├── docker-compose.yml   # Docker Compose configuration
└── README.md           # This file
```

## Tech Stack

### Backend
- **FastAPI**: High-performance web framework
- **scikit-learn**: Machine Learning algorithms
- **XGBoost**: Gradient boosting framework
- **SHAP**: Model explainability
- **Pydantic**: Data validation
- **Python-JOSE**: JWT authentication

### Frontend
- **React 18**: UI library
- **TypeScript**: Type safety
- **Tailwind CSS**: Utility-first styling
- **shadcn/ui**: UI components
- **Lucide React**: Icons

### ML Models
- **Random Forest**: 82.3% accuracy (Best Model)
- **XGBoost**: 81.1% accuracy
- **MLP (Neural Network)**: 73.9% accuracy

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 20+
- Docker (optional)

### Local Development

#### 1. Clone the Repository
```bash
git clone <repository-url>
cd crop-recommendation-agent
```

#### 2. Setup Backend
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r backend/requirements.txt

# Run the backend
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

API Documentation:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

#### 3. Setup Frontend
```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

The frontend will be available at `http://localhost:5173`

### Docker Deployment

#### Using Docker Compose (Recommended)
```bash
# Build and start all services
docker-compose up --build

# Run in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

#### Manual Docker Build
```bash
# Build backend
docker build -f docker/Dockerfile.backend -t crop-agent-backend .

# Build frontend
docker build -f docker/Dockerfile.frontend -t crop-agent-frontend .

# Run containers
docker run -p 8000:8000 crop-agent-backend
docker run -p 80:80 crop-agent-frontend
```

## API Endpoints

### Core Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API info |
| `/health` | GET | Health check |
| `/predict` | POST | Get crop recommendation |
| `/explain` | POST | Get explainable AI insights |
| `/fertilizer-recommendation` | POST | Get fertilizer suggestions |
| `/profitability/{crop}` | GET | Get profitability analysis |
| `/weather/{location}` | GET | Get weather data |
| `/crop-info/{crop_name}` | GET | Get crop information |
| `/crops` | GET | List all supported crops |

### Example API Request

```bash
# Predict crop
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "N": 90,
    "P": 42,
    "K": 43,
    "temperature": 20.8,
    "humidity": 82.0,
    "ph": 6.5,
    "rainfall": 202.9
  }'
```

### Example Response

```json
{
  "recommended_crop": "rice",
  "confidence": 0.92,
  "top_3_crops": [
    {"crop": "rice", "confidence": 0.92},
    {"crop": "maize", "confidence": 0.65},
    {"crop": "cotton", "confidence": 0.45}
  ],
  "model_used": "Random Forest",
  "explanation": "Rice is recommended with 92% confidence due to optimal nitrogen levels, high humidity, and appropriate rainfall.",
  "input_features": {
    "N": 90,
    "P": 42,
    "K": 43,
    "temperature": 20.8,
    "humidity": 82.0,
    "ph": 6.5,
    "rainfall": 202.9
  }
}
```

## Input Parameters

| Parameter | Range | Unit | Description |
|-----------|-------|------|-------------|
| N | 0-200 | mg/kg | Nitrogen content in soil |
| P | 0-200 | mg/kg | Phosphorus content in soil |
| K | 0-200 | mg/kg | Potassium content in soil |
| temperature | 0-50 | °C | Atmospheric temperature |
| humidity | 0-100 | % | Relative humidity |
| ph | 0-14 | - | Soil pH value |
| rainfall | 0-500 | mm | Annual rainfall |

## Supported Crops (22)

### Cereals
- Rice, Maize

### Pulses
- Chickpea, Kidney Beans, Pigeon Peas, Moth Beans, Mung Bean, Black Gram, Lentil

### Fruits
- Pomegranate, Banana, Mango, Grapes, Watermelon, Muskmelon, Apple, Orange, Papaya, Coconut

### Commercial Crops
- Cotton, Jute, Coffee

## Model Performance

| Model | Accuracy | CV Score | F1-Score |
|-------|----------|----------|----------|
| Random Forest | 82.3% | 82.8% | 0.82 |
| XGBoost | 81.1% | 81.3% | 0.81 |
| Neural Network (MLP) | 73.9% | 77.4% | 0.74 |

### Feature Importance

Based on SHAP analysis:
1. **Nitrogen (N)** - Most important feature
2. **Potassium (K)** - Second most important
3. **Rainfall** - Third most important
4. **Temperature** - Moderate importance
5. **Phosphorus (P)** - Moderate importance
6. **Humidity** - Lower importance
7. **pH** - Least important

## Screenshots

### Input Form
![Input Form](docs/screenshots/input-form.png)

### Prediction Results
![Results](docs/screenshots/results.png)

### Fertilizer Recommendations
![Fertilizer](docs/screenshots/fertilizer.png)

### Profitability Analysis
![Profitability](docs/screenshots/profitability.png)

## Development

### Running Tests
```bash
# Backend tests
pytest tests/

# Frontend tests
npm test
```

### Training New Models
```bash
# Run the training notebook
jupyter notebook notebooks/model_training.ipynb
```

### Adding New Crops
1. Update `CROP_OPTIMAL_RANGES` in `backend/main.py`
2. Add market prices to `MARKET_PRICES`
3. Add cultivation costs to `CULTIVATION_COSTS`
4. Add yield estimates to `YIELD_ESTIMATES`
5. Retrain models with updated dataset

## Deployment

### AWS Deployment
```bash
# Using ECS
docker-compose -f docker-compose.aws.yml up

# Using Elastic Beanstalk
eb init
eb create
eb deploy
```

### Render Deployment
1. Connect your GitHub repository
2. Create a new Web Service
3. Select Docker environment
4. Deploy

### Vercel Deployment (Frontend Only)
```bash
cd frontend
vercel --prod
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `SECRET_KEY` | JWT secret key | `your-secret-key` |
| `MODEL_PATH` | Path to ML models | `/app/models` |
| `PYTHONPATH` | Python path | `/app` |
| `WEATHER_API_KEY` | OpenWeatherMap API key | - |

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Dataset based on agricultural research from Indian Chamber of Food and Agriculture
- SHAP library for model explainability
- FastAPI team for the excellent web framework
- shadcn/ui for beautiful React components

## Contact

For questions or support, please open an issue on GitHub or contact the maintainers.

---

**Made with ❤️ for farmers worldwide**

# Phishing Email Detector - Setup Guide

## Overview
This is a Chrome extension that uses **AI-powered phishing detection** with a Python backend. The extension sends webpage content to a locally-running Flask server with a trained machine learning model (RandomForest Classifier) to analyze and score phishing risk.

## Architecture
```
Chrome Extension (popup.html/js)
         ↓
    (extracts text)
         ↓
Flask Server (localhost:5000)
         ↓
    ML Model (scikit-learn)
         ↓
    Risk Score (Low/Medium/High)
         ↓
Chrome Extension (displays results)
```

## Prerequisites
- Python 3.8+ installed
- Google Chrome browser
- pip (Python package manager)

## Setup Instructions

### Step 1: Install Python Dependencies
```bash
cd c:\Users\Admin\Desktop\Project
pip install -r requirements.txt
```

### Step 2: Train the AI Model
This creates the `phishing_model.pkl` file used by the server:
```bash
python train_model.py
```

You should see output like:
```
Training phishing detection model...
Model saved as 'phishing_model.pkl'

Test Results:
Text: 'urgent verify account now' -> PHISHING (confidence: 95.2%)
Text: 'thank you for your order' -> LEGITIMATE (confidence: 92.1%)
...
```

### Step 3: Start the Python Flask Server
```bash
python app.py
```

You should see:
```
Starting Phishing Detection Server...
Server running at http://localhost:5000
API endpoints:
  POST /api/analyze - Analyze a single text
  POST /api/batch-analyze - Analyze multiple texts
  GET /api/health - Health check
```

**Keep this terminal open!** The server must be running for the extension to work.

### Step 4: Load the Extension in Chrome
1. Open Chrome and go to: `chrome://extensions/`
2. Enable **Developer mode** (toggle in top right)
3. Click **Load unpacked**
4. Navigate to: `c:\Users\Admin\Desktop\Project\PhishingEmailDetector`
5. Click **Select Folder**
6. The extension should now appear in your extensions list

## How to Use

1. **Open any webpage** (Gmail, email, news site, etc.)
2. **Click the extension icon** in the Chrome toolbar
3. **Click "Scan Page"** button
4. **Wait for results** - the extension will:
   - Extract text from the page
   - Send it to the Python server
   - Receive AI analysis
   - Display risk level and confidence score

## Results Explanation

### Risk Levels
- **Low** (Green): Page appears legitimate based on AI analysis
- **Medium** (Orange): Some phishing indicators detected - exercise caution
- **High** (Red): Strong phishing indicators - do NOT provide personal information

### Confidence Score
The AI confidence (0-100%) indicates how certain the model is about its classification.

## Model Details

**Trained on:**
- Phishing email phrases (urgent, verify, confirm, etc.)
- Legitimate email phrases (order confirmation, thank you, etc.)

**Algorithm:** RandomForest Classifier with TF-IDF text vectorization
**Performance:** Trained on 40 labeled examples with 50% phishing, 50% legitimate

## API Endpoints

### POST /api/analyze
Analyze a single text for phishing indicators
```bash
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"content": "Urgent verify account now"}'
```

Response:
```json
{
  "risk": "High",
  "score": 95.2,
  "confidence": 95.2,
  "model": "AI Trained Model (RandomForest)"
}
```

### GET /api/health
Check if server and model are running
```bash
curl http://localhost:5000/api/health
```

### POST /api/batch-analyze
Analyze multiple texts at once
```bash
curl -X POST http://localhost:5000/api/batch-analyze \
  -H "Content-Type: application/json" \
  -d '{"texts": ["text1", "text2"]}'
```

## Troubleshooting

### Error: "Connection Error - Python server not running"
**Solution:** Start the Flask server with `python app.py` in a terminal

### Error: "Model file not found"
**Solution:** Run `python train_model.py` to train and create the model

### Extension not working after loading
**Solution:** Reload the extension:
1. Go to `chrome://extensions/`
2. Find "Phishing Email Detector"
3. Click the refresh icon

### Port 5000 already in use
**Solution:** Change the port in `app.py` line 111 and in `popup.js` line 3:
```python
# In app.py
app.run(debug=True, port=5001, use_reloader=False)
```

```javascript
// In popup.js
const API_URL = 'http://localhost:5001/api/analyze';
```

## Files Structure
```
PhishingEmailDetector/
├── manifest.json          # Extension configuration (Manifest V3)
├── popup.html            # Pop-up UI
├── popup.js              # Extension logic (communicates with server)
├── content.js            # Placeholder
└── styles.css            # Styling

Project Root/
├── app.py                # Flask server with API
├── train_model.py        # Script to train ML model
├── phishing_model.pkl    # Trained model (created after running train_model.py)
└── requirements.txt      # Python dependencies
```

## Future Improvements
- Train model on larger phishing/legitimate email dataset
- Add more sophisticated NLP features
- Implement URL reputation checking
- Add email header analysis
- Deploy server to cloud (AWS, Google Cloud, etc.)
- Use deep learning models (BERT, GPT)
- Add persistent local database of known phishing sites

## License
This project is provided as-is for educational purposes.

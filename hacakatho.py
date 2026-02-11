<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🌿 PlantCare AI - Disease Detection</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            color: #333;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }

        header {
            text-align: center;
            color: white;
            margin-bottom: 40px;
        }

        h1 {
            font-size: 3em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }

        .subtitle {
            font-size: 1.2em;
            opacity: 0.9;
        }

        .upload-section {
            background: white;
            border-radius: 20px;
            padding: 40px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            margin-bottom: 30px;
        }

        .upload-area {
            border: 3px dashed #4CAF50;
            border-radius: 15px;
            padding: 50px;
            text-align: center;
            transition: all 0.3s ease;
            cursor: pointer;
            background: #f8fff9;
        }

        .upload-area:hover, .upload-area.dragover {
            border-color: #45a049;
            background: #e8f5e8;
            transform: scale(1.02);
        }

        .upload-icon {
            font-size: 4em;
            color: #4CAF50;
            margin-bottom: 20px;
        }

        .upload-text {
            font-size: 1.3em;
            color: #666;
            margin-bottom: 10px;
        }

        #fileInput {
            display: none;
        }

        .btn {
            background: linear-gradient(45deg, #4CAF50, #45a049);
            color: white;
            border: none;
            padding: 15px 30px;
            border-radius: 50px;
            font-size: 1.1em;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 5px 15px rgba(76, 175, 80, 0.4);
            margin-top: 20px;
        }

        .btn:hover:not(:disabled) {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(76, 175, 80, 0.6);
        }

        .btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none;
        }

        .results {
            display: none;
            background: white;
            border-radius: 20px;
            padding: 30px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            margin-top: 20px;
        }

        .diagnosis {
            text-align: center;
            margin-bottom: 30px;
        }

        .disease-name {
            font-size: 2.5em;
            font-weight: bold;
            margin-bottom: 10px;
        }

        .healthy { color: #4CAF50; }
        .blight { color: #FF9800; }
        .virus { color: #f44336; }

        .confidence {
            font-size: 1.5em;
            color: #666;
        }

        .confidence-bar {
            width: 100%;
            height: 20px;
            background: #e0e0e0;
            border-radius: 10px;
            overflow: hidden;
            margin: 20px 0;
        }

        .confidence-fill {
            height: 100%;
            background: linear-gradient(90deg, #4CAF50, #8BC34A);
            transition: width 1s ease;
        }

        .treatment {
            background: #f8f9fa;
            border-radius: 15px;
            padding: 25px;
            margin-top: 20px;
            border-left: 5px solid #4CAF50;
        }

        .history {
            background: white;
            border-radius: 20px;
            padding: 30px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        }

        .history-item {
            padding: 15px;
            border-bottom: 1px solid #eee;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .history-item:last-child {
            border-bottom: none;
        }

        @media (max-width: 768px) {
            h1 { font-size: 2em; }
            .upload-section { padding: 20px; }
            .upload-area { padding: 30px 20px; }
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🌿 PlantCare AI</h1>
            <p class="subtitle">Advanced Plant Disease Detection using Transfer Learning</p>
        </header>

        <div class="upload-section">
            <div class="upload-area" onclick="document.getElementById('fileInput').click()">
                <div class="upload-icon">📁</div>
                <div class="upload-text">Click to upload plant leaf image or drag & drop</div>
                <div style="color: #999; font-size: 0.9em;">JPG, PNG (Max 5MB)</div>
            </div>
            <input type="file" id="fileInput" accept="image/*">
            <div style="text-align: center;">
                <button id="predictBtn" class="btn" onclick="predictDisease()" disabled>
                    🔍 Detect Disease
                </button>
            </div>
        </div>

        <div class="results" id="results">
            <div class="diagnosis">
                <div id="diseaseName" class="disease-name"></div>
                <div id="confidenceText" class="confidence"></div>
                <div class="confidence-bar">
                    <div id="confidenceFill" class="confidence-fill" style="width: 0%"></div>
                </div>
                <div id="imagePreview" style="margin-top: 20px;"></div>
            </div>
            <div class="treatment">
                <h3>💊 Recommended Treatment</h3>
                <div id="treatmentText"></div>
            </div>
        </div>

        <div class="history">
            <h2>📋 Recent Predictions</h2>
            <div id="historyList">
                <div style="color: #999; text-align: center; padding: 20px;">
                    No predictions yet. Upload an image to get started!
                </div>
            </div>
        </div>
    </div>

    <script>
        // Drag & drop functionality
        const uploadArea = document.querySelector('.upload-area');
        const fileInput = document.getElementById('fileInput');
        const predictBtn = document.getElementById('predictBtn');
        let selectedFile = null;

        // Drag events
        ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
            uploadArea.addEventListener(eventName, preventDefaults, false);
        });

        function preventDefaults(e) {
            e.preventDefault();
            e.stopPropagation();
        }

        ['dragenter', 'dragover'].forEach(eventName => {
            uploadArea.addEventListener(eventName, highlight, false);
        });

        ['dragleave', 'drop'].forEach(eventName => {
            uploadArea.addEventListener(eventName, unhighlight, false);
        });

        function highlight(e) {
            uploadArea.classList.add('dragover');
        }

        function unhighlight(e) {
            uploadArea.classList.remove('dragover');
        }

        uploadArea.addEventListener('drop', handleDrop, false);

        // File selection
        fileInput.addEventListener('change', (e) => {
            if (e.target.files[0]) {
                handleFile(e.target.files[0]);
            }
        });

        function handleDrop(e) {
            const dt = e.dataTransfer;
            const files = dt.files;
            if (files.length > 0) {
                handleFile(files[0]);
            }
        }

        function handleFile(file) {
            if (file.type.startsWith('image/') && file.size < 5 * 1024 * 1024) {
                selectedFile = file;
                predictBtn.disabled = false;
                uploadArea.innerHTML = `
                    <div style="color: #4CAF50; font-size: 1.1em;">
                        ✅ ${file.name} selected
                    </div>
                    <div style="color: #999; font-size: 0.9em;">${formatFileSize(file.size)}</div>
                `;
            } else {
                alert('Please select a valid image file (JPG, PNG) under 5MB');
            }
        }

        function formatFileSize(bytes) {
            if (bytes === 0) return '0 Bytes';
            const k = 1024;
            const sizes = ['Bytes', 'KB', 'MB'];
            const i = Math.floor(Math.log(bytes) / Math.log(k));
            return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
        }

        // Predict disease - connects to FastAPI backend
        async function predictDisease() {
            if (!selectedFile) return;

            const formData = new FormData();
            formData.append('file', selectedFile);

            predictBtn.disabled = true;
            predictBtn.textContent = '🔍 Analyzing...';

            try {
                const response = await fetch('http://localhost:8000/predict', {
                    method: 'POST',
                    body: formData
                });

                if (!response.ok) {
                    throw new Error(`API Error: ${response.status}`);
                }

                const result = await response.json();
                displayResults(result);
                addToHistory(result);
                
            } catch (error) {
                console.error('Prediction error:', error);
                alert('❌ Error connecting to backend. Make sure FastAPI is running on port 8000.');
            } finally {
                predictBtn.disabled = false;
                predictBtn.textContent = '🔍 Detect Disease';
            }
        }

        function displayResults(result) {
            const diseaseMap = {
                'healthy': { name: 'Healthy Plant ✅', class: 'healthy' },
                'early_blight': { name: 'Early Blight ⚠️', class: 'blight' },
                'late_blight': { name: 'Late Blight ⚠️', class: 'blight' },
                'mosaic_virus': { name: 'Mosaic Virus 🚨', class: 'virus' }
            };

            const disease = diseaseMap[result.disease] || diseaseMap['healthy'];
            
            // Update diagnosis
            document.getElementById('diseaseName').textContent = disease.name;
            document.getElementById('diseaseName').className = `disease-name ${disease.class}`;
            document.getElementById('confidenceText').textContent = `Confidence: ${(result.confidence * 100).toFixed(1)}%`;
            
            // Confidence bar
            document.getElementById('confidenceFill').style.width = `${result.confidence * 100}%`;

            // Show uploaded image
            const reader = new FileReader();
            reader.onload = function(e) {
                document.getElementById('imagePreview').innerHTML = 
                    `<img src="${e.target.result}" style="max-width: 300px; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.2);">`;
            };
            reader.readAsDataURL(selectedFile);

            // Treatment recommendations
            const treatments = {
                'healthy': '✅ Your plant is perfectly healthy! Continue with regular care and monitoring.',
                'early_blight': '🍄 **Early Blight**<br>Apply fungicide (Mancozeb), remove infected leaves, improve air circulation and avoid overhead watering.',
                'late_blight': '🌧️ **Late Blight**<br>Use copper-based fungicide, avoid overhead watering, remove plant debris, and ensure good spacing.',
                'mosaic_virus': '🦠 **Mosaic Virus**<br>Remove infected plants immediately, control aphids, disinfect tools between uses, and monitor neighboring plants.'
            };

            document.getElementById('treatmentText').innerHTML = treatments[result.disease] || 'Consult local agricultural expert.';

            // Show results
            document.getElementById('results').style.display = 'block';
            document.getElementById('results').scrollIntoView({ behavior: 'smooth' });
        }

        function addToHistory(result) {
            const historyList = document.getElementById('historyList');
            const newEntry = document.createElement('div');
            newEntry.className = 'history-item';
            newEntry.innerHTML = `
                <div>
                    <strong>${result.disease.replace('_', ' ').toUpperCase()}</strong>
                </div>
                <div style="color: #4CAF50; font-weight: bold;">
                    ${(result.confidence * 100).toFixed(1)}%
                </div>
            `;
            historyList.insertBefore(newEntry, historyList.firstChild);
            
            // Keep only last 10
            while (historyList.children.length > 10) {
                historyList.removeChild(historyList.lastChild);
            }
        }
    </script>
</body>
</html>


let selectedFile = null;

function showFilename() {
    const input = document.getElementById('fileInput');
    selectedFile = input.files[0];
    document.getElementById('filename').textContent = '✅ ' + selectedFile.name;
}

async function analyzeLogs() {
    if (!selectedFile) {
        alert('Sélectionne un fichier de logs d\'abord !');
        return;
    }

    // Afficher le loading
    document.getElementById('loading').style.display = 'block';
    document.getElementById('result').style.display = 'none';

    // Préparer les données
    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
        // Envoyer à FastAPI
        const response = await fetch('/analyze', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        // Afficher le résultat
        document.getElementById('loading').style.display = 'none';
        const resultDiv = document.getElementById('result');
        resultDiv.style.display = 'block';
        resultDiv.className = '';
        resultDiv.textContent = data.rapport;

    } catch (error) {
        document.getElementById('loading').style.display = 'none';
        const resultDiv = document.getElementById('result');
        resultDiv.style.display = 'block';
        resultDiv.className = 'error';
        resultDiv.textContent = '❌ Erreur : ' + error.message;
    }
}

async function loadSample() {
    // Charger le fichier sample.log comme exemple
    const response = await fetch('/sample');
    const data = await response.json();
    const resultDiv = document.getElementById('result');
    resultDiv.style.display = 'block';
    resultDiv.textContent = data.rapport;
}

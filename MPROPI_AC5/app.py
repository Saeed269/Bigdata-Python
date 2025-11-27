from flask import Flask, request, jsonify, render_template_string
from World import buildCountryList

app = Flask(__name__)

paises = buildCountryList()

HOME_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Consulta de Países</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background-color: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
            text-align: center;
        }
        .form-group {
            margin: 20px 0;
        }
        label {
            display: block;
            margin-bottom: 5px;
            font-weight: bold;
            color: #555;
        }
        input[type="text"] {
            width: 100%;
            padding: 10px;
            border: 1px solid #ddd;
            border-radius: 5px;
            font-size: 16px;
            box-sizing: border-box;
        }
        button {
            background-color: #4CAF50;
            color: white;
            padding: 12px 30px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
            margin-top: 10px;
        }
        button:hover {
            background-color: #45a049;
        }
        .result {
            margin-top: 20px;
            padding: 15px;
            background-color: #f9f9f9;
            border-radius: 5px;
            border-left: 4px solid #4CAF50;
        }
        .error {
            border-left-color: #f44336;
            background-color: #ffebee;
        }
        pre {
            background-color: #f4f4f4;
            padding: 10px;
            border-radius: 5px;
            overflow-x: auto;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🌍 Consulta de Datos de Países</h1>
        
        <form id="countryForm">
            <div class="form-group">
                <label for="country">Nombre del país:</label>
                <input type="text" id="country" name="country" 
                       placeholder="Ejemplo: Spain" required>
            </div>
            <button type="submit">Buscar País</button>
        </form>
        
        <div id="result"></div>
    </div>

    <script>
        document.getElementById('countryForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const country = document.getElementById('country').value;
            const resultDiv = document.getElementById('result');
            
            const formData = new FormData();
            formData.append('country', country);
            
            const response = await fetch('/countryData', {
                method: 'POST',
                body: formData
            });
            
            const data = await response.json();
            
            if (data.error) {
                resultDiv.innerHTML = '<div class="result error"><strong>Error:</strong> ' + data.error + '</div>';
            } else {
                resultDiv.innerHTML = '<div class="result"><h3>Datos de ' + data.Country + '</h3><pre>' + JSON.stringify(data, null, 2) + '</pre></div>';
            }
        });
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HOME_TEMPLATE)

@app.route('/countryData', methods=['POST'])
def country_data():
    country = request.form.get('country')
    
    if not country:
        return jsonify({'error': 'No se ha proporcionado ningún país'}), 400
    
    for pais in paises:
        if pais['Country'].lower() == country.lower():
            return jsonify(pais)
    
    return jsonify({'error': 'No se han encontrado datos para el país "' + country + '"'}), 404

if __name__ == '__main__':
    print("Aplicación Flask para Consulta de Países")
    print("Accede a: http://127.0.0.1:5000/")
    app.run(debug=True, host='0.0.0.0', port=5000)

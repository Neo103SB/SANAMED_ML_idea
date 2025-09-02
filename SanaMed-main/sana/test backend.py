from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Permet d'autoriser les requêtes cross-origin

@app.route('/search', methods=['POST'])
def search():
    search_term = request.json['searchTerm']

    # Simuler les résultats de recherche
    search_results = [
        { 'summary': 'Résumé du fichier 1' },
        { 'summary': 'Résumé du fichier 2' },
        { 'summary': 'Résumé du fichier 3' }
    ]

    return jsonify(search_results)

if __name__ == '__main__':
    app.run()

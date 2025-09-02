from flask import Flask, render_template, request
from flask import jsonify
import PyPDF2
import os

import json

from flask import Flask, render_template, request, redirect
from pdf_summarizer import (summarize, find_related_pdfs, extract_text_from_pdf)

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('patient.html')


@app.route('/Creation_Entite')
def Creation_Entite():
    return render_template('Creation Entite.html')


@app.route('/sanaMed_essai1')
def sanaMed_essai1():
    return render_template('Essai 1 SanaMed.html')


@app.route('/document_synthese')
def document_synthese():
    return render_template('Document de synthese.html')

@app.route('/Acceuil')
def Acceuil():
    return render_template('Acceuil.html')

@app.route('/tableau_de_bord')
def tableau_de_bord():
    return render_template('Tableau de bord.html')

@app.route('/espace_echange')
def espace_echange():
    return render_template('Espace Echange.html')


@app.route('/search', methods=['POST'])
def search():
    query = request.form.get("query")
    print(query)
    directory = "Patients/DMP Jean DUPONT"
    related_pdfs = find_related_pdfs(query, directory)
    results = []

    for match in related_pdfs:
        result = {
            "title": match["file_name"],
            "date": match["similarity_score"],
            "relatable_sentence": match["relatable_sentence"],
            "pdf_url": "/static/Patients/" + match["file_name"]
        }
        results.append(result)

    # Return the search results as JSON
    return json.dumps(results)
    return render_template('results.html', results=results)


if __name__ == '__main__':
    app.run(debug=True)

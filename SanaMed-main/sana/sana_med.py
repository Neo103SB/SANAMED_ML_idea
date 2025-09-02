import glob
import os
from datetime import time

from flask import Flask, render_template, request
import PyPDF2
import re
def get_patient_info():
    patient_info = {}
    for pdf_file in glob.glob('Patients/*.pdf'):
        with open(pdf_file, 'rb') as f:
            pdf_reader = PyPDF2.PdfFileReader(f)
            text = ''
            for page in range(pdf_reader.getNumPages()):
                text += pdf_reader.getPage(page).extractText()
            match = re.search(r'Patient Name: (.+?)\n', text)
            if match:
                patient_info['Name'] = match.group(1)
            match = re.search(r'Patient ID: (.+?)\n', text)
            if match:
                patient_info['ID'] = match.group(1)
            match = re.search(r'Date of Birth: (.+?)\n', text)
            if match:
                patient_info['Date of Birth'] = match.group(1)
            match = re.search(r'Gender: (.+?)\n', text)
            if match:
                patient_info['Gender'] = match.group(1)
            match = re.search(r'Address: (.+?)\n', text)
            if match:
                patient_info['Address'] = match.group(1)
            match = re.search(r'Phone: (.+?)\n', text)
            if match:
                patient_info['Phone'] = match.group(1)
    return patient_info
def search(query):
    results = []
    for pdf_file in glob.glob('Patients/*.pdf'):
        with open(pdf_file, 'rb') as f:
            pdf_reader = PyPDF2.PdfFileReader(f)
            text = ''
            for page in range(pdf_reader.getNumPages()):
                text += pdf_reader.getPage(page).extractText()
            if query in text:
                summary = text[:4000]
                title = pdf_file.split('/')[-1]
                date = time.ctime(os.path.getctime(pdf_file))
                results.append({'title': title, 'date': date, 'summary': summary})
    return results
#app = Flask(__name__)
#@app.route('/', methods=['GET', 'POST'])
#def index():
#    if request.method == 'POST':
#        query = request.form['query']
#        results = search(query)
#        return render_template('index.html', results=results)
#    else:
#        return render_template('templates/results.html')
#if __name__ == '__main__':
#    app.run(debug=True)
from flask import Flask, render_template, request
import PyPDF2
import os

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('patient.html')


@app.route('/search', methods=['POST'])
def search():
    patient = request.form['patient']
    query = request.form['query']
    results = []
    path = os.path.join(os.getcwd(), 'Patients', patient)
    for file in os.listdir(path):
        if file.endswith('.pdf'):
            with open(os.path.join(path, file), 'rb') as f:
                pdf_reader = PyPDF2.PdfFileReader(f)
                for page in range(pdf_reader.getNumPages()):
                    text = pdf_reader.getPage(page).extractText()
                    if query.lower() in text.lower():
                        summary = text.split(query)[0] + query + text.split(query)[1]
                        results.append(
                            {'title': file, 'date': os.path.getctime(os.path.join(path, file)), 'summary': summary})
    return render_template('results.html', results=results)


if __name__ == '__main__':
    app.run(debug=True)

print(get_patient_info())
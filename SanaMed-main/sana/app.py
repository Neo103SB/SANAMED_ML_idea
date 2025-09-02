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
                            {'title': file, 'date': os.path.getctime (os.path.join(path, file)), 'summary': summary})
    return render_template('results.html', results=results)


if __name__ == '__main__':
    app.run(debug=True)

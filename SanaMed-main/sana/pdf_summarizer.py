import PyPDF2
import textract
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from collections import defaultdict
from heapq import nlargest
import os
import re
import string
from typing import List, Tuple
import logging

nltk.download('punkt')
nltk.download('stopwords')

# Function to read PDF files

def read_pdf(file_path: str) -> str:
    with open(file_path, 'rb') as f:
        pdf_reader = PyPDF2.PdfFileReader(f)
        text = ''
        for page in range(pdf_reader.getNumPages()):
            page_obj = pdf_reader.getPage(page)
            text += page_obj.extractText()
        return text


# Function to summarize text

def summarize(text: str) -> str:
    # Tokenize the text
    tokens = word_tokenize(text)
    # Remove stop words
    stop_words = set(stopwords.words('english'))
    tokens = [token for token in tokens if token.lower() not in stop_words]
    # Remove punctuation
    tokens = [token for token in tokens if token not in string.punctuation]
    # Calculate word frequency
    freq = defaultdict(int)
    for token in tokens:
        freq[token] += 1
    # Calculate weighted frequency
    max_freq = max(freq.values())
    for token in freq.keys():
        freq[token] /= max_freq
    # Calculate sentence scores
    sentence_scores = defaultdict(int)
    for sentence in nltk.sent_tokenize(text):
        for token in nltk.word_tokenize(sentence.lower()):
            if token in freq:
                sentence_scores[sentence] += freq[token]
    # Get top 3 sentences
    summary_sentences = nlargest(3, sentence_scores, key=sentence_scores.get)
    # Combine summary sentences
    summary = ' '.join(summary_sentences)
    return summary


# Function to get PDF file information

def get_pdf_info(file_path: str) -> dict:
    with open(file_path, 'r') as f:
        pdf_reader = PyPDF2.PdfFileReader(f)
        info = pdf_reader.getDocumentInfo()
        return info


# Function to print PDF file information

def print_pdf_info(pdf_file: str, info: dict, summary: str) -> None:
    logging.info(f'File Name: {pdf_file}')
    logging.info(f"Date: {info.get('/CreationDate', 'N/A')}")
    logging.info(f"Title: {info.get('/Title', 'N/A')}")
    logging.info(f"Author: {info.get('/Author', 'N/A')}")
    logging.info(f"Subject: {info.get('/Subject', 'N/A')}")
    logging.info(f"Keywords: {info.get('/Keywords', 'N/A')}")
    logging.info(f"Summary: {summary}")
    logging.info('-' * 50)


# Main function

def process_pdf_files(folder_path: str) -> None:
    for file in os.listdir(folder_path):
        if file.endswith('.pdf'):
            file_path = os.path.join(folder_path, file)
            text = read_pdf(file_path)
            summary = summarize(text)
            info = get_pdf_info(file_path)
            print_pdf_info(file, info, summary)

from flask import Flask, request, jsonify, render_template_string
import os

app = Flask(__name__)

@app.route('/search', methods=['POST'])
def search():
    data = request.get_json()
    searchTerm = data['searchTerm']

    # Recherchez les fichiers PDF correspondants dans le dossier spécifié
    folder_path = 'Patients/DMP Jean DUPONT'
    matching_files = []
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith('.pdf'):
                file_path = os.path.join(root, file)
                text = read_pdf(file_path)
                if searchTerm in text.lower():
                    summary = summarize(text)
                    matching_files.append({
                        'file_name': file,
                        'summary': summary
                    })

    # Générez le HTML pour afficher les résumés correspondants dans le frontend
    html = ''
    for file_info in matching_files:
        file_name = file_info['file_name']
        summary = file_info['summary']
        html += f'<div><b>{file_name}</b>: {summary}</div>'

    response = {
        'html': html
    }

    return jsonify(response)

if __name__ == '__main__':
    app.run()


# Example usage

folder_path = 'Patients/DMP Jean DUPONT'
process_pdf_files(folder_path)
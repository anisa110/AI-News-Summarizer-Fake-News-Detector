from flask import Flask, render_template, request
from scraper import scrape_article
from summarizer import summarize_text
from detector import detect_fake_news

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    summary, prediction = None, None
    if request.method == 'POST':
        url = request.form['url']
        title, text = scrape_article(url)
        summary = summarize_text(text)
        prediction = detect_fake_news(text)
    return render_template('index.html', summary=summary, prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)

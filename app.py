from flask import Flask, request, jsonify
from news_extract import get_content_string
from news_scrape import summarize_article
from news_nlp import find_sentiment, classify_bias

app = Flask(__name__)

@app.route('/url', methods=['POST'])
def receive_url():
    data = request.get_json()
    url = data.get('url')
    if not url or not url.startswith("http"):
        return jsonify({'error': 'Invalid or missing URL'}), 400
    try:
        content = get_content_string(url)
        summary, meta = summarize_article(url)
        sentiment, polarity = find_sentiment(summary)
        bias, confidence, explanation = classify_bias(summary)
        return jsonify({
            'content': content,
            'summary': summary,
            'meta': meta,
            'sentiment': sentiment,
            'polarity': polarity,
            'bias': bias,
            'confidence': confidence,
            'explanation': explanation
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(port=5000)
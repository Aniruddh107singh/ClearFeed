from newspaper import Article
import nltk
nltk.download('punkt')

def summarize_article(url):
    if not url or not isinstance(url, str) or not url.startswith("http"):
        raise ValueError(f"Invalid URL provided to summarize_article: {url}")
    article = Article(url)
    article.download()
    article.parse()
    article.nlp()
    meta = {
        'authors': article.authors,
        'date': article.publish_date.strftime("%m/%d/%Y") if article.publish_date else "Unknown",
        'top_image': article.top_image,
        'images': list(article.images)
    }
    return article.summary, meta

from flask import Flask, render_template, request
from textblob import TextBlob
import joblib

app = Flask(__name__)

@app.route('/', methods=['GET','POST'])
def home():
    sentiment=None
    text=""
    if request.method=='POST':
        text=request.form.get('review')
        polarity=TextBlob(text).sentiment.polarity
        if polarity>0.2:
            sentiment="Positive"
        elif polarity<-0.2:
            sentiment="Negative"
        else:
            sentiment="Neutral"
    return render_template('index.html', sentiment=sentiment, text=text)

if __name__=='__main__':
    app.run(debug=True)

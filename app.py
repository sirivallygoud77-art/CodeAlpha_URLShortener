from flask import Flask, render_template, request, redirect
import random, string

app = Flask(__name__)

# storage: short_code -> original_url
urls = {}

def generate_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

@app.route('/', methods=['GET', 'POST'])
def home():
    short_url = None
    if request.method == 'POST':
        original_url = request.form.get('original_url')
        if original_url:
            if not original_url.startswith('http'):
                original_url = 'https://' + original_url
            code = generate_code()
            urls[code] = original_url
            short_url = request.host_url + code
    return render_template('index.html', short_url=short_url)

@app.route('/<short_code>')
def redirect_url(short_code):
    original_url = urls.get(short_code)
    if original_url:
        return redirect(original_url)
    return "URL not found!", 404

if __name__ == '__main__':
    app.run(debug=True)
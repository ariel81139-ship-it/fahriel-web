from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/tentang")
def tentang():
    return render_template("tentang.html")

@app.route('/persembahan-ibu')
def persembahan_ibu():
    return render_template('persembahan_ibu.html')

@app.route('/profil')
def profil():
    return render_template('profil.html')

@app.route('/publikasi')
def publikasi():
    return render_template('publikasi.html')

if __name__ == "__main__":
    app.run(debug=True)

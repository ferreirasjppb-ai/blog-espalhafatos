from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# Configuração do Banco de Dados
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'uma-chave-muito-segura'

db = SQLAlchemy(app)

# Modelo para as postagens
class Postagem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    conteudo = db.Column(db.Text, nullable=False)

# Cria o banco de dados se não existir
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    postagens = Postagem.query.all()
    return render_template('index.html', postagens=postagens)

@app.route('/diagnostico')
def diagnostico():
    return render_template('diagnostico.html')

@app.route('/escrever', methods=['GET', 'POST'])
def escrever():
    if request.method == 'POST':
        titulo = request.form.get('titulo')
        conteudo = request.form.get('conteudo')
        
        nova_postagem = Postagem(titulo=titulo, conteudo=conteudo)
        db.session.add(nova_postagem)
        db.session.commit()
        return redirect(url_for('home'))
    return render_template('escrever.html')

if __name__ == '__main__':
    app.run(debug=True)
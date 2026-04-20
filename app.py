from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os

# O comando abaixo garante que o Flask encontre as pastas templates e static
app = Flask(__name__, template_folder='templates', static_folder='static')

# Configuração do Banco de Dados (Caminho absoluto)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'blog.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modelo para as postagens (Comunidade e Irmã)
class Postagem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    conteudo = db.Column(db.Text, nullable=False)

# Cria o banco de dados automaticamente
with app.app_context():
    db.create_all()

# ROTA 1: Página Inicial (Onde as histórias aparecem)
@app.route('/')
def home():
    todas_postagens = Postagem.query.all()
    return render_template('index.html', postagens=todas_postagens)

# ROTA 2: Página de Diagnóstico
@app.route('/diagnostico')
def diagnostico():
    return render_template('diagnostico.html')

# ROTA 3: Página de Escrita (Onde sua irmã e leitores escrevem)
@app.route('/escrever', methods=['GET', 'POST'])
def escrever():
    if request.method == 'POST':
        titulo_recebido = request.form.get('titulo')
        conteudo_recebido = request.form.get('conteudo')
        
        if titulo_recebido and conteudo_recebido:
            nova_historia = Postagem(titulo=titulo_recebido, conteudo=conteudo_recebido)
            db.session.add(nova_historia)
            db.session.commit()
            return redirect(url_for('home'))
            
    return render_template('escrever.html')

if __name__ == '__main__':
    app.run(debug=True)
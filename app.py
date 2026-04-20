from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.secret_key = 'uma_chave_muito_segura_aqui' 

# Esta linha é vital para o servidor online encontrar o app
application = app 

basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'blog.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Postagem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    conteudo = db.Column(db.Text, nullable=False)
    autor = db.Column(db.String(50), default="Aurora e Sírius")

class Comentario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    mensagem = db.Column(db.Text, nullable=False)

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    todas_postagens = Postagem.query.order_by(Postagem.id.desc()).all()
    return render_template('index.html', posts=todas_postagens)

@app.route('/diagnostico')
def diagnostico():
    return render_template('diagnostico.html')

@app.route('/comentarios', methods=['GET', 'POST'])
def comentarios():
    if request.method == 'POST':
        nome_leitor = request.form.get('nome')
        msg_leitor = request.form.get('mensagem')
        if nome_leitor and msg_leitor:
            novo_coment = Comentario(nome=nome_leitor, mensagem=msg_leitor)
            db.session.add(novo_coment)
            db.session.commit()
            return redirect(url_for('comentarios'))
    todos_comentarios = Comentario.query.order_by(Comentario.id.desc()).all()
    return render_template('comentarios.html', comentarios=todos_comentarios)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuario = request.form.get('usuario')
        senha = request.form.get('senha')
        if usuario == 'admin' and senha == 'fatos2024': 
            session['logado'] = True
            return redirect(url_for('escrever'))
        else:
            return "Acesso negado."
    return render_template('login.html')

@app.route('/admin/escrever', methods=['GET', 'POST'])
def escrever():
    if not session.get('logado'):
        return redirect(url_for('login'))
    if request.method == 'POST':
        novo_titulo = request.form.get('titulo')
        novo_conteudo = request.form.get('conteudo')
        nova_post = Postagem(titulo=novo_titulo, conteudo=novo_conteudo)
        db.session.add(nova_post)
        db.session.commit()
        return redirect(url_for('home'))
    return render_template('escrever.html')

@app.route('/admin/limpar')
def limpar_banco():
    if not session.get('logado'):
        return redirect(url_for('login'))
    Postagem.query.delete()
    db.session.commit()
    return "Banco de dados limpo! <a href='/'>Voltar para Home</a>"

@app.route('/logout')
def logout():
    session.pop('logado', None)
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
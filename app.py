from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SECRET_KEY'] = 'chave_secreta_espalhafatos'
db = SQLAlchemy(app)

# Modelo do Banco de Dados
class Postagem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    conteudo = db.Column(db.Text, nullable=False)

# Criar o banco de dados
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

@app.route('/limpar_banco')
def limpar_banco():
    Postagem.query.delete()
    db.session.commit()
    return "Banco de dados limpo! <a href='/'>Voltar</a>"

if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError
from datetime import datetime
import os

app = Flask(__name__)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SECRET_KEY'] = '2510a91af9c3c7de25c357374dc5fa6e43a766e51937ca4d6bfcf70d9e2adfce'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'app.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Tarefa(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(200), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Tarefa {self.descricao}>'

def criar_tabelas_se_nao_existirem():
    with app.app_context():
        db.create_all()

criar_tabelas_se_nao_existirem()

@app.route('/', methods=['GET','POST'])
def index():
    if request.method == 'POST':
        descricao = request.form.get('descricao','').strip()
        if not descricao:
            flash('Descrição é obrigatória.', 'warning')
        else:
            tarefa = Tarefa(descricao=descricao)
            try:
                db.session.add(tarefa)
                db.session.commit()
                flash('Tarefa adicionada com sucesso.', 'success')
            except IntegrityError:
                db.session.rollback()
                flash('Já existe uma tarefa com essa descrição.', 'danger')
        return redirect(url_for('index'))

    tarefas = Tarefa.query.order_by(Tarefa.created_at.desc()).all()
    return render_template('index.html', tarefas=tarefas)

@app.route('/delete/<int:tarefa_id>', methods=['POST'])
def delete(tarefa_id):
    tarefa = Tarefa.query.get_or_404(tarefa_id)
    db.session.delete(tarefa)
    db.session.commit()
    flash('Tarefa excluída.', 'success')
    return redirect(url_for('index'))

@app.route('/edit/<int:tarefa_id>', methods=['GET','POST'])
def edit(tarefa_id):
    tarefa = Tarefa.query.get_or_404(tarefa_id)
    if request.method == 'POST':
        descricao = request.form.get('descricao','').strip()
        if not descricao:
            flash('Descrição é obrigatória.', 'warning')
            return redirect(url_for('edit', tarefa_id=tarefa_id))
        tarefa.descricao = descricao
        try:
            db.session.commit()
            flash('Tarefa atualizada com sucesso.', 'success')
        except IntegrityError:
            db.session.rollback()
            flash('Já existe outra tarefa com essa descrição.', 'danger')
            return redirect(url_for('edit', tarefa_id=tarefa_id))
        return redirect(url_for('index'))
    return render_template('edit.html', tarefa=tarefa)

if __name__ == '__main__':
    app.run(debug=True)
# Lista de Tarefas (Flask + SQLAlchemy)

Projeto de exemplo: CRUD simples de tarefas usando Flask e SQLAlchemy (SQLite).

## Como rodar localmente

1. Crie e ative um ambiente virtual (recomendado):
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # macOS / Linux
   .venv\Scripts\activate    # Windows (PowerShell)
   ```

2. Instale dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Rode a aplicação:
   ```bash
   python app.py
   ```
   A aplicação ficará disponível em `http://127.0.0.1:5000/`.

## Estrutura
- `app.py` - aplicação Flask + model `Tarefa`
- `templates/` - templates Jinja2 (`base.html`, `index.html`, `edit.html`)
- `requirements.txt` - dependências

## Observações
- A coluna `descricao` é `UNIQUE` e `NOT NULL`. O projeto trata `IntegrityError` para evitar duplicatas.
- Troque `SECRET_KEY` no `app.py` antes de colocar em produção.
- Se quiser transformar isso em um repositório público, inicialize git e faça push:
  ```bash
  git init
  git add .
  git commit -m "CRUD Tarefas inicial"
  git branch -M main
  git remote add origin https://github.com/<seu-usuario>/<seu-repo>.git
  git push -u origin main
  ```# py-tasks

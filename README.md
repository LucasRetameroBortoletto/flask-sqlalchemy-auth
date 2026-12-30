# Flask + PostgreSQL Auth

Sistema simples de cadastro, login e controle de sessão desenvolvido com **Flask**, **SQLAlchemy Core** e **PostgreSQL**. Projeto criado como primeiro contato com o ecossistema Flask e autenticação baseada em sessões.

## Funcionalidades

- **Cadastro de usuários (`/cadastrar`):** validação de formato de e-mail, tamanho mínimo de senha (5 caracteres) e bloqueio de e-mails duplicados.
- **Senhas com hash:** armazenamento seguro utilizando `werkzeug.security` (`generate_password_hash` e `check_password_hash`).
- **Autenticação e sessão (`/login` e `/logout`):** gerenciamento de login via `flask.session` com mensagens de feedback (`flash`).
- **Rota protegida (`/user`):** acessível apenas para usuários autenticados, redirecionando visitantes para o login.
- **Criação automática de tabela:** a tabela `users` é criada automaticamente no PostgreSQL ao iniciar a aplicação via SQLAlchemy (`metadata.create_all`).

## Tecnologias utilizadas

- **Python 3**
- **Flask**
- **SQLAlchemy** (Core)
- **PostgreSQL** (`psycopg2-binary`)
- **python-dotenv**
- **HTML / CSS** (templates Jinja2)

## Estrutura do projeto

```text
├── static/
├── templates/
│   ├── cadastro.html
│   ├── login.html
│   ├── template.html
│   └── user.html
├── .env.example
├── .gitignore
├── app.py
└── requirements.txt
```

## Como executar localmente

### Pré-requisitos

- Python 3.10+
- PostgreSQL instalado e em execução

### Passo a passo

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/LucasRetameroBortoletto/flask-postgres-auth.git
   cd flask-postgres-auth
   ```

2. **Crie e ative o ambiente virtual:**
   ```bash
   python3 -m venv env
   source env/bin/activate
   ```
   *(No Windows: `env\Scripts\activate`)*

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure o banco de dados e as variáveis de ambiente:**
   - Crie um banco de dados vazio no PostgreSQL.
   - Copie o arquivo `.env.example` para `.env` e preencha com suas credenciais:
   ```bash
   cp .env.example .env
   ```
   ```env
   SECRET_KEY=sua-chave-secreta
   DB_USER=postgres
   DB_PASSWORD=sua-senha
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=nome-do-banco
   ```

5. **Execute a aplicação:**
   ```bash
   python app.py
   ```

6. **Acesse no navegador:**
   - Cadastro: `[http://127.0.0.1:5000/cadastrar](http://127.0.0.1:5000/cadastrar)`
   - Login: `[http://127.0.0.1:5000/login](http://127.0.0.1:5000/login)`
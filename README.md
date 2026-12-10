# Workout API

API de estudo do desafio da DIO para cadastro, paginação, alteração e exclusão de atletas. Python 3.11+, FastAPI e SQLite.

## Executar com dados fictícios

```bash
python -m venv .venv
python -m pip install -r requirements.txt
WORKOUT_DB_PATH=treino-local.sqlite3 python -m uvicorn main:app --host 127.0.0.1
```

Ative o ambiente virtual antes da instalação. No PowerShell, defina `$env:WORKOUT_DB_PATH = 'treino-local.sqlite3'` em um comando separado e então rode o Uvicorn. Abra [Swagger UI](http://127.0.0.1:8000/docs).

Use um arquivo novo, mantenha-o fora do versionamento e use somente registros fictícios. Sem a variável, o padrão antigo `database.db` é preservado para compatibilidade. A API não tem autenticação para múltiplos usuários: não exponha estas rotas à internet nem use documentos pessoais reais.

## Contrato da API

Criação e edição ainda recebem o campo de documento, mas criação, listagem e edição não o devolvem. Um cadastro duplicado agora recebe HTTP 409 sem repetir o valor informado. Ajuste qualquer cliente que dependia do campo nas respostas ou do status 303.

## Testes

```bash
python -m pip install httpx
python -m unittest discover -s tests -v
```

O teste usa um arquivo SQLite temporário e valores fictícios.

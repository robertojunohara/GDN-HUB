# Backend (Flask + SQLite)

## Como rodar

1) (Opcional) criar e ativar venv

```bat
python -m venv .venv
.venv\Scripts\activate
```

2) Instalar dependências

```bat
pip install -r requirements.txt
```

3) Subir o servidor Flask

```bat
python app.py
```

O backend sobe em: `http://127.0.0.1:5000`

Ao acessar esse endereço, o Flask serve a página `index.html` da raiz do projeto.

## Endpoint

### POST /submit

Body JSON:
```json
{ "nome": "Joao", "sobrenome": "Silva" }
```

Regras:
- `nome` e `sobrenome` devem ter pelo menos 3 caracteres (após `trim`)

Resposta OK:
```json
{ "ok": true, "id": 1 }
```

## Banco de dados

- Arquivo SQLite criado automaticamente em: `backend/gdn_hub.db`
- Tabela: `pessoas` (id, nome, sobrenome, created_at)

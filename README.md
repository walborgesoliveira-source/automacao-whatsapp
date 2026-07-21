# Automação do WhatsApp

Base do aplicativo que autoriza contatos, recebe eventos de webhook com deduplicação e registra a decisão antes de qualquer processamento automático.

## Estado atual

Implementada a base da Etapa 1:

- API FastAPI;
- PostgreSQL 16 isolado em rede Docker;
- autenticação do webhook por segredo;
- normalização e autorização de telefone;
- bloqueio seguro de números desconhecidos;
- deduplicação por provedor e identificador do evento;
- logs estruturados e endpoints de healthcheck.

O projeto ainda não envia mensagens, não chama IA, não altera o n8n e não consulta outros projetos.

## Iniciar

```bash
cp .env.example .env
# Defina senhas fortes no .env
docker compose up -d --build
docker compose ps
curl http://127.0.0.1:8098/health/ready
```

Nesta VPS já existe um `.env` local, ignorado pelo Git, criado para a implantação inicial.

## Endpoints

- `GET /health/live`: processo ativo;
- `GET /health/ready`: aplicação e banco prontos;
- `GET /api/v1/authorization/{phone}`: decisão de autorização;
- `POST /api/v1/webhooks/inbound`: entrada autenticada e deduplicada.

O webhook exige o cabeçalho `X-Webhook-Secret`. Um número desconhecido é registrado com a ação `human_only_no_automatic_reply` e não segue para processamento automático.

## Desenvolvimento

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/pytest
.venv/bin/ruff check app tests
```

## Próximas etapas

1. adicionar migrações Alembic e completar as tabelas de projetos/permissões/conversas;
2. criar endpoints administrativos autenticados para cadastrar clientes;
3. exportar e versionar workflows separados do n8n;
4. implementar o conector piloto do Massoterapia RJ após autorização específica;
5. incluir o projeto no backup e monitoramento antes de produção.


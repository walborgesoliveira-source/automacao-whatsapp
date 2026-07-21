# Automação de Atendimento no Telegram

Base do aplicativo que recebe atualizações de um bot Telegram, autoriza usuários cadastrados e registra cada decisão antes de qualquer processamento automático.

## Decisão de arquitetura

Em 21/07/2026, o canal do piloto foi alterado de WhatsApp para Telegram. O código ativo passa a usar a API oficial de bots do Telegram. O documento original do WhatsApp foi preservado como histórico; nenhuma integração WhatsApp está ativa.

## Estado atual

- API FastAPI e PostgreSQL 16 em Docker;
- webhook Telegram protegido por `secret_token`;
- autorização por `telegram_user_id`;
- desconhecidos sem resposta automática;
- deduplicação por `update_id`;
- logs estruturados e healthchecks.

Ainda não foram configurados token real, webhook público, envio de mensagens, n8n ou conectores de outros projetos.

## Configuração local

O `.env`, ignorado pelo Git, deve conter:

```dotenv
AUTOMACAO_TELEGRAM_BOT_TOKEN=token-exclusivo-cadastrado-localmente
AUTOMACAO_TELEGRAM_BOT_USERNAME=nome_exclusivo_do_bot
AUTOMACAO_TELEGRAM_WEBHOOK_SECRET=segredo-exclusivo-longo-e-aleatorio
```

Nunca envie o token por chat nem o grave no repositório.

O bot e a credencial devem ser criados exclusivamente para este projeto. Bots, tokens, webhooks e workflows Telegram existentes na VPS não podem ser reutilizados.

## Endpoints

- `GET /health/live`;
- `GET /health/ready`;
- `GET /api/v1/telegram/authorization/{telegram_user_id}`;
- `POST /api/v1/telegram/webhook`.

O webhook valida o cabeçalho `X-Telegram-Bot-Api-Secret-Token`, enviado pelo Telegram quando o webhook é cadastrado com `secret_token`.

## Próximos passos

1. criar o bot no `@BotFather` e cadastrar o token somente no `.env` da VPS;
2. definir o domínio HTTPS do webhook;
3. cadastrar o webhook oficial do Telegram;
4. criar cadastro administrativo dos usuários autorizados;
5. integrar workflows separados no n8n após backup;
6. implementar o conector piloto e o atendimento humano.

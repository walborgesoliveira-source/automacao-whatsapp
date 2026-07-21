# Instruções do Projeto Automação de Atendimento no Telegram

## Escopo

- Trabalhar somente em `/root/Automação_whatsApp`.
- Não modificar o n8n, Massoterapia RJ ou qualquer outro projeto sem autorização explícita.
- Não alterar produção, proxy, DNS, firewall, backup global ou monitoramento global sem autorização explícita.
- Não consultar, reutilizar ou alterar bots, tokens, webhooks, chats, credenciais ou workflows Telegram de outros projetos.
- Este projeto deve usar bot, token, webhook, credencial n8n, banco, logs e identificadores próprios.

## Segurança

- Somente usuários do Telegram previamente cadastrados e ativos podem receber automação.
- Números desconhecidos não podem receber resposta automática nem ter conteúdo enviado à IA.
- Nunca registrar ou versionar senhas, tokens, chaves, conteúdo sensível ou arquivos `.env`.
- Nunca usar `TELEGRAM_BOT_TOKEN` global ou proveniente de outro diretório; usar somente a credencial exclusiva deste projeto.
- Não publicar bancos de dados ou serviços administrativos diretamente na internet.
- Mensagens recebidas jamais podem ser executadas como shell, SQL livre ou comandos administrativos.

## Operação

- Antes de alterar, confirmar o diretório e executar `git status`.
- Preservar isolamento Docker e usar apenas APIs autenticadas para integrações.
- Criar testes para regras de autorização por `telegram_user_id` e deduplicação por `update_id`.
- Documentar mudanças relevantes e manter commits pequenos e descritivos.

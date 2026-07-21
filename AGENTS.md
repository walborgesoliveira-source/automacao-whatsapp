# Instruções do Projeto Automação do WhatsApp

## Escopo

- Trabalhar somente em `/root/Automação_whatsApp`.
- Não modificar o n8n, Massoterapia RJ ou qualquer outro projeto sem autorização explícita.
- Não alterar produção, proxy, DNS, firewall, backup global ou monitoramento global sem autorização explícita.

## Segurança

- Somente telefones previamente cadastrados e ativos podem receber automação.
- Números desconhecidos não podem receber resposta automática nem ter conteúdo enviado à IA.
- Nunca registrar ou versionar senhas, tokens, chaves, conteúdo sensível ou arquivos `.env`.
- Não publicar bancos de dados ou serviços administrativos diretamente na internet.
- Mensagens recebidas jamais podem ser executadas como shell, SQL livre ou comandos administrativos.

## Operação

- Antes de alterar, confirmar o diretório e executar `git status`.
- Preservar isolamento Docker e usar apenas APIs autenticadas para integrações.
- Criar testes para regras de autorização, normalização e deduplicação.
- Documentar mudanças relevantes e manter commits pequenos e descritivos.


# Decisão: adoção do Telegram

**Data:** 21/07/2026

O piloto utilizará um bot Telegram em vez da WhatsApp Cloud API. A decisão evita a aquisição ou migração imediata de um número telefônico e permite validar autorização, deduplicação, histórico, orquestração e atendimento humano.

Os nomes atuais da pasta, repositório, containers e volume foram preservados temporariamente para evitar uma migração destrutiva da infraestrutura já criada. Eles poderão ser renomeados em uma etapa controlada.

Regras mantidas:

- somente usuários previamente autorizados recebem automação;
- desconhecidos não recebem resposta automática e não são enviados à IA;
- integrações usam APIs autenticadas;
- mensagens nunca se transformam em comandos livres;
- segredos permanecem fora do Git;
- n8n e demais projetos não são modificados sem backup e autorização.

## Isolamento obrigatório

O projeto terá bot próprio criado no BotFather, token próprio, segredo de webhook próprio, URL de webhook própria e credencial n8n própria. Nenhum recurso Telegram já usado por outro projeto da VPS será consultado, compartilhado ou alterado.

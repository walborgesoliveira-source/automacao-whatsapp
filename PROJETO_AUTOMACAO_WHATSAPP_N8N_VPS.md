# PROJETO — AUTOMAÇÃO DO WHATSAPP BUSINESS

## Documento de arquitetura, implantação e integração com a VPS

**Projeto:** Automação do WhatsApp  
**Objetivo:** integrar mensagens autorizadas do WhatsApp Business aos projetos hospedados na VPS, utilizando o n8n para filtrar, classificar, direcionar e controlar as automações.

---

## 1. Objetivo geral

Desenvolver um aplicativo responsável por integrar as mensagens recebidas pelo WhatsApp Business com os sistemas, bancos de dados e projetos hospedados na VPS.

O sistema deverá identificar o cliente pelo número de telefone, interpretar a mensagem recebida, classificar a solicitação, consultar o projeto correspondente e responder automaticamente com informações personalizadas.

A automação somente deverá atender contatos previamente cadastrados e autorizados.

Caso o número de telefone não esteja cadastrado, o sistema não deverá enviar respostas automáticas. A conversa permanecerá disponível para atendimento humano.

---

## 2. Componentes principais

A solução será formada pelos seguintes componentes:

1. WhatsApp Business e provedor oficial de integração;
2. webhook de entrada;
3. n8n como orquestrador central;
4. aplicativo próprio da Automação do WhatsApp;
5. banco de dados próprio;
6. serviço de inteligência artificial;
7. conectores para os projetos da VPS;
8. painel administrativo;
9. módulo de atendimento humano;
10. sistema de logs, auditoria, backup e monitoramento.

---

## 3. Papel do n8n no projeto

O n8n será utilizado como camada de orquestração das automações.

Ele será responsável por receber os eventos do WhatsApp, aplicar filtros iniciais e direcionar cada solicitação para o fluxo correto.

O n8n não deverá substituir o aplicativo principal nem concentrar regras críticas de segurança. As regras permanentes de clientes, permissões, projetos, histórico e controle de acesso deverão permanecer no banco de dados e na API do projeto.

### 3.1 Responsabilidades do n8n

O n8n poderá:

- receber webhooks do provedor do WhatsApp;
- validar a estrutura inicial da mensagem;
- normalizar o número de telefone;
- consultar a API do projeto para verificar se o número está autorizado;
- interromper o fluxo de números não cadastrados;
- classificar o tipo básico da mensagem;
- encaminhar mensagens para o serviço de inteligência artificial;
- direcionar a solicitação ao conector correto;
- aguardar a resposta da API;
- enviar a resposta pelo WhatsApp;
- registrar falhas de integração;
- disparar alertas administrativos;
- controlar tentativas, filas e reprocessamentos;
- encaminhar conversas para atendimento humano.

### 3.2 O que não deverá ficar somente no n8n

Não deverão depender exclusivamente dos workflows do n8n:

- cadastro oficial de clientes;
- permissões de acesso;
- regras de segurança;
- vínculo entre clientes e projetos;
- armazenamento do histórico;
- execução de ações críticas;
- controle de dados sensíveis;
- regras de negócio complexas;
- decisões financeiras;
- comandos diretos na VPS.

Essas funções deverão ser mantidas na aplicação e no banco de dados do projeto.

---

## 4. Fluxo geral da automação

```text
Cliente envia mensagem
        |
        v
WhatsApp Business
        |
        v
Webhook do provedor
        |
        v
n8n recebe o evento
        |
        v
Validação técnica da mensagem
        |
        v
Normalização do telefone
        |
        v
Consulta à API de autorização
        |
        +------------------------------+
        |                              |
Número não autorizado           Número autorizado
        |                              |
Não responder                   Carregar perfil
Registrar entrada                      |
Atendimento humano                     v
                               Classificar mensagem
                                       |
                                       v
                              Processar com IA
                                       |
                                       v
                            Identificar projeto
                                       |
                                       v
                         Executar conector autorizado
                                       |
                                       v
                           Gerar resposta personalizada
                                       |
                                       v
                             Validar resposta final
                                       |
                                       v
                         Enviar resposta pelo WhatsApp
                                       |
                                       v
                         Registrar conversa e resultado
```

---

## 5. Regra obrigatória de autorização

A primeira decisão funcional do fluxo deverá ser a validação do número de telefone.

### 5.1 Número cadastrado e ativo

Quando o número estiver cadastrado e com atendimento automático autorizado, o sistema poderá:

- identificar o cliente;
- consultar seus projetos;
- interpretar a mensagem;
- solicitar informações adicionais;
- consultar sistemas autorizados;
- gerar respostas personalizadas;
- registrar o atendimento.

### 5.2 Número não cadastrado

Quando o número não estiver cadastrado, o sistema deverá:

- não enviar resposta automática;
- não consultar projetos da VPS;
- não enviar dados internos;
- não criar cadastro automaticamente;
- não enviar a mensagem para a IA, salvo fluxo administrativo específico;
- manter o atendimento disponível para uma pessoa;
- registrar o contato como não autorizado, quando configurado.

### 5.3 Número suspenso, bloqueado ou humano

O sistema deverá interromper a automação quando o cadastro estiver com um dos seguintes status:

- inativo;
- suspenso;
- bloqueado;
- atendimento exclusivamente humano;
- automação pausada.

---

## 6. Tratamento das mensagens

As mensagens autorizadas passarão pelas seguintes etapas:

1. validação do evento;
2. deduplicação da mensagem;
3. identificação do cliente;
4. carregamento das permissões;
5. normalização do conteúdo;
6. classificação da intenção;
7. identificação do projeto;
8. extração de dados válidos;
9. consulta ao conector;
10. geração da resposta;
11. verificação de segurança;
12. envio;
13. registro do resultado.

### 6.1 Tratamento com inteligência artificial

A IA poderá:

- corrigir erros de português;
- corrigir erros de digitação;
- remover repetições;
- organizar frases;
- identificar o assunto;
- identificar a intenção;
- extrair nomes, datas, horários, valores e protocolos;
- separar conteúdo útil de palavras sem valor operacional;
- produzir uma versão estruturada da solicitação;
- gerar uma resposta adequada ao perfil do cliente.

A mensagem original deverá ser preservada no histórico.

A IA não poderá alterar o sentido da solicitação nem inventar informações ausentes.

---

## 7. Tratamento por cliente

Cada número poderá possuir uma configuração individual contendo:

- nome;
- telefone normalizado;
- tipo de cliente;
- status;
- projetos autorizados;
- nível de acesso;
- tom das respostas;
- idioma;
- horário de atendimento;
- tipos de ação permitidos;
- necessidade de confirmação;
- regras de encaminhamento humano;
- limite de automações;
- observações administrativas.

Cada cliente deverá receber respostas somente com base nos projetos e dados para os quais possui autorização.

---

## 8. Integração com os projetos da VPS

A VPS já possui diversos projetos que poderão ser consultados pela Automação do WhatsApp.

As integrações deverão ser feitas por APIs ou conectores controlados, evitando acesso direto e irrestrito aos bancos de dados.

### 8.1 Projetos inicialmente disponíveis

| Projeto | Possível uso na automação |
|---|---|
| Massoterapia RJ | agenda, profissionais, horários e técnicas |
| Painel Massoterapia RJ | disponibilidade e gestão dos atendimentos |
| Portal do Cliente | andamento de projetos e serviços do cliente |
| Core PS | chamados, tarefas e acompanhamento operacional |
| Sistema de Chamados | consulta e atualização de solicitações autorizadas |
| Diário de Bordo | consulta e criação controlada de registros |
| FluxoPro | consulta de fluxos e atividades |
| IA Guru | informações institucionais e serviços |
| Loja IA Guru | consultas comerciais autorizadas |
| Magic Music | informações do projeto, quando aplicável |

### 8.2 Regra dos conectores

Cada conector deverá declarar:

- nome do projeto;
- URL interna;
- método de autenticação;
- endpoints permitidos;
- operações disponíveis;
- tipos de clientes autorizados;
- tempo máximo de resposta;
- tratamento de indisponibilidade;
- formato de entrada;
- formato de saída;
- logs obrigatórios.

---

## 9. Infraestrutura disponível na VPS

O inventário da VPS informa a seguinte capacidade:

| Recurso | Situação |
|---|---:|
| CPU | 6 vCPUs AMD EPYC |
| Memória RAM | 11 GiB |
| Memória disponível no levantamento | aproximadamente 7,4 GiB |
| Swap | 2 GiB |
| Disco principal | 193 GiB |
| Espaço livre no levantamento | aproximadamente 127 GiB |
| Sistema operacional | Ubuntu 24.04.4 LTS |
| Docker Engine | 29.1.3 |
| Docker Compose | 5.1.3 |
| Python | 3.12.3 |
| Node.js | 22.22.2 |
| PostgreSQL | disponível em vários projetos |
| Proxy reverso | Nginx Proxy Manager |
| Firewall | UFW ativo |
| Proteção SSH | Fail2Ban ativo |
| Backup | diário, local e remoto |
| Monitoramento | diário e emergencial a cada 5 minutos |

A infraestrutura atual possui capacidade para receber o projeto, desde que a implantação preserve o isolamento e seja acompanhada por monitoramento de CPU, memória, disco, banco de dados e filas.

---

## 10. n8n existente na VPS

Já existe uma instalação do n8n em execução na VPS:

- container da aplicação: `n8n_app`;
- container do banco: `n8n_db`;
- acesso local: `127.0.0.1:5678`;
- banco de dados: PostgreSQL;
- projeto Compose: `/root/n8n-docker/docker-compose.yml`.

Essa instalação poderá ser utilizada para o Projeto Automação do WhatsApp, desde que sejam adotadas regras de separação lógica.

### 10.1 Organização recomendada no n8n

Criar uma pasta ou padrão próprio de workflows:

```text
WHATSAPP/
├── 00_RECEBER_WEBHOOK
├── 01_VALIDAR_EVENTO
├── 02_VALIDAR_CLIENTE
├── 03_PROCESSAR_TEXTO
├── 04_CLASSIFICAR_INTENCAO
├── 05_ROTEAR_PROJETO
├── 06_CONSULTAR_MASSOTERAPIA
├── 07_CONSULTAR_PORTAL_CLIENTE
├── 08_CONSULTAR_COREPS
├── 09_GERAR_RESPOSTA
├── 10_ENVIAR_WHATSAPP
├── 11_ATENDIMENTO_HUMANO
├── 12_TRATAR_ERROS
└── 13_REGISTRAR_AUDITORIA
```

### 10.2 Credenciais no n8n

As credenciais deverão ser cadastradas no gerenciador seguro do n8n.

Não deverão ser gravadas diretamente nos nós:

- tokens do WhatsApp;
- chaves da IA;
- senhas de banco;
- tokens das APIs internas;
- chaves administrativas;
- segredos de webhook.

### 10.3 Workflows separados

Não deverá ser criado um único workflow gigante.

O fluxo principal deverá chamar subworkflows especializados, permitindo:

- manutenção mais simples;
- testes independentes;
- rastreamento de erros;
- reutilização;
- versionamento;
- inclusão de novos projetos sem afetar os anteriores.

---

## 11. Arquitetura de implantação na VPS

A aplicação principal deverá possuir ambiente próprio.

### 11.1 Estrutura recomendada

```text
/root/automacao-whatsapp/
├── app/
├── api/
├── connectors/
├── database/
├── docker/
├── docs/
├── logs/
├── scripts/
├── tests/
├── .env
├── .env.example
├── AGENTS.md
├── docker-compose.yml
├── README.md
└── requirements.txt
```

### 11.2 Containers sugeridos

```text
automacao_whatsapp_api
automacao_whatsapp_db
automacao_whatsapp_worker
automacao_whatsapp_redis
```

O Redis será opcional no MVP, mas recomendado para:

- filas;
- controle de mensagens duplicadas;
- bloqueios temporários;
- sessões;
- retentativas;
- processamento assíncrono.

### 11.3 Rede Docker

Criar uma rede própria:

```text
automacao_whatsapp_network
```

Somente os serviços que necessitarem comunicação deverão entrar nessa rede.

O acesso ao n8n deverá ser feito por rede Docker controlada ou endpoint interno autenticado.

### 11.4 Publicação

A API deverá ser publicada pelo Nginx Proxy Manager em HTTPS.

Sugestão de subdomínio:

```text
whatsapp.iaguru.com.br
```

Endpoints administrativos e internos deverão possuir autenticação e limitação de acesso.

---

## 12. Banco de dados do projeto

O projeto deverá possuir banco PostgreSQL próprio.

### 12.1 Tabelas principais

- `clientes`;
- `telefones`;
- `projetos`;
- `cliente_projetos`;
- `permissoes`;
- `conversas`;
- `mensagens`;
- `intencoes`;
- `respostas`;
- `regras_atendimento`;
- `conectores`;
- `logs_integracao`;
- `eventos_webhook`;
- `atendimentos_humanos`;
- `configuracoes`.

### 12.2 Campos importantes para mensagens

A tabela de mensagens deverá armazenar:

- identificador do provedor;
- telefone;
- cliente;
- direção;
- tipo;
- conteúdo original;
- conteúdo corrigido;
- dados extraídos;
- intenção;
- confiança da IA;
- projeto selecionado;
- status;
- data e hora;
- workflow responsável;
- resposta relacionada;
- erro, quando houver.

---

## 13. Fluxos iniciais no n8n

### Workflow 00 — Receber webhook

Responsável por:

- receber o evento;
- validar método e cabeçalhos;
- identificar o provedor;
- salvar o identificador da mensagem;
- chamar o workflow de validação.

### Workflow 01 — Validar evento

Responsável por:

- rejeitar eventos inválidos;
- ignorar status de entrega que não sejam mensagens;
- impedir mensagens duplicadas;
- separar texto, áudio, imagem e documento;
- registrar o evento.

### Workflow 02 — Validar cliente

Responsável por:

- normalizar o telefone;
- consultar a API de clientes;
- verificar status;
- verificar autorização;
- interromper números desconhecidos;
- encaminhar números autorizados.

### Workflow 03 — Processar texto

Responsável por:

- limpar caracteres;
- preservar o original;
- corrigir o português;
- extrair dados;
- retornar JSON estruturado.

### Workflow 04 — Classificar intenção

Responsável por identificar categorias como:

- agenda;
- disponibilidade;
- suporte;
- chamado;
- situação de projeto;
- atualização;
- confirmação;
- cancelamento;
- atendimento humano;
- mensagem não reconhecida.

### Workflow 05 — Rotear projeto

Responsável por:

- conferir os projetos autorizados;
- selecionar o conector;
- impedir acesso não permitido;
- chamar o subworkflow adequado.

### Workflow 09 — Gerar resposta

Responsável por:

- receber dados do conector;
- aplicar tom do cliente;
- gerar texto objetivo;
- retirar dados internos;
- validar a resposta.

### Workflow 10 — Enviar WhatsApp

Responsável por:

- enviar a mensagem;
- registrar o identificador de saída;
- acompanhar sucesso ou falha;
- evitar reenvio duplicado.

### Workflow 11 — Atendimento humano

Responsável por:

- pausar a automação;
- marcar a conversa;
- notificar o responsável;
- impedir respostas automáticas até a liberação.

### Workflow 12 — Tratar erros

Responsável por:

- registrar falhas;
- aplicar retentativas;
- impedir loops;
- alertar o administrador;
- direcionar para atendimento humano.

---

## 14. Projeto piloto recomendado

O primeiro conector deverá ser o Massoterapia RJ.

### 14.1 Consultas do piloto

- agenda da semana;
- profissionais disponíveis;
- horários de atendimento;
- técnicas oferecidas;
- dias e horários de funcionamento;
- disponibilidade para determinado dia;
- confirmação de dados;
- encaminhamento para atendimento humano.

### 14.2 Motivo da escolha

O Massoterapia RJ possui:

- informações estruturadas;
- regras de agenda;
- profissionais definidos;
- painel próprio;
- fluxo de atendimento fácil de validar;
- menor risco operacional para o primeiro teste.

---

## 15. Segurança

### 15.1 Controles obrigatórios

- integração oficial ou autorizada com o WhatsApp;
- assinatura e validação dos webhooks;
- lista de números autorizados;
- autenticação entre n8n e API;
- tokens em variáveis de ambiente ou cofre de credenciais;
- limitação de requisições;
- controle de mensagens duplicadas;
- trilha de auditoria;
- isolamento Docker;
- HTTPS;
- logs sem exposição de segredos;
- permissões por cliente;
- permissões por projeto;
- bloqueio de comandos diretos;
- validação das saídas da IA;
- conformidade com a LGPD.

### 15.2 Prompt injection e comandos perigosos

Nenhum texto recebido pelo WhatsApp poderá:

- virar comando de terminal;
- modificar containers;
- alterar arquivos da VPS;
- executar SQL livre;
- acessar outros projetos;
- alterar credenciais;
- ignorar regras de autorização.

Toda operação deverá utilizar funções previamente programadas e autorizadas.

---

## 16. Backup

A VPS já possui backup diário local e remoto.

O novo projeto deverá ser incluído explicitamente no script de backup.

Deverão ser incluídos:

- dump do PostgreSQL;
- arquivos de configuração;
- `.env.example`, sem segredos;
- workflows exportados do n8n;
- documentos do projeto;
- scripts;
- configurações do proxy;
- arquivos persistentes necessários.

Não deverá ser presumido que o novo projeto estará automaticamente protegido pela rotina atual.

Após a implantação, deverá ser realizado teste de restauração.

---

## 17. Monitoramento

O projeto deverá ser adicionado às rotinas existentes de monitoramento.

Verificações recomendadas:

- status dos containers;
- saúde do PostgreSQL;
- uso de memória;
- uso de CPU;
- tamanho dos logs;
- espaço em disco;
- fila de mensagens;
- mensagens com erro;
- falhas de webhook;
- falhas no n8n;
- tempo médio de resposta;
- volume de solicitações;
- quantidade de transferências para humano.

---

## 18. Etapas de implantação

### Etapa 1 — Base da aplicação

- criar diretório próprio;
- criar repositório;
- criar `AGENTS.md`;
- configurar Docker Compose;
- criar PostgreSQL;
- criar API;
- criar tabelas iniciais;
- configurar logs;
- criar healthcheck.

### Etapa 2 — Integração com n8n

- documentar a instalação atual;
- criar pasta lógica de workflows;
- criar webhook de teste;
- configurar credenciais;
- criar autenticação entre n8n e API;
- criar tratamento de erros;
- exportar workflows para o repositório.

### Etapa 3 — Cadastro e autorização

- cadastrar clientes;
- normalizar telefones;
- criar status;
- criar permissões;
- validar números;
- bloquear automação para desconhecidos.

### Etapa 4 — Processamento com IA

- criar prompt controlado;
- corrigir texto;
- extrair dados;
- classificar intenção;
- definir nível de confiança;
- encaminhar casos duvidosos para humano.

### Etapa 5 — Conector Massoterapia RJ

- mapear os dados;
- criar API interna;
- criar workflow específico;
- validar agenda;
- testar respostas.

### Etapa 6 — Envio pelo WhatsApp

- configurar provedor;
- validar webhook;
- enviar mensagens;
- registrar status;
- tratar erros e duplicidades.

### Etapa 7 — Painel administrativo

- login;
- clientes;
- telefones;
- projetos;
- permissões;
- conversas;
- pausa da automação;
- atendimento humano;
- logs.

### Etapa 8 — Backup, monitoramento e produção

- incluir no backup;
- incluir no monitoramento;
- configurar proxy;
- ativar HTTPS;
- testar restauração;
- revisar segurança;
- liberar projeto piloto.

---

## 19. Escopo do MVP

O MVP deverá:

1. receber mensagens de texto;
2. identificar o telefone;
3. consultar o cadastro;
4. ignorar números não autorizados;
5. classificar a mensagem;
6. consultar o Massoterapia RJ;
7. gerar resposta personalizada;
8. enviar pelo WhatsApp;
9. registrar o histórico;
10. permitir atendimento humano;
11. registrar erros;
12. utilizar o n8n como orquestrador.

### Fora do MVP

- campanhas em massa;
- grupos;
- pagamentos;
- chamadas de voz;
- alteração de dados críticos;
- comandos administrativos via WhatsApp;
- cadastro automático;
- múltiplos projetos no mesmo fluxo;
- atendimento automático a desconhecidos.

---

## 20. Critérios de sucesso

O MVP será considerado funcional quando:

- o webhook receber as mensagens;
- o n8n validar e direcionar corretamente;
- números desconhecidos não receberem respostas;
- clientes autorizados forem identificados;
- a intenção for classificada;
- o conector correto for acionado;
- a resposta for personalizada;
- nenhuma informação de outro cliente for exposta;
- o histórico for registrado;
- o atendimento humano puder assumir;
- os erros forem registrados;
- o projeto estiver incluído no backup e monitoramento.

---

## 21. Regras para o CODEX

Antes de qualquer alteração:

1. entrar no diretório correto;
2. localizar e ler o `AGENTS.md`;
3. verificar o estado do Git;
4. não alterar projetos existentes sem necessidade;
5. não reiniciar containers de outros sistemas;
6. não modificar o n8n atual sem criar backup dos workflows;
7. não expor bancos de dados publicamente;
8. não publicar portas diretamente sem necessidade;
9. não colocar credenciais no repositório;
10. criar commits pequenos e descritivos;
11. testar cada etapa;
12. documentar todas as mudanças.

---

## 22. Referência operacional da VPS

O documento `RECURSOS_E_SISTEMAS_VPS.md` deverá acompanhar o projeto na pasta:

```text
/root/automacao-whatsapp/docs/RECURSOS_E_SISTEMAS_VPS.md
```

Ele servirá como referência para:

- capacidade da VPS;
- serviços disponíveis;
- localização dos projetos;
- containers existentes;
- portas locais;
- configuração do n8n;
- proxy reverso;
- backup;
- monitoramento;
- segurança;
- regras de operação.

O inventário representa uma fotografia do ambiente e deverá ser atualizado sempre que houver alterações relevantes na VPS.

---

## 23. Resumo executivo

O Projeto Automação do WhatsApp utilizará o n8n como central de filtragem e direcionamento dos fluxos.

O n8n receberá as mensagens, validará o evento, consultará a autorização do telefone, classificará a solicitação e encaminhará o processamento para o aplicativo e para os conectores corretos.

O aplicativo próprio manterá os cadastros, permissões, histórico, regras de negócio e segurança.

Somente números cadastrados receberão respostas automáticas. Números desconhecidos ou situações não reconhecidas permanecerão para atendimento humano.

A implantação utilizará a infraestrutura Docker, PostgreSQL, Nginx Proxy Manager, backup e monitoramento já existentes na VPS, preservando o isolamento entre todos os projetos.

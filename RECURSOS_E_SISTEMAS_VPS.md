# Recursos e sistemas disponíveis na VPS

**Servidor:** `vmi3051580`  
**Inventário realizado em:** 21/07/2026, 03:36 CEST (Europe/Berlin)  
**Escopo:** infraestrutura geral da VPS, serviços do sistema e cargas em containers  
**Classificação:** documento operacional interno — não contém senhas, tokens ou chaves

## 1. Resumo executivo

A VPS hospeda aplicações web, automações, bancos de dados, sites WordPress, ferramentas administrativas e serviços de infraestrutura. A maior parte das cargas é executada em Docker e publicada por um proxy reverso central.

No momento do levantamento foram encontrados:

- 6 vCPUs AMD EPYC em virtualização KVM;
- 11 GiB de memória RAM e 2 GiB de swap;
- disco principal de 193 GiB, com 66 GiB usados (35%);
- Ubuntu 24.04.4 LTS, kernel Linux 6.8;
- 18 projetos Docker Compose em execução;
- 32 containers em execução;
- 0 unidades systemd com falha;
- uptime de aproximadamente 7 semanas;
- firewall UFW ativo, Fail2Ban ativo e atualizações automáticas habilitadas;
- backup diário local e remoto;
- monitoramento diário e verificação emergencial a cada 5 minutos.

## 2. Recursos computacionais

| Recurso | Disponível | Situação no levantamento |
|---|---:|---:|
| CPU | 6 vCPUs AMD EPYC | 6 CPUs online |
| Memória RAM | 11 GiB | 4,3 GiB usados; 7,4 GiB disponíveis |
| Swap | 2 GiB | sem uso |
| Disco raiz | 193 GiB | 66 GiB usados; 127 GiB livres |
| Partição `/boot` | 881 MiB | 15% usada |
| Arquitetura | x86_64 | virtualização completa KVM |

O endereço IPv4 público observado é `5.189.152.8`. A VPS também possui IPv6 público e diversas redes privadas criadas pelo Docker.

## 3. Plataforma e ferramentas instaladas

| Componente | Versão/função |
|---|---|
| Sistema operacional | Ubuntu 24.04.4 LTS (Noble Numbat) |
| Kernel | Linux 6.8.0-117-generic |
| Docker Engine | 29.1.3 |
| Docker Compose | 5.1.3 |
| Python | 3.12.3 |
| Node.js | 22.22.2 |
| npm | 10.9.7 |
| Git | 2.43.0 |
| SSH | acesso administrativo remoto na porta 22 |
| systemd | gerenciamento dos serviços do host |

O Nginx não está instalado diretamente no host; ele é utilizado dentro de containers, principalmente através do Nginx Proxy Manager e de front-ends web.

## 4. Arquitetura de publicação

O fluxo normal de acesso às aplicações é:

```text
Internet
   |
   +-- TCP 80/443 --> Nginx Proxy Manager
                            |
                            +--> aplicações em redes Docker
                            +--> serviços vinculados a 127.0.0.1

Administração
   |
   +-- TCP 22 --> OpenSSH + Fail2Ban
```

Somente as portas 22, 80 e 443 estão liberadas publicamente pelo UFW. A porta 8000 possui regras restritas a redes privadas Docker. A maioria das aplicações publica sua porta somente em `127.0.0.1`, evitando exposição direta à internet.

## 5. Sistemas e aplicações disponíveis

### 5.1 Infraestrutura

| Sistema | Containers/serviços | Finalidade | Acesso observado |
|---|---|---|---|
| Nginx Proxy Manager | `nginx-proxy-manager-app-1` | proxy reverso, HTTPS e roteamento dos domínios | público em 80/443; painel em `127.0.0.1:81` |
| n8n | `n8n_app`, `n8n_db` | automações e workflows com PostgreSQL | `127.0.0.1:5678` |
| RustDesk Server | `rustdesk-hbbs-1`, `rustdesk-hbbr-1` | intermediação e relay de acesso remoto | portas 21115–21119 vinculadas ao localhost |
| Processador de Documentos | `docapp.service` | aplicação Gunicorn gerenciada pelo systemd | porta 8000; firewall limitado também às redes Docker |
| Página de testes | `testes_web` | ambiente web de testes com Nginx | `127.0.0.1:8888` |

### 5.2 Aplicações de negócio

| Projeto | Containers principais | Tecnologia/função identificável | Acesso local |
|---|---|---|---|
| Diário de Bordo | `diario_bordo_app`, `diario_bordo_db` | aplicação web e PostgreSQL 16 | `127.0.0.1:8097` |
| Core PS | `coreps_api`, `coreps_frontend`, `coreps_db`, `coreps_adminer` | API, front-end, PostgreSQL e administração do banco | Adminer em `127.0.0.1:8094`; aplicação via proxy |
| Portal do Cliente | `portal-cliente-app`, `portal-cliente-db` | portal web e PostgreSQL 16 | `127.0.0.1:8096` |
| FluxoPro | `fluxopro_app`, `fluxopro_nginx`, `fluxopro_db` | aplicação, Nginx e PostgreSQL | `127.0.0.1:3080` |
| Magic Music | `magic_music_web`, `magic_music_db` | aplicação web e PostgreSQL 16 | `127.0.0.1:8095` |
| Sistema de Chamados | `chamados_web`, `chamados_db` | gestão de chamados e PostgreSQL 15 | `127.0.0.1:3010` |
| Massoterapia RJ | `massoterapiarj_web` | site estático/web servido por Nginx | `127.0.0.1:8092` |
| Painel Massoterapia RJ | `massoterapiarj_painel` | painel web separado | `127.0.0.1:8093` |
| IA Guru | `iaguru_site` | site servido por Nginx | somente na rede Docker/proxy |

### 5.3 Sites WordPress e imobiliários

| Projeto | Containers principais | Banco | Acesso observado |
|---|---|---|---|
| mmarchonimoveis WordPress | `mmarchonimoveis_wp`, `mmarchonimoveis_wp_db` | MySQL 8.0 | via proxy |
| mmarchonimoveis staging | `mmarchonimoveis_staging_wp`, `mmarchonimoveis_staging_db` | MariaDB 11 | `127.0.0.1:8090` |
| mmarchonimoveis web | `mmarchonimoveis_web` | não identificado no container ativo | via proxy |
| Loja IA Guru | `loja_app`, `loja_db` | MariaDB 10.11 | `127.0.0.1:8081` |
| WordPress genérico | `wordpress_app`, `wordpress_db` | MariaDB 11 | via proxy |

## 6. Bancos de dados

Os bancos estão isolados nas redes Docker e não possuem portas publicadas diretamente no host:

- PostgreSQL 16: Diário de Bordo, Portal do Cliente, Magic Music, Core PS, n8n e FluxoPro;
- PostgreSQL 15: Sistema de Chamados;
- MySQL 8.0: mmarchonimoveis WordPress;
- MariaDB 11: mmarchonimoveis staging e WordPress genérico;
- MariaDB 10.11: Loja IA Guru.

O Adminer do Core PS está disponível somente em `127.0.0.1:8094` e deve permanecer protegido pelo proxy e por autenticação adequada.

## 7. Projetos Docker Compose

| Projeto Compose | Arquivo de configuração |
|---|---|
| core-ps | `/root/core-ps/docker-compose.yml` |
| diario_bordo | `/root/diario_bordo/docker-compose.yml` |
| fluxopro | `/root/fluxopro/docker-compose.yml` |
| iaguru-site | `/root/iaguru-site/docker-compose.yml` |
| loja-iaguru | `/root/loja-iaguru/docker-compose.yml` |
| magic-music | `/root/magic-music/docker-compose.yml` |
| massoterapiarj | `/root/massoterapiarj/docker-compose.yml` |
| massoterapiarj-painel | `/root/massoterapiarj-painel/docker-compose.yml` |
| mmarchonimoveis | `/root/mmarchonimoveis/docker-compose.yml` |
| mmarchonimoveis-staging | `/root/mmarchonimoveis-staging/docker-compose.yml` |
| mmarchonimoveis-wp | `/root/mmarchonimoveis-wp/docker-compose.yml` |
| n8n-docker | `/root/n8n-docker/docker-compose.yml` |
| nginx-proxy-manager | `/root/nginx-proxy-manager/docker-compose.yml` |
| portal-cliente | `/root/portal-cliente/docker-compose.yml` |
| rustdesk | `/opt/rustdesk/docker-compose.yml` |
| sistema-chamados-vps | `/root/sistema-chamados-vps/docker-compose.yml` |
| testes | `/opt/docker/testes/docker-compose.yml` |
| wordpress | `/opt/wordpress/docker-compose.yml` |

Existe ainda a rede Docker `comprasnet-pesquisas_default`, mas não foi encontrado um projeto Compose correspondente em execução no inventário. Isso pode indicar recurso remanescente de uma implantação anterior.

## 8. Segurança

### Controles ativos

- UFW ativo, com política padrão de negar conexões de entrada;
- portas públicas permitidas: 22/TCP, 80/TCP e 443/TCP, em IPv4 e IPv6;
- porta 8000 permitida apenas para sub-redes Docker específicas;
- Fail2Ban ativo com a jail `sshd`;
- OpenSSH gerenciado pelo systemd;
- atualizações automáticas (`unattended-upgrades`) ativas;
- Canonical Livepatch em execução;
- logs do sistema mantidos pelo `journald` e `rsyslog`;
- resolução DNS e sincronização de horário gerenciadas pelo systemd.

### Recomendações operacionais

- manter painéis administrativos vinculados ao localhost;
- evitar publicar diretamente portas de bancos de dados;
- revisar periodicamente usuários, chaves SSH e regras do proxy;
- fixar versões de imagens que atualmente usam a tag `latest`, quando possível;
- executar testes periódicos de restauração dos backups;
- remover redes, imagens e volumes Docker órfãos somente após confirmar que não são necessários;
- revisar se a exposição direta do serviço de documentos na porta 8000 é necessária.

## 9. Backup e retenção

Existe uma rotina diária no crontab do usuário root:

```cron
0 2 * * * /usr/local/bin/backup-vps.sh >> /var/log/backup-vps.log 2>&1
```

O script usa o fuso `America/Sao_Paulo` para nomear os arquivos. Por isso, um backup executado às 02:00 no horário da VPS aparece no nome como aproximadamente 21:00 do dia anterior.

A rotina atualmente:

- gera dumps de bancos PostgreSQL e MySQL/MariaDB selecionados;
- copia dados persistentes do n8n e conteúdo de sites WordPress selecionados;
- arquiva configurações e arquivos de projetos selecionados;
- cria um arquivo `.tar.gz`;
- testa a integridade do arquivo criado;
- envia uma cópia remota para `gdrive:backups-vps` via rclone;
- remove backups locais antigos segundo as regras de retenção do script.

No levantamento, `/root/backups` ocupava aproximadamente 8,7 GiB. O backup mais recente havia sido criado em 21/07/2026 às 02:01 CEST, com cerca de 355 MiB, indicando execução recente da rotina.

**Atenção:** o script de backup não lista explicitamente todos os 18 projetos ativos. É recomendável revisar a cobertura sempre que um sistema ou banco novo for implantado.

## 10. Monitoramento e manutenção automática

O crontab contém as seguintes rotinas personalizadas:

```cron
# Relatório diário de saúde às 08:00
0 8 * * * /root/scripts/vps-health-daily.sh

# Monitor emergencial a cada 5 minutos
*/5 * * * * /root/scripts/vps-health-emergency.sh
```

Os logs ficam em `/root/logs/vps-health/`. Também existem tarefas automáticas para:

- coleta e resumo de métricas com `sysstat`;
- atualização de pacotes e notificações;
- rotação de logs;
- backup da base do dpkg;
- limpeza de arquivos temporários;
- manutenção periódica do sistema de arquivos e TRIM de disco;
- atualização de firmware e manutenção do Snap.

## 11. Estado observado

Na data do inventário:

- todos os 32 containers listados estavam em execução;
- os bancos que possuem healthcheck apareciam como saudáveis;
- não havia serviços systemd em estado de falha;
- o UFW estava ativo;
- o Fail2Ban estava ativo para SSH;
- havia 127 GiB livres no disco raiz;
- a swap estava sem uso;
- o backup diário mais recente estava presente.

Este estado é uma fotografia do momento da coleta. Nomes de domínio, certificados, usuários, credenciais, regras internas de cada aplicação e testes funcionais de ponta a ponta não fazem parte deste inventário.

## 12. Comandos úteis de operação

```bash
# Containers ativos
docker ps

# Projetos Compose ativos
docker compose ls

# Consumo instantâneo dos containers
docker stats --no-stream

# Espaço em disco e memória
df -h
free -h

# Serviços com falha
systemctl --failed

# Portas em escuta
ss -tulpen

# Estado do firewall e do Fail2Ban
ufw status verbose
fail2ban-client status

# Acompanhar o backup
tail -f /var/log/backup-vps.log

# Logs de monitoramento
tail -f /root/logs/vps-health/daily.log
tail -f /root/logs/vps-health/emergency.log
```

Antes de reiniciar, atualizar ou alterar um projeto, deve-se entrar no diretório correto, ler o `AGENTS.md` mais próximo, verificar o estado do Git e preservar a separação entre os ambientes.

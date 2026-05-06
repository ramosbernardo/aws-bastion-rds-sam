# Bastion Host + RDS + Lambda Scheduler — SAM

Infraestrutura completa provisionada com AWS SAM.

## O que é criado

| Recurso | Detalhe |
|---|---|
| VPC | 10.0.0.0/16 com DNS habilitado |
| Subnet pública | 10.0.1.0/24 — Bastion Host |
| Subnets privadas | 10.0.2.0/24 e 10.0.3.0/24 — RDS |
| Internet Gateway | Acesso à internet para o Bastion |
| Security Groups | SSH→seu IP / MySQL→apenas Bastion |
| EC2 t2.micro | Amazon Linux 2023 + cliente MySQL |
| RDS MySQL 8.0 | db.t3.micro, sem acesso público |
| IAM Role | Permissões mínimas para o Lambda |
| Lambda | Liga/desliga o Bastion via action |
| EventBridge | cron 7h (start) e 17h (stop) BRT |

## Pré-requisitos

- AWS CLI configurado (`aws configure`)
- SAM CLI instalado (`sam --version`)
- Key Pair EC2 criado no Console
- Python 3.12

## Como usar

### 1. Configure o samconfig.toml

Edite o arquivo `samconfig.toml` e substitua:
- `minha-chave` → nome do seu Key Pair
- `SEU_IP_AQUI/32` → seu IP (`curl -s ifconfig.me` + `/32`)
- `SenhaForte123!` → senha segura para o banco

### 2. Build e Deploy

```bash
sam build
sam deploy
```

O RDS leva ~5 minutos para ficar disponível.

### 3. Anote os Outputs

Ao final do deploy, o SAM exibe:
- `BastionInstanceId` — ID do Bastion
- `RDSEndpoint` — Endpoint do banco
- `SSHTunnelCommand` — Comando SSH pronto

### 4. Associe o Elastic IP

No Console → EC2 → Elastic IPs:
- Allocate → Associate → selecione o Bastion

### 5. Conectar ao banco

```bash
# Terminal 1 — abrir o tunel
ssh -i sua-chave.pem -L 3306:<rds-endpoint>:3306 ec2-user@<elastic-ip> -N

# Terminal 2 — conectar
mysql -h 127.0.0.1 -P 3306 -u admin -p
```

## Destruir ao fim do lab

```bash
sam delete
```

## Estrutura

```
sam-bastion-rds/
  template.yaml     # toda a infraestrutura
  samconfig.toml    # configuração do deploy
  src/
    app.py          # código do Lambda
  README.md
```

# AutoCenter Express | Projeto Técnico SENAI-SP

Plataforma web para gestão de **clientes, veículos e agendamentos** de uma oficina, com login seguro, sessão com expiração automática, controle de acesso por perfil e proteção de dados pessoais (LGPD).

**Stack:** Python · FastAPI · Jinja2 + Tailwind CSS + JavaScript · PostgreSQL (Supabase) · Vercel

| | |
|---|---|
| **Sistema no ar** | https://autocenter-seven.vercel.app/ |
| **Repositório** | https://github.com/wendoxx/autocenter |

---

## 1. Acesso rápido

Abra o sistema pelo link acima e entre com uma das contas de demonstração:

| Perfil | E-mail | Senha |
|---|---|---|
| **Administrador** | admin@autocenter.com | `Senai@2026` |
| **Administrador** | gerente@autocenter.com | `Senai@2026` |
| **Usuário** | atendente@autocenter.com | `Senai@2026` |

- **Administrador:** acessa todas as funcionalidades, incluindo a gestão de contas e a exclusão de clientes.
- **Usuário:** cadastra e edita clientes, veículos e agendamentos, mas não gerencia contas nem exclui clientes.
- A sessão expira automaticamente. O tempo é configurável e um contador no cabeçalho mostra o tempo restante.

> Para testar a exclusão de clientes e de contas sem perder os dados de exemplo, cadastre antes um cliente e uma conta de teste.

---

## 2. Roteiro rápido de avaliação (cerca de 10 minutos)

Cada passo corresponde a um dos sete casos de uso do estudo de caso.

| # | Caso de uso | O que fazer para conferir |
|---|---|---|
| 1 | **Carga inicial** | Em Dashboard, confira os totais de clientes, veículos e agendamentos carregados pelo `database/init.sql`. |
| 2 | **Controle de acesso e sessão** | Tente entrar com senha errada. Depois, entre corretamente e acompanhe o contador até a expiração da sessão. |
| 3 | **CPF criptografado** | Em Clientes, confira o CPF formatado. No banco, na coluna `cpf_criptografado`, o conteúdo permanece ilegível. |
| 4 | **Dashboard e logout** | Confira o nome, e-mail e perfil no cabeçalho, o menu e o botão Sair. |
| 5 | **Clientes: filtro e edição** | Pesquise por nome, e-mail, telefone ou CPF e edite um cliente. |
| 6 | **Agendamentos** | Confira a lista em ordem cronológica e reagende um agendamento. |
| 7 | **Veículo vinculado a cliente** | Em Veículos, confira que o cadastro exige a seleção de um cliente existente. |

**Funcionalidades adicionais:** perfis de acesso e gestão de contas, exclusão de clientes com anonimização (LGPD), validação de telefone e placa, bloqueio de datas passadas e horários repetidos, edição e exclusão de veículos e agendamentos.

---

## 3. Guia de uso

### Entrar e sair

1. Informe e-mail e senha e clique em **Entrar**. Em caso de erro, aparece a mensagem "E-mail ou senha inválidos.".
2. O botão **Sair**, no canto superior direito, encerra a sessão.
3. Quando a sessão expira, o sistema retorna ao login com o aviso "Sessão expirada".

### Dashboard

Mostra o usuário logado, os totais de clientes, veículos e agendamentos e o menu de navegação.

### Clientes

- **Buscar:** a tabela é filtrada enquanto você digita, considerando nome, e-mail, telefone ou CPF.
- **Novo cliente / Editar:** permite informar nome, CPF, telefone e e-mail.
  - O **CPF** é validado pelos dígitos verificadores e armazenado criptografado.
  - O **telefone** aceita celular ou fixo do Brasil, com DDD válido.
- **Excluir (somente administrador):**
  - Cliente sem agendamentos: o cliente e seus veículos são excluídos.
  - Cliente com agendamentos: os dados pessoais são anonimizados, preservando o histórico de serviços sem identificar a pessoa.

### Veículos

- **Cadastrar:** escolha o proprietário, a placa, marca, modelo e ano.
- **Placa:** aceita o padrão antigo (`ABC-1234`) ou Mercosul (`ABC1D23`). Não pode repetir.
- **Editar e excluir:** um veículo com agendamentos não pode ser excluído nem ter seu proprietário alterado.

### Agendamentos

- **Lista:** exibe os agendamentos em ordem cronológica, agrupados por mês, com os dados do cliente e do veículo.
- **Novo agendamento:** escolha o cliente, o veículo, a data, o horário e o serviço.
  - Não aceita datas e horários que já passaram.
  - Não permite dois agendamentos no mesmo horário.
- **Reagendar:** altera a data e o horário; o status passa a "Reagendado".
- **Excluir:** remove somente o agendamento, sem afetar o cliente ou o veículo.

### Usuários (somente administrador)

- Criar contas com nome, e-mail, senha inicial de 8 a 64 caracteres e perfil.
- Editar contas, inclusive a senha.
- Excluir contas.
- Não é possível excluir a própria conta nem alterar o próprio perfil. O sistema também garante que sempre exista pelo menos um administrador.

---

## 4. Como rodar localmente

Para executar o projeto, você precisa do código, de um banco PostgreSQL e de um arquivo `.env` com as variáveis de ambiente.

O sistema publicado utiliza um banco privado. Para executar uma instalação própria, crie um banco vazio e utilize o `database/init.sql`, que cria as tabelas e insere os dados iniciais.

**Pré-requisitos:** Python 3.12 ou superior, Git e PostgreSQL. O banco pode ser utilizado pelo Supabase ou instalado localmente.

### Passo 1. Baixar o código e instalar as dependências

```bash
git clone https://github.com/wendoxx/autocenter.git
cd autocenter

python3 -m venv .venv
source .venv/bin/activate
# Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

### Passo 2. Criar o arquivo `.env`

Copie o modelo:

```bash
cp .env.example .env
# Windows: copy .env.example .env
```

Preencha as variáveis:

| Variável | Descrição |
|---|---|
| `DATABASE_URL` | String de conexão com o PostgreSQL. |
| `FERNET_KEY` | Chave utilizada para criptografar os CPFs. |
| `JWT_SECRET` | Segredo utilizado para assinar os tokens de sessão. |
| `SESSION_EXPIRE_MINUTES` | Duração da sessão em minutos. O padrão do código é 15. |
| `DB_SSLMODE` | Configuração opcional para PostgreSQL local. Utilize `disable` quando necessário. |

Gere os dois segredos pelo terminal:

```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"

python -c "import secrets; print(secrets.token_hex(32))"
```

O primeiro resultado deve ser utilizado em `FERNET_KEY` e o segundo em `JWT_SECRET`.

**Importante:** mantenha a mesma `FERNET_KEY` utilizada para criptografar os CPFs existentes. Se ela for alterada, os registros criptografados com a chave anterior não poderão ser descriptografados.

### Passo 3. Preparar a carga inicial

O arquivo `database/init.sql` já contém a estrutura e os dados iniciais, incluindo os CPFs criptografados e as senhas com hash bcrypt.

O script `scripts/gerar_seed.py` é opcional. Ele permite regenerar o arquivo SQL utilizando a `FERNET_KEY` configurada no ambiente.

Se precisar gerar novamente a carga inicial com sua própria chave, execute:

```bash
python scripts/gerar_seed.py
```

O script reescreve o `database/init.sql` com os CPFs criptografados pela chave atual. As contas de demonstração continuam utilizando a senha `Senai@2026`.

Se não precisar regenerar a carga, utilize diretamente o `init.sql` disponibilizado no repositório.

### Passo 4. Criar o banco e carregar o `init.sql`

Escolha uma das opções.

#### Opção A: Supabase (nuvem)

1. Acesse [supabase.com](https://supabase.com) e crie um projeto (**New project**).
2. Abra **SQL Editor > New query**.
3. Cole o conteúdo de `database/init.sql` e clique em **Run**.
4. Confira no **Table Editor** se as quatro tabelas foram criadas e possuem os dados iniciais.
5. Clique em **Connect**, escolha **Transaction pooler** (porta 6543) e copie a string de conexão.
6. Substitua `[YOUR-PASSWORD]` pela senha do banco e configure `DATABASE_URL` no `.env`.

Exemplo:

```env
DATABASE_URL=postgresql://postgres.SEU_PROJETO:SUA_SENHA@aws-0-REGIAO.pooler.supabase.com:6543/postgres
```

O usuário deve seguir o formato `postgres.ID_DO_PROJETO`. Caracteres especiais da senha precisam ser codificados na URL. Por exemplo: `@` → `%40`, `$` → `%24` e `#` → `%23`.

#### Opção B: PostgreSQL local

**Linux (Ubuntu, Debian e Mint):**

```bash
sudo apt install postgresql
sudo -u postgres psql -c "ALTER USER postgres PASSWORD 'SUA_SENHA';"
sudo -u postgres psql -c "CREATE DATABASE autocenter;"
PGPASSWORD=SUA_SENHA psql -h localhost -U postgres -d autocenter -f database/init.sql
```

**macOS (Homebrew):**

```bash
brew install postgresql@16
brew services start postgresql@16
createdb autocenter
psql -d autocenter -f database/init.sql
```

**Windows:**

Instale o PostgreSQL pelo [site oficial](https://www.postgresql.org/download/), abra o pgAdmin, crie o banco `autocenter`, abra o Query Tool, cole o conteúdo de `database/init.sql` e execute.

No `.env`, configure a conexão local:

```env
DATABASE_URL=postgresql://postgres:SUA_SENHA@localhost:5432/autocenter
DB_SSLMODE=disable
```

### Passo 5. Executar

Com o ambiente virtual ativado, execute:

```bash
uvicorn app.main:app --reload
```

Abra [http://127.0.0.1:8000](http://127.0.0.1:8000) e entre com:

- E-mail: `admin@autocenter.com`
- Senha: `Senai@2026`

Se estiver tudo certo, o Dashboard exibirá quatro clientes, quatro veículos e quatro agendamentos.

Para encerrar a aplicação, utilize `Ctrl+C`.

> **Atenção:** o `init.sql` foi desenvolvido para inicializar um banco vazio. Ele não contém comandos para apagar tabelas existentes. Se for executado novamente em um banco já inicializado, os comandos `CREATE TABLE` apresentarão erro. Não o utilize como mecanismo de restauração de um banco em produção.

---

## 5. Publicação na Vercel

1. Envie o projeto ao GitHub. O arquivo `.env` não deve ser versionado, pois está protegido pelo `.gitignore`.
2. Na Vercel, selecione **Add New > Project** e importe o repositório.
3. Configure o diretório raiz do projeto como a pasta que contém `api/`, `app/` e `requirements.txt`.
4. Em **Settings > Environment Variables**, configure as variáveis necessárias para produção:
   - `DATABASE_URL`
   - `FERNET_KEY`
   - `JWT_SECRET`
   - `SESSION_EXPIRE_MINUTES`
5. Faça o deploy.
6. Sempre que alterar variáveis de ambiente, faça um novo deploy para que as mudanças sejam aplicadas.

O ponto de entrada da aplicação na Vercel é `api/index.py`. O projeto não utiliza `Dockerfile`, `docker-compose.yml` ou `vercel.json`.

---

## 6. Banco de dados

| Tabela | Colunas | Relacionamentos |
|---|---|---|
| `usuarios` | id, nome, email, senha_hash, perfil | — |
| `clientes` | id, nome, cpf_criptografado, telefone, email | — |
| `veiculos` | id, cliente_id, placa, marca, modelo, ano | `cliente_id` → clientes (`ON DELETE RESTRICT`) |
| `agendamentos` | id, cliente_id, veiculo_id, data_hora, servico, status | `cliente_id` → clientes e `veiculo_id` → veículos (`ON DELETE RESTRICT`) |

- `database/init.sql`: cria as quatro tabelas e insere os dados iniciais (3 usuários, 4 clientes, 4 veículos e 4 agendamentos).
- `scripts/gerar_seed.py`: ferramenta auxiliar para regenerar o `init.sql` com a chave Fernet configurada no ambiente.

Consulta da lista de agendamentos:

```sql
SELECT a.data_hora, a.servico, a.status, c.nome, v.placa, v.modelo
FROM agendamentos a
INNER JOIN clientes c ON c.id = a.cliente_id
INNER JOIN veiculos v ON v.id = a.veiculo_id
ORDER BY a.data_hora ASC, a.id ASC;
```

---

## 7. Segurança e LGPD

| Tema | Como é tratado |
|---|---|
| Senha | Hash bcrypt com salt; nunca armazenada em texto puro. |
| CPF | Criptografia Fernet antes de gravar no banco; exibido formatado na aplicação. |
| Login | Mensagem única para e-mail ou senha incorretos, sem revelar qual informação falhou. |
| Sessão | JWT com expiração, armazenado em cookie HttpOnly e validado no servidor. |
| Perfis | `admin` e `usuario`, verificados no servidor. |
| Entrada de dados | CPF, telefone, placa, e-mail e datas validados no backend. |
| SQL | Consultas parametrizadas para reduzir o risco de SQL injection. |
| Exclusão (LGPD) | Exclusão ou anonimização de dados pessoais conforme a existência de histórico, com controle de acesso administrativo. |

---

## 8. Arquitetura e estrutura

Aplicação web organizada em camadas, em estilo MVC adaptado: rotas FastAPI (controle), templates Jinja2 (visão) e schemas e SQL (modelo), com consultas SQL explícitas e sem ORM.

```text
autocenter/
├── api/
│   └── index.py              Entrada da aplicação na Vercel
├── app/
│   ├── main.py               Aplicação FastAPI
│   ├── database.py           Acesso ao banco e transações
│   ├── security.py           bcrypt, Fernet, JWT e perfis
│   ├── schemas.py            Validações de dados
│   ├── templating.py         Configuração dos templates
│   ├── static/
│   │   └── senai-logo.png
│   ├── routes/               Rotas de autenticação e módulos
│   └── templates/            Telas Jinja2
├── database/
│   └── init.sql              Estrutura e carga inicial
├── scripts/
│   └── gerar_seed.py         Gerador auxiliar da carga inicial
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

### Rotas principais

| Rota | Método | Acesso |
|---|---|---|
| `/login`, `/logout` | GET/POST, POST | Público / logado |
| `/dashboard`, `/clientes`, `/veiculos`, `/agendamentos` | GET | Logado |
| `/api/clientes` | GET, POST | Logado |
| `/api/clientes/{id}` | PUT, DELETE | Logado / Admin para exclusão |
| `/api/veiculos`, `/api/veiculos/{id}` | POST, PUT, DELETE | Logado |
| `/api/agendamentos` | POST | Logado |
| `/api/agendamentos/{id}/reagendar` | PUT | Logado |
| `/api/agendamentos/{id}` | DELETE | Logado |
| `/usuarios`, `/api/usuarios`, `/api/usuarios/{id}` | GET, POST, PUT, DELETE | Admin |

### Casos de uso no código

| Caso de uso | Onde está |
|---|---|
| 1. Carga inicial | `database/init.sql`, `scripts/gerar_seed.py` |
| 2. Controle de acesso e sessão | `app/routes/auth.py`, `app/security.py` |
| 3. CPF criptografado | `app/security.py`, `app/routes/clientes.py` |
| 4. Dashboard e logout | `app/routes/dashboard.py`, `app/templates/base.html` |
| 5. Clientes (filtro e edição) | `app/routes/clientes.py`, `app/templates/clientes.html` |
| 6. Agendamentos | `app/routes/agendamentos.py`, `app/templates/agendamentos.html` |
| 7. Veículo vinculado ao cliente | `app/routes/veiculos.py`, `database/init.sql` |

---

## 9. Solução de problemas

| Sintoma | Causa provável e solução |
|---|---|
| `DATABASE_URL não configurada` | Confira o nome da variável no `.env` ou nas configurações da Vercel. |
| `password authentication failed` | Confira a senha e a string de conexão. No Supabase, utilize o usuário `postgres.ID_DO_PROJETO`. |
| `SSL ... required` / erro de conexão local | Configure `DB_SSLMODE=disable` no `.env` para PostgreSQL local. |
| `relation "usuarios" does not exist` | O `init.sql` ainda não foi executado no banco. |
| Erro de tabela já existente | O banco já foi inicializado. Utilize um banco vazio para executar o `init.sql`. |
| Erro de coluna ou restrição | A estrutura do banco pode estar desatualizada. Faça uma migração adequada ou prepare um banco de teste vazio com a versão atual do `init.sql`. |
| CPFs não são descriptografados | A `FERNET_KEY` configurada na aplicação pode ser diferente da chave utilizada para criptografar os registros. Verifique a chave original antes de qualquer alteração. |
| `NOT_FOUND` na Vercel | Confira se `api/index.py` está no repositório e se o diretório raiz do projeto está configurado corretamente. |
| `Internal Server Error` | Consulte **Logs > Runtime** na Vercel e verifique a mensagem do erro. |
| Alterei uma variável e nada mudou | Faça um novo deploy para aplicar as variáveis de ambiente atualizadas. |


# AutoCenter Express | Projeto Técnico SENAI-SP

Plataforma web para gestão de **clientes, veículos e agendamentos** de uma oficina, com login seguro, sessão que expira automaticamente, controle de acesso por perfil e proteção de dados pessoais (LGPD).

**Stack:** Python 3.14 · FastAPI · Jinja2 + Tailwind CSS + JavaScript · PostgreSQL (Supabase) · Vercel

| | |
|---|---|
| **Sistema no ar** | https://autocenter-seven.vercel.app/ |
| **Repositório** | https://github.com/wendoxx/autocenter |

---

## 1. Acesso rápido

Abra o link acima e entre com uma das contas de demonstração:

| Perfil | E-mail | Senha |
|---|---|---|
| **Administrador** | admin@autocenter.com | `Senai@2026` |
| **Administrador** | gerente@autocenter.com | `Senai@2026` |
| **Usuário** | atendente@autocenter.com | `Senai@2026` |

- **Administrador:** acessa tudo, incluindo a gestão de contas (menu *Usuários*) e a exclusão de clientes.
- **Usuário:** cadastra e edita clientes, veículos e agendamentos, mas não gerencia contas nem exclui clientes.
- A sessão **expira automaticamente** (o tempo é configurável) e o sistema avisa com "Sessão expirada". Um contador no cabeçalho mostra o tempo restante.

> Para testar a exclusão de clientes e de contas sem perder os dados de exemplo, cadastre antes um cliente e uma conta de teste.

---

## 2. Roteiro rápido de avaliação (cerca de 10 minutos)

Cada passo corresponde a um dos 7 casos de uso do estudo de caso.

| # | Caso de uso | O que fazer para conferir |
|---|---|---|
| 1 | **Carga inicial** | Em *Dashboard*, veja os totais (clientes, veículos e agendamentos já populados pelo `database/init.sql`) |
| 2 | **Controle de acesso e sessão** | Tente entrar com senha errada (mensagem única de erro). Entre corretamente e acompanhe o contador de sessão até a expiração |
| 3 | **CPF criptografado** | Em *Clientes*, o CPF aparece formatado. No banco (tabela `clientes`, coluna `cpf_criptografado`) ele fica ilegível |
| 4 | **Dashboard e logout** | Confira nome, e-mail e perfil no cabeçalho, o menu e o botão **Sair** |
| 5 | **Clientes: filtro e edição** | Digite no campo de busca (nome, e-mail, telefone ou CPF): a tabela atualiza a cada tecla. Edite um cliente |
| 6 | **Agendamentos** | Veja a lista em ordem cronológica, com cliente e veículo na mesma linha. Reagende um agendamento |
| 7 | **Veículo vinculado a cliente** | Em *Veículos*, o cadastro exige escolher um cliente já existente |

**Extras que vão além do caso:** perfis de acesso e gestão de contas (admin), exclusão de cliente com anonimização (LGPD), validação de telefone e placa, bloqueio de datas passadas e de horários repetidos, edição e exclusão de veículos e agendamentos.

---

## 3. Guia de uso

### Entrar e sair
1. Informe e-mail e senha e clique em **Entrar**. Em caso de erro aparece "E-mail ou senha inválidos.".
2. O botão **Sair** (canto superior direito) encerra a sessão imediatamente.
3. Quando a sessão expira, o sistema volta ao login com o aviso "Sessão expirada".

### Dashboard
Mostra o usuário logado, os totais de clientes, veículos e agendamentos e o menu de navegação.

### Clientes
- **Buscar:** digite no campo de pesquisa; a tabela é filtrada enquanto você digita (nome, e-mail, telefone ou CPF).
- **Novo cliente / Editar:** preencha nome, CPF, telefone e e-mail.
  - O **CPF** é validado (dígitos verificadores) e gravado criptografado.
  - O **telefone** aceita celular ou fixo do Brasil, com DDD válido, e é salvo como `(11) 98765-4321`.
- **Excluir (somente administrador):**
  - Cliente **sem agendamentos:** o cliente e seus veículos são apagados.
  - Cliente **com agendamentos:** os dados pessoais são **anonimizados** (nome, CPF, telefone, e-mail e placa), e o histórico de serviços é mantido sem identificar a pessoa. Isso atende a pedidos de exclusão da LGPD.

### Veículos
- **Cadastrar:** escolha o proprietário (obrigatório, entre os clientes cadastrados), a placa, marca, modelo e ano.
- **Placa:** padrão antigo (`ABC-1234`) ou Mercosul (`ABC1D23`). Não pode repetir.
- **Editar e excluir:** um veículo que tem agendamentos não pode ser excluído nem trocar de proprietário.

### Agendamentos
- **Lista:** em ordem cronológica pela data, agrupada por mês, com os dados do cliente e do veículo.
- **Novo agendamento:** escolha o cliente, o veículo dele, a data e hora e o serviço.
  - Não aceita data e hora que já passaram (horário de Brasília).
  - Não aceita dois agendamentos no mesmo horário.
- **Reagendar:** altera a data e hora; o status passa a "Reagendado".
- **Excluir:** remove só o agendamento; cliente e veículo não são afetados.

### Usuários (somente administrador)
- Criar contas (nome, e-mail, senha inicial de 8 a 64 caracteres e perfil), editar (inclusive nova senha) e excluir.
- Proteções: não é possível excluir a própria conta nem alterar o próprio perfil, e sempre resta pelo menos um administrador.

---

## 4. Como rodar localmente

Para rodar na sua máquina você precisa do **código**, de um **banco PostgreSQL** e do arquivo **`.env`** com as variáveis de ambiente. O sistema do link da seção 1 usa um banco privado do autor, então o seu banco é criado do zero com o `database/init.sql`, que é o **único script de banco necessário**: ele cria as tabelas e carrega os dados de exemplo.

**Pré-requisitos:** Python 3.12 ou superior (o projeto usa o 3.14 na Vercel; testado em 3.12, 3.13 e 3.14), Git e um PostgreSQL. Você escolhe no Passo 4: **Supabase** (na nuvem, o mesmo tipo de banco usado na publicação) ou **PostgreSQL instalado na sua máquina**.

### Passo 1. Baixar o código e instalar as dependências

```bash
git clone https://github.com/wendoxx/autocenter.git
cd autocenter
python3 -m venv .venv          # Windows: python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Passo 2. Criar o arquivo `.env`

Copie o modelo (Linux/Mac: `cp .env.example .env` · Windows: `copy .env.example .env`) e preencha:

| Variável | Descrição |
|---|---|
| `DATABASE_URL` | String de conexão do banco (definida no Passo 4) |
| `FERNET_KEY` | Chave que cifra os CPFs |
| `JWT_SECRET` | Segredo que assina os tokens de sessão |
| `SESSION_EXPIRE_MINUTES` | Duração da sessão em minutos (padrão 15) |
| `DB_SSLMODE` | Só para PostgreSQL local: `disable`. No Supabase não precisa (o padrão é `require`) |

Gere os dois segredos no terminal e cole os resultados no `.env`:

```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"   # FERNET_KEY
python -c "import secrets; print(secrets.token_hex(32))"                                    # JWT_SECRET
```

### Passo 3. Gerar a carga inicial com a sua chave

Os CPFs de exemplo do `init.sql` são gravados **cifrados** com a `FERNET_KEY`. Como você usa a sua chave, gere a carga com ela:

```bash
python scripts/gerar_seed.py
```

O script reescreve o `database/init.sql` com as senhas em bcrypt e os CPFs cifrados com a **sua** chave. As contas de demonstração continuam com a senha `Senai@2026`. (Se você recebeu do autor a chave original e quer usar o `init.sql` como está, pule este passo.)

### Passo 4. Criar o banco e carregar o `init.sql`

Escolha **uma** das opções.

#### Opção A: Supabase (nuvem)

1. Em [supabase.com](https://supabase.com), crie um projeto (**New project**) e guarde a **senha do banco**.
2. Abra **SQL Editor > New query**, cole todo o conteúdo de `database/init.sql` e clique em **Run** (se aparecer a opção, rode **com RLS**).
3. Confira no **Table Editor** se as 4 tabelas foram criadas, com dados.
4. Clique em **Connect**, escolha **Transaction pooler** (porta 6543) e copie a string. Troque `[YOUR-PASSWORD]` pela senha (sem os colchetes) e cole no `.env`:

```
DATABASE_URL=postgresql://postgres.SEU_PROJETO:SUA_SENHA@aws-0-REGIAO.pooler.supabase.com:6543/postgres
```

O usuário deve ter o formato `postgres.ID_DO_PROJETO`. Caracteres especiais da senha precisam ser codificados na URL (`@` → `%40`, `$` → `%24`, `#` → `%23`); o mais simples é usar uma senha só com letras e números.

#### Opção B: PostgreSQL na sua máquina (sem Supabase)

**Linux (Ubuntu, Debian, Mint):**

```bash
sudo apt install postgresql
sudo -u postgres psql -c "ALTER USER postgres PASSWORD 'SUA_SENHA';"
sudo -u postgres psql -c "CREATE DATABASE autocenter;"
PGPASSWORD=SUA_SENHA psql -h localhost -U postgres -d autocenter -f database/init.sql
```

**macOS (Homebrew):**

```bash
brew install postgresql@16 && brew services start postgresql@16
createdb autocenter
psql -d autocenter -f database/init.sql
```

**Windows:** instale o PostgreSQL pelo instalador oficial ([postgresql.org](https://www.postgresql.org/download/)), abra o **pgAdmin**, crie o banco `autocenter`, abra o **Query Tool**, cole o conteúdo de `database/init.sql` e execute (F5).

No `.env`, aponte para o banco local e **desative o SSL** (o Supabase exige SSL, o banco local não):

```
DATABASE_URL=postgresql://postgres:SUA_SENHA@localhost:5432/autocenter
DB_SSLMODE=disable
```

(No macOS com Homebrew, normalmente não há senha: `postgresql://localhost:5432/autocenter`.)

### Passo 5. Executar

```bash
uvicorn app.main:app --reload
```

Abra http://127.0.0.1:8000 e entre com `admin@autocenter.com` / `Senai@2026`. Se estiver tudo certo, o **Dashboard** mostra 4 clientes, 4 veículos e 4 agendamentos. Para parar, use `Ctrl+C`.

### Voltar ao estado inicial

Execute o `database/init.sql` de novo (no SQL Editor ou com o `psql`). Ele **apaga e recria** as tabelas, então use apenas em bancos novos ou de teste.

---

## 5. Publicação na Vercel

1. Envie o projeto ao GitHub (o `.env` não deve ir; ele está no `.gitignore`).
2. Na Vercel: **Add New > Project** e importe o repositório. O *Root Directory* é a pasta que contém o `index.py` e o `requirements.txt`.
3. Em **Settings > Environment Variables**, cadastre as quatro variáveis no ambiente **Production**, cada uma só com o valor (sem aspas e sem o nome na frente).
4. Faça o **Deploy**. Não é necessário `vercel.json`: a Vercel detecta o FastAPI pelo `index.py` na raiz.
5. Variáveis novas ou alteradas só valem em um deploy feito depois delas: faça **Redeploy**.

---

## 6. Banco de dados

| Tabela | Colunas | Relacionamentos |
|---|---|---|
| `usuarios` | id, nome, email (único), senha_hash, perfil (`admin` ou `usuario`) | — |
| `clientes` | id, nome, cpf_criptografado, telefone, email | — |
| `veiculos` | id, cliente_id, placa (única), marca, modelo, ano | `cliente_id` → clientes (`ON DELETE RESTRICT`) |
| `agendamentos` | id, cliente_id, veiculo_id, data_hora, servico, status | `cliente_id` → clientes e `veiculo_id` → veiculos (`ON DELETE RESTRICT`) |

- `database/init.sql`: **único script de banco necessário**: estrutura e carga inicial (3 usuários, 4 clientes, 4 veículos e 4 agendamentos).
- `scripts/gerar_seed.py`: regenera o `init.sql` com a `FERNET_KEY` em uso (senhas com bcrypt e CPFs cifrados).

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
| Senha | Hash **bcrypt** com salt; nunca guardada em texto |
| CPF | Criptografia **Fernet** (AES-128 + HMAC-SHA256) antes de gravar; ilegível no banco e exibido formatado na tela |
| Login | Mensagem única para e-mail ou senha errados (não revela qual falhou) |
| Sessão | **JWT** com expiração, em cookie HttpOnly (SameSite=Lax e Secure em produção), validado no servidor a cada requisição |
| Perfis | `admin` e `usuario`, conferidos no servidor; o perfil é lido do banco a cada requisição |
| Entrada de dados | CPF, telefone, placa, e-mail e datas validados no backend |
| SQL | Consultas parametrizadas (contra SQL injection) |
| Exclusão (LGPD) | Somente admin; sem histórico apaga, com histórico **anonimiza** em uma transação |

---

## 8. Arquitetura e estrutura

Aplicação web em camadas, em estilo MVC adaptado: rotas FastAPI (controle), templates Jinja2 (visão) e schemas e SQL (modelo), com SQL explícito e sem ORM.

```
index.py                  entrada da aplicação (Vercel)
requirements.txt
app/
  main.py                 aplicação FastAPI e tratamento de sessão inválida
  database.py             acesso ao banco e transações
  security.py             bcrypt, Fernet, JWT, perfis
  schemas.py              validações (CPF, telefone, placa, datas)
  templating.py
  static/senai-logo.png
  routes/                 auth, dashboard, clientes, veiculos, agendamentos, usuarios
  templates/              telas (Jinja2 + Tailwind)
database/                 init.sql (tabelas e carga inicial)
scripts/gerar_seed.py     gerador da carga inicial
```

### Rotas principais
| Rota | Método | Acesso |
|---|---|---|
| `/login`, `/logout` | GET/POST, POST | Público / logado |
| `/dashboard`, `/clientes`, `/veiculos`, `/agendamentos` | GET | Logado |
| `/api/clientes` (`?q=` filtra) | GET, POST | Logado |
| `/api/clientes/{id}` | PUT / **DELETE** | Logado / **Admin** |
| `/api/veiculos`, `/api/veiculos/{id}` | POST, PUT, DELETE | Logado |
| `/api/agendamentos`, `/api/agendamentos/{id}/reagendar`, `/api/agendamentos/{id}` | POST, PUT, DELETE | Logado |
| `/usuarios`, `/api/usuarios`, `/api/usuarios/{id}` | GET, POST, PUT, DELETE | **Admin** |

### Casos de uso no código
| Caso de uso | Onde está |
|---|---|
| 1. Carga inicial | `database/init.sql`, `scripts/gerar_seed.py` |
| 2. Controle de acesso e sessão | `app/routes/auth.py`, `app/security.py` |
| 3. CPF criptografado | `app/security.py`, `app/routes/clientes.py` |
| 4. Dashboard e logout | `app/routes/dashboard.py`, `app/templates/base.html` |
| 5. Clientes (filtro e edição) | `app/routes/clientes.py`, `app/templates/clientes.html` |
| 6. Agendamentos | `app/routes/agendamentos.py`, `app/templates/agendamentos.html` |
| 7. Veículo vinculado ao cliente | `app/routes/veiculos.py`, `database/init.sql` (FK) |

---

## 9. Solução de problemas

| Sintoma | Causa provável e solução |
|---|---|
| `DATABASE_URL não configurada` | A variável não chegou ao app: confira o nome e o `.env` (local) ou o ambiente **Production** e o Redeploy (Vercel) |
| `password authentication failed` | Confira a senha e a string. No Supabase o usuário é `postgres.ID_DO_PROJETO` e a senha precisa estar codificada |
| `SSL ... required` / erro de conexão no banco local | Falta `DB_SSLMODE=disable` no `.env` (banco local não usa SSL) |
| `relation "usuarios" does not exist` | O `init.sql` não foi executado no banco |
| Erro de coluna ou de restrição no banco | O banco foi criado com uma versão antiga do script: execute o `database/init.sql` atual (recria as tabelas) |
| CPFs em branco | A `FERNET_KEY` do app é diferente da usada para cifrar a carga inicial: rode `python scripts/gerar_seed.py` e carregue o `init.sql` de novo |
| `NOT_FOUND` na Vercel | O `index.py` não está na raiz do projeto ou o *Root Directory* está errado |
| `Internal Server Error` | Veja **Logs > Runtime** na Vercel e leia a última linha do erro |
| Mudei uma variável e nada mudou | Variáveis só valem em um deploy novo: faça **Redeploy** |

---

## 10. Limitações e melhorias futuras

- O logout apaga o cookie, mas um token copiado vale até expirar (solução: lista de revogação).
- CPF duplicado não é detectado, porque a cifra gera textos diferentes para o mesmo CPF (solução: hash auxiliar HMAC).
- Dois agendamentos simultâneos no mesmo horário dependem de uma conferência em código; um índice único no banco tornaria a regra à prova de concorrência.
- `data_hora` é `TIMESTAMP` sem fuso (o sistema considera o horário de Brasília).
- Melhorias sugeridas: limite de tentativas de login, proteção CSRF, redefinição de senha, trilha de auditoria, histórico de revisões por veículo e testes automatizados.

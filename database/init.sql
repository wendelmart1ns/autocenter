-- AutoCenter Express | Projeto Técnico SENAI-SP
-- Único script de banco necessário: cria as tabelas (DDL) e carrega os dados de exemplo (DML).
-- Supabase: cole tudo no SQL Editor e clique em RUN.
-- PostgreSQL local: psql -h localhost -U postgres -d autocenter -f database/init.sql
-- ATENÇÃO: recria as tabelas (apaga dados existentes).
DROP TABLE IF EXISTS agendamentos, veiculos, clientes, usuarios CASCADE;

CREATE TABLE usuarios (
    id          SERIAL PRIMARY KEY,
    nome        VARCHAR(120) NOT NULL,
    email       VARCHAR(150) UNIQUE NOT NULL,
    senha_hash  TEXT NOT NULL,           -- bcrypt (hash unidirecional)
    perfil      VARCHAR(20) NOT NULL DEFAULT 'usuario',
    CONSTRAINT usuarios_perfil_chk CHECK (perfil IN ('admin', 'usuario'))
);

CREATE TABLE clientes (
    id                 SERIAL PRIMARY KEY,
    nome               VARCHAR(120) NOT NULL,
    cpf_criptografado  TEXT NOT NULL,    -- Fernet (AES-128-CBC + HMAC), ilegível no banco
    telefone           VARCHAR(20) NOT NULL,
    email              VARCHAR(150) NOT NULL
);

CREATE TABLE veiculos (
    id          SERIAL PRIMARY KEY,
    cliente_id  INT NOT NULL REFERENCES clientes(id) ON DELETE RESTRICT,
    placa       VARCHAR(10) UNIQUE NOT NULL,
    marca       VARCHAR(60) NOT NULL,
    modelo      VARCHAR(80) NOT NULL,
    ano         INT NOT NULL
);

CREATE TABLE agendamentos (
    id          SERIAL PRIMARY KEY,
    cliente_id  INT NOT NULL REFERENCES clientes(id) ON DELETE RESTRICT,
    veiculo_id  INT NOT NULL REFERENCES veiculos(id) ON DELETE RESTRICT,
    data_hora   TIMESTAMP NOT NULL,
    servico     VARCHAR(150) NOT NULL,
    status      VARCHAR(30) NOT NULL DEFAULT 'Agendado'
);

-- Carga inicial (seed)

INSERT INTO usuarios (nome, email, senha_hash, perfil) VALUES
  ('Administrador', 'admin@autocenter.com', '$2b$12$/.dvdTwap/lA64s/A.5FvepTBzBD0ibzC2tAeXmX08yDc8Ktiq.EO', 'admin'),
  ('Ana Atendente', 'atendente@autocenter.com', '$2b$12$VpFPa1rcGpyhvAelE4iuFuGmtoMBPV682VZe30GatUwQCF5MBWpxe', 'usuario'),
  ('Gerente Geral', 'gerente@autocenter.com', '$2b$12$JxTxjdnXoJxSaGT9euFG5e9CzVdXWIIoEe6tDv/7AtbVm07iXwWuK', 'admin');

INSERT INTO clientes (nome, cpf_criptografado, telefone, email) VALUES
  ('João Pereira', 'gAAAAABrHLGJW-WzWruyGA0ep1fTSdFTZ2lyV9XAjN90auPcYP9Vx6UGvIyHAFcVWu7C4Pcx5tU_Z_REry3_jXiYY44N47Vm6Q==', '(11) 98765-4321', 'joao.pereira@email.com'),
  ('Mariana Souza', 'gAAAAABrHLGJ7MOwZvmTQURvC__BBKuoc8uyqLcNczd02tiJ7TAoulnLor6-WNXzxE4SzM5K_4Q44Cei13Lr9_sYfPqCDYLK5A==', '(11) 97654-3210', 'mariana.souza@email.com'),
  ('Carlos Almeida', 'gAAAAABrHLGJ3hXIX78sMRjzeGOeLIuShcFU88zK5oSu10W79jg63UxmCz-PkOJMTkhKPECNujeq-8dkSsflinTDZl4obZMQyg==', '(19) 99876-5432', 'carlos.almeida@email.com'),
  ('Fernanda Lima', 'gAAAAABrHLGJd2B7FNMip21570K3QJY62KMnd8oIM0yLmOjj7rEX5KCSgcsxUyb3Fl5_7ZmiUekkcFgR-KV9OUNmH5YGkc4SFA==', '(11) 96543-2109', 'fernanda.lima@email.com');

INSERT INTO veiculos (cliente_id, placa, marca, modelo, ano) VALUES
  (1, 'ABC1D23', 'Fiat', 'Argo', 2021),
  (2, 'BRA2E19', 'Volkswagen', 'Gol', 2019),
  (3, 'QWE4R56', 'Chevrolet', 'Onix', 2022),
  (4, 'JKL7M89', 'Toyota', 'Corolla', 2020);

INSERT INTO agendamentos (cliente_id, veiculo_id, data_hora, servico, status) VALUES
  (1, 1, '2026-12-15 09:00', 'Troca de óleo e filtros', 'Agendado'),
  (2, 2, '2027-01-12 14:30', 'Revisão de freios', 'Agendado'),
  (3, 3, '2027-02-03 10:00', 'Alinhamento e balanceamento', 'Agendado'),
  (4, 4, '2027-03-20 08:30', 'Revisão completa de 40.000 km', 'Agendado');

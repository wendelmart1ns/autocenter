"""Camada de persistência: SQL explícito com psycopg2 (conexão por requisição, ideal p/ serverless)."""
import os
from contextlib import contextmanager

import psycopg2
from dotenv import load_dotenv
from psycopg2.extras import RealDictCursor

load_dotenv()


def get_connection():
    url = os.getenv("DATABASE_URL")
    if not url:
        raise RuntimeError("DATABASE_URL não configurada.")
    return psycopg2.connect(
        url,
        sslmode=os.getenv("DB_SSLMODE", "require"),  # Supabase exige SSL
        cursor_factory=RealDictCursor,
        connect_timeout=10,
    )


def fetch_all(sql, params=None):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, params or ())
            return cur.fetchall()
    finally:
        conn.close()


def fetch_one(sql, params=None):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, params or ())
            return cur.fetchone()
    finally:
        conn.close()


def execute(sql, params=None):
    """INSERT/UPDATE com commit automático; devolve a linha de RETURNING, se houver."""
    conn = get_connection()
    try:
        with conn:  # commit ou rollback
            with conn.cursor() as cur:
                cur.execute(sql, params or ())
                return cur.fetchone() if cur.description else None
    finally:
        conn.close()


ANON_LIKE = "%@anonimizado.invalid"  # clientes anonimizados (LGPD) terminam com este domínio


@contextmanager
def transaction():
    """Várias instruções na mesma transação: tudo é gravado junto ou nada é gravado."""
    conn = get_connection()
    try:
        with conn:  # commit ao sair; rollback se houver exceção
            with conn.cursor() as cur:
                yield cur
    finally:
        conn.close()

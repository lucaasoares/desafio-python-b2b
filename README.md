# Desafio Técnico - Supabase + Z-API

## Objetivo

Ler contatos armazenados no Supabase e enviar uma mensagem personalizada via Z-API.

Mensagem enviada:

```text
Olá, <nome_contato> tudo bem com você?
```

---

## Criando a tabela no Supabase

Execute o SQL abaixo no SQL Editor do Supabase:

```sql
CREATE TABLE contatos (
    id BIGSERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    telefone VARCHAR(20) NOT NULL
);
```

Exemplo de inserção:

```sql
INSERT INTO contatos (nome, telefone)
VALUES
('João', '5511999999999'),
('Maria', '5511888888888'),
('Pedro', '5511777777777');
```

---

## Configuração das variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
SUPABASE_URL=https://seu-projeto.supabase.co
SUPABASE_KEY=sua-chave-supabase

ZAPI_INSTANCE_ID=sua-instancia
ZAPI_TOKEN=seu-token
```

---

## Instalação das dependências

Crie o arquivo `requirements.txt`:

```txt
supabase
requests
python-dotenv
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

---

## Executando o projeto

```bash
python main.py
```

O script irá:

1. Conectar ao Supabase.
2. Buscar até 3 contatos.
3. Personalizar a mensagem com o nome do contato.
4. Enviar via Z-API.
5. Registrar logs de sucesso e falha.

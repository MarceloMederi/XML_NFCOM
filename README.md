# NFCOM_SINC

Aplicação web desenvolvida em **Django 5.2** para processar arquivos XML de **NF-COM (Nota Fiscal de Comunicação)**, gerando a versão sincronizada (`loteSincNFCom`) pronta para uso em ambientes de homologação e testes.

---

## Sumário

- [Visão Geral](#visão-geral)
- [Funcionalidades](#funcionalidades)
- [Tecnologias](#tecnologias)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Instalação e Configuração](#instalação-e-configuração)
- [Como Usar](#como-usar)
- [Rotas da Aplicação](#rotas-da-aplicação)
- [API](#api)
- [Presets de Emitentes](#presets-de-emitentes)
- [Fluxo de Processamento XML](#fluxo-de-processamento-xml)
- [Formulário](#formulário)

---

## Visão Geral

O **NFCOM_SINC** recebe um arquivo XML de lote NF-COM (`loteNFCom`) enviado via upload, injeta os dados do emitente, gera os campos obrigatórios de sincronização (chave de acesso, protocolo, QR Code, datas) e devolve o XML processado (`loteSincNFCom`) como download direto no navegador.

O sistema é voltado para operadoras de telecomunicações (principalmente **Telefônica Brasil S/A**) que precisam montar XMLs sincronizados de NF-COM para testes e homologação junto às SEFAZs estaduais.

---

## Funcionalidades

- Upload de arquivos XML de lote NF-COM (`.xml`)
- Conversão automática de `loteNFCom` → `loteSincNFCom`
- Injeção do bloco `<infSincNFCom>` em cada `<NFComVivo>` contendo:
  - Chave de acesso (`chNFCom`)
  - Data/hora de recebimento (`dhRecbto`) e emissão (`dhEmi`)
  - Número de protocolo (`nProt`)
  - Status de autorização (`cStat` / `xMotivo`)
  - QR Code da NF-COM (`qrCodNFCom`)
  - Dados completos do emitente (`emit`)
- Presets pré-configurados de emitentes por estado (SP, AL, PR) com preenchimento automático via JavaScript
- Download imediato do XML processado com nomenclatura automática (`NFCOM_` → `NFCOM_SINC_`)
- API JSON para consulta de presets por estado
- Interface web responsiva com Bootstrap

---

## Tecnologias

| Tecnologia | Versão |
|---|---|
| Python | 3.x |
| Django | 5.2 |
| Bootstrap | 5.x (via CDN) |
| SQLite | (banco padrão — não utilizado ativamente) |

---

## Estrutura do Projeto

```
NFCOM_SINC/
├── manage.py                    # Utilitário de gerenciamento Django
├── db.sqlite3                   # Banco de dados SQLite (padrão)
│
├── config/                      # Configurações do projeto Django
│   ├── settings.py              # Configurações gerais (DEBUG, INSTALLED_APPS, BD, etc.)
│   ├── urls.py                  # URLs raiz (admin + processor)
│   ├── wsgi.py                  # Entry point WSGI
│   └── asgi.py                  # Entry point ASGI
│
└── processor/                   # App principal
    ├── forms.py                 # Formulário de upload e dados do emitente
    ├── admin.py                 # Registro de models no admin (vazio)
    ├── models.py                # Models Django (vazio — sem persistência)
    ├── urls.py                  # Rotas do app processor
    │
    ├── constants/
    │   └── presets.py           # Dados pré-configurados de emitentes por UF
    │
    ├── services/
    │   ├── xml_processor.py     # Orquestrador principal do processamento XML
    │   ├── emit_service.py      # Constrói o elemento XML <emit> do emitente
    │   ├── preset_service.py    # Consulta presets por nome de estado
    │   ├── qrcode_service.py    # Serviço de QR Code (em desenvolvimento)
    │   ├── xml_builder.py       # Utilitários de construção XML
    │   ├── xml_reader.py        # Utilitários de leitura XML
    │   ├── xml_writer.py        # Utilitários de escrita XML
    │   └── xml_utils.py         # Utilitários gerais XML
    │
    ├── utils/
    │   └── xml.py               # Função indent() para formatação do XML de saída
    │
    ├── views/
    │   ├── __init__.py          # Re-exporta todas as views
    │   ├── pages.py             # Views de página (main, processar)
    │   └── api.py               # Views de API (preset_json)
    │
    ├── templates/
    │   └── processor/
    │       ├── base.html        # Template base (layout, navbar, Bootstrap)
    │       ├── main.html        # Página inicial
    │       ├── processar.html   # Página de processamento
    │       └── components/
    │           ├── emitente_card.html   # Card com campos do emitente
    │           ├── upload_card.html     # Card de upload do arquivo
    │           ├── nota_card.html       # Card do número da NF
    │           ├── queries_card.html    # Card de consultas
    │           └── footer.html          # Rodapé
    │
    └── static/
        └── processor/
            ├── css/
            │   ├── main.css
            │   ├── processar.css
            │   ├── emitente.css
            │   ├── nota.css
            │   ├── upload.css
            │   └── queries.css
            └── js/
                ├── processar.js     # Lógica geral da página de processamento
                ├── emitente.js      # Preenchimento automático de dados do emitente via API
                ├── upload.js        # Controle do campo de upload
                └── queries.js       # Consultas dinâmicas
```

---

## Instalação e Configuração

### Pré-requisitos

- Python 3.10+
- pip

### Passo a passo

```bash
# 1. Clone o repositório
git clone <url-do-repositorio>
cd NFCOM_SINC

# 2. Crie e ative o ambiente virtual
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/macOS
source .venv/bin/activate

# 3. Instale as dependências
pip install django

# 4. Execute as migrations
python manage.py migrate

# 5. Inicie o servidor de desenvolvimento
python manage.py runserver
```

Acesse em: [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## Como Usar

1. Acesse a aplicação no navegador.
2. Navegue até a página **Processar**.
3. Selecione um **preset de estado** (ex: SP - São Paulo) — os campos do emitente serão preenchidos automaticamente.
4. Ajuste os dados do emitente se necessário.
5. Informe o **Número da NF** (máx. 9 dígitos, ex: `000000001`).
6. Faça o **upload** do arquivo XML de lote NF-COM.
7. Clique em **Processar** — o XML sincronizado será baixado automaticamente.

---

## Rotas da Aplicação

| Método | URL | View | Descrição |
|---|---|---|---|
| `GET` | `/` | `main` | Página inicial |
| `GET` | `/processar/` | `processar` | Exibe o formulário de processamento |
| `POST` | `/processar/` | `processar` | Processa o XML e retorna o arquivo |
| `GET` | `/api/preset/<nome>/` | `preset_json` | Retorna dados do emitente em JSON |
| `GET/POST` | `/admin/` | Django Admin | Painel administrativo |

---

## API

### `GET /api/preset/<nome>/`

Retorna os dados cadastrados de um emitente a partir do nome do estado.

**Exemplo de requisição:**
```
GET /api/preset/SP - São Paulo/
```

**Resposta (200 OK):**
```json
{
    "CNPJ": "02558157000162",
    "IE": "108383949112",
    "xNome": "Telefonica Brasil S/A",
    "xLgr": "Avenida Engenheiro Luiz Carlos Berrini, 1376",
    "nro": "",
    "xCpl": "",
    "xBairro": "Cidade Monções",
    "cMun": "3550308",
    "xMun": "São Paulo",
    "CEP": "04571936",
    "UF": "SP"
}
```

**Resposta (404 Not Found):**
```json
{
    "erro": "Preset não encontrado"
}
```

---

## Presets de Emitentes

Presets pré-configurados disponíveis em `processor/constants/presets.py`:

| Estado | Município | CNPJ |
|---|---|---|
| SP | São Paulo | 02558157000162 |
| AL | Maceió | 02558157001215 |
| PR | Londrina | 02558157051824 |

Todos os presets correspondem a filiais da **Telefônica Brasil S/A**.

Para adicionar um novo preset, edite o dicionário `ESTADOS_PRESET` em `processor/constants/presets.py`:

```python
"UF - Cidade": {
    "CNPJ": "...",
    "IE": "...",
    "xNome": "...",
    "xLgr": "...",
    "nro": "",
    "xCpl": "",
    "xBairro": "...",
    "cMun": "...",  # Código IBGE do município
    "xMun": "...",
    "CEP": "...",
    "UF": "..."
}
```

---

## Fluxo de Processamento XML

```
Arquivo XML recebido (loteNFCom)
        │
        ▼
Renomeia tag raiz: loteNFCom → loteSincNFCom
        │
        ▼
Para cada <NFComVivo> no lote:
  ├── Remove <infNFCom> existente (se houver)
  ├── Lê <billing> → extrai dt_geracao_fatura
  ├── Monta campos derivados:
  │     ├── dhRecbto  = dt_geracao + "T13:00:00+03:00"
  │     ├── dhEmi     = dt_geracao + "T15:00:00+03:00"
  │     ├── nProt     = nf + "1177777"
  │     ├── chNFCom   = cMun + "255815700016262ZZZ" + nf + "11777777771"
  │     └── qrCodNFCom = URL SVRS com chave de acesso
  ├── Cria elemento <infSincNFCom> com todos os campos
  ├── Adiciona <emit> com dados do emitente
  └── Insere <infSincNFCom> após <billing> no XML
        │
        ▼
Aplica indentação (pretty-print)
        │
        ▼
Serializa para string UTF-8
        │
        ▼
Ajusta declaração XML e tags self-closing
        │
        ▼
Retorna: (nome_arquivo_sinc, xml_string)
```

**Nomenclatura do arquivo de saída:**
- Se o arquivo original começa com `NFCOM_`, o prefixo é substituído por `NFCOM_SINC_`
- Caso contrário, o sufixo `_SINC` é adicionado ao nome

---

## Formulário

O `ProcessarXMLForm` (`processor/forms.py`) expõe os seguintes campos:

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---|---|
| `arquivo` | `FileField` | Sim | Arquivo XML de lote NF-COM |
| `nf` | `CharField` (máx. 9) | Sim | Número sequencial da NF |
| `preset` | `ChoiceField` | Sim | Estado para pré-preenchimento |
| `CNPJ` | `CharField` | Não | CNPJ do emitente |
| `IE` | `CharField` | Não | Inscrição Estadual |
| `xNome` | `CharField` | Não | Razão Social |
| `xLgr` | `CharField` | Não | Logradouro |
| `nro` | `CharField` | Não | Número do endereço |
| `xCpl` | `CharField` | Não | Complemento |
| `xBairro` | `CharField` | Não | Bairro |
| `cMun` | `CharField` | Não | Código IBGE do município |
| `xMun` | `CharField` | Não | Nome do município |
| `CEP` | `CharField` | Não | CEP |
| `UF` | `CharField` | Não | Sigla do estado |

Os campos do emitente são preenchidos automaticamente via JavaScript ao selecionar um preset, podendo ser editados manualmente antes do processamento.

---

## Deploy em Produção (Railway)

O projeto já está preparado para deploy no [Railway](https://railway.app):

- `requirements.txt` — dependências de produção (Django, Gunicorn, WhiteNoise, dj-database-url, psycopg2-binary, python-dotenv)
- `Procfile` — comandos de release (`migrate` + `collectstatic`) e start (`gunicorn`)
- `config/settings.py` — lê configurações sensíveis via variáveis de ambiente

### Variáveis de ambiente necessárias

| Variável | Descrição | Exemplo |
|---|---|---|
| `SECRET_KEY` | Chave secreta do Django | string aleatória forte |
| `DEBUG` | Deve ser `False` em produção | `False` |
| `ALLOWED_HOSTS` | Hosts permitidos, separados por vírgula | `meuapp.up.railway.app` |
| `CSRF_TRUSTED_ORIGINS` | Origens confiáveis para CSRF | `https://meuapp.up.railway.app` |
| `DATABASE_URL` | String de conexão do Postgres (gerado automaticamente ao adicionar o plugin Postgres no Railway) | `postgresql://...` |

> `RAILWAY_PUBLIC_DOMAIN` é definida automaticamente pelo Railway e já é adicionada a `ALLOWED_HOSTS`/`CSRF_TRUSTED_ORIGINS` pelo `settings.py`.

Use o arquivo [.env.example](.env.example) como referência para configurar as variáveis (localmente, copie para `.env`; no Railway, cadastre-as em **Variables**).

### Passo a passo no Railway

1. Suba o repositório para o GitHub.
2. No Railway, crie um novo projeto a partir do repositório (**New Project → Deploy from GitHub repo**).
3. Adicione o plugin **PostgreSQL** ao projeto — a variável `DATABASE_URL` é criada automaticamente.
4. Configure as demais variáveis de ambiente (`SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`) em **Variables**.
5. O Railway detecta o `Procfile` automaticamente:
   - **release**: roda `migrate` e `collectstatic`
   - **web**: inicia `gunicorn config.wsgi:application`
6. Após o primeiro deploy, gere um domínio público em **Settings → Networking → Generate Domain** e atualize `ALLOWED_HOSTS`/`CSRF_TRUSTED_ORIGINS` com o domínio gerado.

---

## Observações

- Em produção, `DEBUG` deve permanecer `False` e `SECRET_KEY` deve vir de variável de ambiente (já configurado em `config/settings.py`).
- Em produção, o banco padrão passa a ser **PostgreSQL** (via `DATABASE_URL`); localmente, sem essa variável, o SQLite continua sendo usado automaticamente.
- Arquivos estáticos são servidos via **WhiteNoise** em produção (`collectstatic` gera a pasta `staticfiles/`, ignorada pelo Git).
- Os valores de `chNFCom`, `nProt` e `qrCodNFCom` gerados são **simulados** para fins de teste/homologação.
- O `qrcode_service.py` está reservado para implementação futura.

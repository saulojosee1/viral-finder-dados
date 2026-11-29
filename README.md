# 🛢️ Viral Finder Dados

Robô que descobre **canais novos e vídeos em alta** no YouTube sobre **Engenharia de Dados e temas semelhantes** (Pipelines, Spark, Airflow, dbt, SQL, Python, DuckDB, Polars, Lakehouse, Carreira & Portfólio).

## Critérios

| Critério | Regra |
|---|---|
| Idade do canal | ≤ 180 dias desde a criação |
| Duração do vídeo | ≥ 5 minutos (`medium` + `long`) |
| Views mínimas | ≥ 15.000 views por vídeo |
| Velocidade | ≥ 500 views/dia desde a publicação |
| Idiomas | Português 🇧🇷 · English 🇺🇸 · Español 🇪🇸 |
| Formato | Tutoriais e explicações com ou sem rosto (exclui apenas jogos/Shorts) |
| Frequência | 2× por semana (segunda e quinta, 08h BRT) |

## Subnichos monitorados

- ⚙️ **Pipelines, Spark & Orquestração** (Airflow, dbt, PySpark, Kafka, Databricks, CDC)
- ☁️ **Cloud, Data Lakes & Lakehouse** (Snowflake, BigQuery, Iceberg, Delta Lake, Fabric, AWS/GCP/Azure)
- 🐍 **SQL, Python & Stack Moderna** (DuckDB, Polars, Modelagem Dimensional, Medallion, ETL/ELT)
- 💼 **Carreira, Portfólio & Mercado** (Roadmap, Projetos práticos, Vagas, Salários, Entrevistas)
- 🤖 **BI, Analytics & IA em Dados** (Power BI, Looker, Analytics Engineering, RAG, MLOps)

## Como usar

### Rodar localmente
```bash
# 1. Instalar dependências
pip install -r requirements.txt

# 2. Definir a chave da API
export YOUTUBE_API_KEY="sua_chave_aqui"

# 3. Rodar
python main.py

# 4. Abrir o relatório
open reports/index.html
```

### GitHub Actions (automático)
1. Crie o repositório `viral-finder-dados` na sua conta GitHub e faça `git push`
2. Vá em **Settings → Secrets and variables → Actions → New repository secret**
3. Nome: `YOUTUBE_API_KEY`, Valor: sua chave da YouTube Data API v3 (pode usar a mesma do `viral-finder`)
4. Habilite o GitHub Pages em **Settings → Pages → Source: GitHub Actions**
5. O robô roda automaticamente toda **segunda e quinta às 08h BRT** (dias alternados com o `viral-finder` para não dividir cota diária!)
6. Para rodar na hora: **Actions → 🛢️ Viral Finder Dados → Run workflow**

# GameCoinTracker

GameCoinTracker é um projeto de portfólio focado em Engenharia de Dados e ETL.
O objetivo é acompanhar preços de moedas virtuais de jogos online por meio de um
pipeline de dados inspirado em ambientes de produção.

No estado atual, o projeto está em documentação e planejamento. Ainda não há
código de ETL, schema de banco de dados, infraestrutura, testes ou automação
implementados.

## Problema

Moedas virtuais são comuns em jogos online, mas seus preços podem variar entre
mercados, períodos e fontes de dados. Acompanhar esses valores manualmente é uma
tarefa repetitiva, difícil de auditar e pouco escalável.

O GameCoinTracker usará esse domínio para explorar como um pipeline de dados pode
coletar, organizar, validar e preparar informações para análise.

## Motivação

O principal objetivo do projeto é aprendizado. Ele foi pensado para praticar e
demonstrar conceitos profissionais de Engenharia de Dados, incluindo:

- desenho de pipelines ETL;
- modelagem de dados;
- arquitetura Medallion;
- integração com banco de dados;
- testes e validação;
- documentação técnica;
- desenvolvimento Python sustentável;
- boas práticas de engenharia.

## Arquitetura em Alto Nível

A arquitetura planejada segue o padrão Medallion:

```mermaid
flowchart LR
    A[Fontes de dados] --> B[Camada Bronze]
    B --> C[Camada Silver]
    C --> D[Camada Gold]
    D --> E[Análises / Dashboard]
```

## Fluxo Bronze -> Silver -> Gold

| Camada | Finalidade | Responsabilidade planejada |
| --- | --- | --- |
| Bronze | Dados brutos | Armazenar os dados extraídos o mais próximo possível do formato da fonte. |
| Silver | Dados tratados | Validar, tipar, normalizar e padronizar registros. |
| Gold | Dados analíticos | Produzir agregações, KPIs e datasets prontos para dashboard. |

## Stack Planejada

A stack alvo do projeto é:

- Python 3.13+
- Pandas
- NumPy
- PostgreSQL
- SQLAlchemy
- Alembic
- Requests
- BeautifulSoup
- Playwright, apenas quando necessário
- Pydantic v2
- Plotly
- Streamlit
- Pytest
- Ruff
- Black
- Mypy
- Docker
- Docker Compose
- GitHub Actions

Essas tecnologias fazem parte do planejamento, mas ainda não estão todas
implementadas no estado atual do projeto.

## Estrutura Inicial do Projeto

```text
GameCoinTracker/
├── docs/
│   ├── architecture.md
│   ├── data-sources.md
│   └── project-scope.md
├── .gitignore
├── LICENSE
└── README.md
```

## Roadmap Resumido

| Etapa | Foco | Status |
| --- | --- | --- |
| 0 | Documentação e planejamento do projeto | Em andamento |
| 1 | Estrutura inicial do projeto Python e ferramentas | Planejada |
| 2 | Avaliação de fontes e protótipo de extração | Planejada |
| 3 | Implementação da camada Bronze | Planejada |
| 4 | Validação e normalização na camada Silver | Planejada |
| 5 | Datasets analíticos na camada Gold | Planejada |
| 6 | Dashboard e relatórios | Planejada |
| 7 | Automação, CI e suporte a deployment | Planejada |

## Objetivos de Aprendizado

- Entender como sistemas ETL são planejados antes da implementação.
- Praticar a separação entre dados brutos, tratados e analíticos.
- Aprender como documentação apoia manutenção e decisões arquiteturais.
- Construir um projeto de portfólio de forma incremental e validável.
- Aplicar práticas de engenharia usadas em projetos reais de dados.

## Licença

Este projeto está licenciado sob a licença MIT. Consulte [LICENSE](LICENSE) para
mais detalhes.

# Arquitetura

## Visão Geral

GameCoinTracker é planejado como um projeto ETL baseado em Medallion
Architecture. O pipeline separará dados brutos, dados tratados e datasets
analíticos em camadas distintas.

Este documento descreve a arquitetura pretendida para o estado atual do projeto.
Ainda não há código de pipeline, schema de banco de dados ou infraestrutura de
execução implementados.

## Current Architecture Status

As camadas Bronze, Silver e Gold já foram definidas na estrutura inicial do
projeto. Ainda não existe implementação do pipeline ETL.

A infraestrutura de configuração da aplicação foi implementada. A próxima etapa
será logging e observabilidade inicial.

## Configuration Strategy

O projeto utiliza `pydantic-settings` para organizar configurações da aplicação
de forma tipada e preparada para múltiplos ambientes.

A classe `ApplicationSettings` foi implementada como ponto central para carregar
e validar configurações da aplicação. Os ambientes permitidos são:

- `development`;
- `test`;
- `production`.

As variáveis de ambiente utilizam o prefixo `GAMECOINTRACKER_`. Configurações
locais podem ser carregadas por meio de um arquivo `.env`, que não deve ser
versionado. O arquivo `.env.example` documenta as variáveis disponíveis sem
expor valores sensíveis.

A validação segue o princípio de fail fast: configurações inválidas devem ser
identificadas durante a inicialização da aplicação, antes que processos de ETL,
integrações externas ou operações de dados sejam executados.

Configurações específicas de banco de dados, HTTP, pipeline e logging serão
adicionadas somente quando houver requisitos concretos para cada domínio.

## Fluxo ETL

```mermaid
flowchart TD
    A[Fonte externa de dados] --> B[Extração]
    B --> C[Camada Bronze]
    C --> D[Transformação e validação]
    D --> E[Camada Silver]
    E --> F[Agregação e modelagem]
    F --> G[Camada Gold]
    G --> H[Análises ou Dashboard]
```

O fluxo ETL planejado é:

1. Extrair dados de preços a partir das fontes selecionadas.
2. Armazenar os dados brutos na camada Bronze.
3. Limpar, validar, tipar e normalizar registros na camada Silver.
4. Construir datasets analíticos e KPIs na camada Gold.
5. Expor dados da camada Gold para relatórios ou dashboards.

## Medallion Architecture

Medallion Architecture organiza os dados por nível de refinamento. Cada camada
possui uma responsabilidade clara e evita misturar preocupações de ingestão bruta
com regras analíticas.

```mermaid
flowchart LR
    Bronze[Bronze<br/>Bruta e auditável]
    Silver[Silver<br/>Limpa e validada]
    Gold[Gold<br/>Analítica e pronta para uso]

    Bronze --> Silver --> Gold
```

## Dependency boundaries

As dependências conceituais devem seguir o fluxo Bronze → Silver → Gold.

- Bronze é responsável por extrair e preservar dados próximos ao formato original
  da fonte, incluindo informações úteis para auditoria.
- Silver é responsável por validar, limpar, tipar, deduplicar e padronizar dados
  recebidos da Bronze.
- Gold é responsável por produzir datasets analíticos e indicadores a partir de
  dados tratados da Silver.
- Gold não deve depender de detalhes específicos da extração, como scraping,
  seletores HTML, formato bruto de resposta ou implementação das fontes externas.
- Componentes compartilhados só devem ser movidos para `common` quando forem
  realmente utilizados por mais de uma parte da aplicação.
- Configurações devem ficar em `config`, sem credenciais ou segredos definidos
  diretamente no código.

## Bronze Layer

A camada Bronze conterá os dados brutos extraídos.

Responsabilidades planejadas:

- preservar informações da fonte o mais próximo possível do formato original;
- apoiar auditoria e reprocessamento;
- armazenar metadados de extração, como nome da fonte e timestamp;
- evitar aplicação de regras de negócio.

Exemplos de possíveis dados Bronze:

- respostas brutas de APIs;
- resultados brutos de extração HTML;
- registros de preços antes da normalização.

## Silver Layer

A camada Silver conterá dados limpos e validados.

Responsabilidades planejadas:

- aplicar validação de schema;
- converter campos para tipos adequados;
- normalizar nomes, timestamps, moedas e valores numéricos;
- remover ou sinalizar registros inválidos;
- preparar dados para regras de negócio.

Exemplos de possíveis dados Silver:

- identificadores padronizados de jogos;
- nomes normalizados de moedas virtuais;
- valores de preço tipados;
- timestamps de coleta válidos.

## Gold Layer

A camada Gold conterá datasets analíticos.

Responsabilidades planejadas:

- criar tabelas prontas para dashboard;
- produzir agregações e KPIs;
- apoiar análise de tendências;
- esconder complexidades específicas das fontes dos consumidores analíticos.

Exemplos de possíveis dados Gold:

- preço médio por jogo e dia;
- variação de preço ao longo do tempo;
- preço mais recente disponível por moeda;
- métricas de comparação entre mercados.

## Responsabilidades por Camada

| Responsabilidade | Bronze | Silver | Gold |
| --- | --- | --- | --- |
| Preservação de dados brutos | Sim | Não | Não |
| Validação de schema | Mínima | Sim | Sim |
| Regras de negócio | Não | Limitada | Sim |
| Agregação analítica | Não | Não | Sim |
| Consumo por dashboard | Não | Possível | Principal |
| Suporte a reprocessamento | Principal | Secundário | Secundário |

## Possíveis Evoluções Futuras

Evoluções arquiteturais futuras podem incluir:

- schemas PostgreSQL para cada camada Medallion;
- modelos SQLAlchemy e migrações com Alembic;
- extração incremental;
- verificações de qualidade de dados;
- execução agendada do pipeline;
- serviços locais com Docker;
- GitHub Actions para validação automatizada;
- dashboard Streamlit baseado em datasets Gold.

Essas são possibilidades arquiteturais, não funcionalidades implementadas no
estado atual.

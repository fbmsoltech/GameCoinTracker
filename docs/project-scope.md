# Escopo do Projeto

## Objetivo

GameCoinTracker é um projeto de portfólio em Engenharia de Dados que irá modelar
um pipeline ETL para acompanhar preços de moedas virtuais de jogos online.

O objetivo desta etapa inicial foi definir o escopo do projeto, documentar a
arquitetura pretendida e preparar a estrutura inicial da aplicação.

## Domínio do Problema

Jogos online frequentemente possuem moedas virtuais usadas em trocas, assinaturas,
itens, serviços ou progressão dentro do jogo. Esses valores podem mudar ao longo
do tempo conforme mercado, atualizações do jogo, disponibilidade e plataformas de
negociação.

O projeto usará esse domínio para praticar extração, validação, armazenamento,
transformação e modelagem analítica de dados.

## Possíveis Usuários

| Usuário | Interesse |
| --- | --- |
| Autor do projeto | Praticar Python, ETL, modelagem de dados e fluxos profissionais. |
| Analistas ou observadores de mercados de jogos | Explorar tendências históricas quando as camadas analíticas existirem. |

## Escopo do MVP

O MVP planejado inclui:

- seleção e documentação de uma ou mais fontes de dados;
- extração de dados brutos de preços para uma camada Bronze;
- validação e normalização em uma camada Silver;
- criação de datasets analíticos simples em uma camada Gold;
- visualização ou relatório básico dos preços acompanhados;
- testes para lógicas relevantes de transformação e validação;
- documentação da arquitetura e das decisões do projeto.

## Funcionalidades Futuras

Possíveis evoluções incluem:

- múltiplas fontes de moedas virtuais;
- análise histórica de tendências;
- alertas de variação de preço;
- filtros por jogo, moeda, mercado e data;
- execuções agendadas;
- CI com testes, formatação, tipagem e lint;
- ambiente local conteinerizado com Docker Compose.

## Limitações Atuais

No estado atual:

- nenhuma fonte de dados foi selecionada;
- não existe código de extração;
- não existe schema de banco de dados;
- não existem tabelas Bronze, Silver ou Gold;
- não existe dashboard;
- não existem testes ou pipeline de CI;
- a estrutura `src`, o gerenciamento com `uv`, as ferramentas Black, Ruff e MyPy
  e a configuração básica da aplicação já foram configurados.

## Roadmap

| Fase | Foco | Status |
| --- | --- | --- |
| 0 | Documentação e planejamento do projeto | ✅ Concluída |
| 1 | Estrutura inicial do projeto Python e ferramentas | ✅ Concluída |
| 2 | Configuração da aplicação | ✅ Concluída |
| Próxima | Logging e observabilidade inicial | 🔄 Próxima fase |
| 4 | Implementação da camada Bronze | Planejada |
| 5 | Validação e normalização na camada Silver | Planejada |
| 6 | Datasets analíticos na camada Gold | Planejada |
| 7 | Dashboard e relatórios | Planejada |
| 8 | Automação, CI e suporte a deployment | Planejada |

## Critérios de Sucesso

A etapa inicial será considerada bem-sucedida quando:

- o objetivo do projeto estiver claramente documentado;
- o escopo do MVP estiver explícito e realista;
- as limitações atuais estiverem declaradas com clareza;
- a arquitetura planejada estiver documentada em alto nível;
- os critérios para avaliação de fontes de dados estiverem disponíveis;
- nenhuma funcionalidade inexistente estiver documentada como concluída.

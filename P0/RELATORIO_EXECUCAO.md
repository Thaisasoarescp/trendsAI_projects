# Relatório de execução

## Nível básico

A primeira etapa do projeto consistiu na definição do tema, no planejamento da arquitetura, na escolha das ferramentas e no desenvolvimento de uma aplicação básica capaz de estabelecer a comunicação entre o usuário e o LLM, recebendo uma pergunta e retornando uma resposta.

O tema escolhido foi o desenvolvimento de um agente de Inteligência Artificial para auxiliar mulheres em situação de vulnerabilidade, oferecendo informações e orientações sobre quais medidas tomar.

Para isso, foi escolhido o **Devel**, um LLM institucional disponibilizado aos estudantes para o desenvolvimento de projetos. Como o modelo funciona na infraestrutura da instituição e seu acesso é restrito às aplicações executadas no ambiente institucional, foi necessário desenvolver uma aplicação própria e prepará-la para execução em um container Docker.

Essa etapa envolveu a instalação e configuração do Docker, o desenvolvimento do código da aplicação, a construção da imagem do container, a geração do arquivo `.tar` e seu envio para execução no servidor institucional.

Para estruturar o desenvolvimento, foram realizadas as seguintes configurações:

- **Ambiente virtual:** criação de um ambiente `.venv`, utilizando Python 3.11.5, para isolar as dependências do projeto.
- **Bibliotecas:** instalação das bibliotecas auxiliares necessárias para o funcionamento da aplicação, documentadas no arquivo `requirements.txt`.
- **Variáveis de ambiente:** criação de configurações externas, exemplificadas no arquivo `.env.example`, para separar parâmetros de execução do código-fonte.
- **Interface:** desenvolvimento do arquivo `app.py`, responsável pela interface de comunicação entre o usuário e o assistente.
- **Integração com o LLM:** desenvolvimento do arquivo `client.py`, responsável por estabelecer a conexão com o modelo institucional utilizando a biblioteca `openai`.

Ao final dessa etapa, foi estabelecida a estrutura básica da aplicação, permitindo a comunicação entre a interface desenvolvida e o modelo de linguagem institucional.

### Algumas dificuldades obtidas nessa etapa: 

Dificuldade de identificação de erros na comunicação com o LLM, a primeira tentativa foi a criação de uma versão que se comunicava via prompt no CMD, porém a plataforma só fornecia arquivos de log com algumas definições de erros. Foi resolvido com a criação de interface com biblioteca gradio e com as definições das variáveis não só no arquivo mas na plataforma também.


## Nível intermediário

Com a comunicação entre a aplicação e o LLM estabelecida, a etapa intermediária teve como objetivo aprimorar o funcionamento da aplicação por meio da implementação de validações, tratamento de erros e melhoria da experiência do usuário.

Foram definidos cenários de falha e mecanismos para apresentar mensagens de erro de maneira clara e compreensível, evitando que problemas técnicos fossem exibidos diretamente ao usuário.

Uma parte das validações passou a ocorrer antes do envio da mensagem ao LLM. Para isso, foram estabelecidos critérios para identificar mensagens vazias e mensagens que não apresentassem relação com a finalidade do agente. No caso das mensagens fora do escopo, foi criada uma lista de palavras-chave relacionadas aos temas abordados pelo ELAS INDEPENDENTES. A mensagem precisa apresentar ao menos um desses termos para prosseguir para a etapa de comunicação com o modelo. Essa abordagem funciona como um filtro preliminar, com possibilidade de ampliação e aprimoramento em etapas futuras.

Também foram considerados erros relacionados à comunicação com o LLM e à infraestrutura da aplicação. Para esses casos, foram utilizados mecanismos de tratamento de exceções disponibilizados pela biblioteca `openai`, permitindo identificar diferentes situações de falha e retornar mensagens mais adequadas ao usuário. Foram utilizados: AuthenticationError, PermissionDeniedError, APITimeoutError, APIConnectionError, RateLimitError, InternalServerError e APIStatusError. 

Além das validações implementadas diretamente no código, foram utilizadas instruções complementares (*prompts*) para orientar o comportamento do modelo, contribuindo para padronizar as respostas e melhorar a condução da interação.

Dessa forma, o nível intermediário ampliou o controle sobre as entradas recebidas, o tratamento de falhas e a previsibilidade do comportamento da aplicação.


## Nível Avançado

Durante o final foram preparadas as formas de proteger credenciais, chaves e dados sensíveis através do .gitignore. Foram preparadas as documentações das etapas. 

## Testes e resultados

| Teste | Entrada | Resultado esperado | Resultado obtido
|---|---|---|---|
| Mensagem sem contexto | ola | Sua mensagem está fora dos parâmentros de análise... | Sua mensagem está fora dos parâmentros de análise...|
| Erro de LLM Servidor | Sofro agressão, como posso me defender? | Erro retornado pelo servidor: HTTP 404 | Erro retornado pelo servidor: HTTP 404 |
| Serviço de LLM Indisponível | Sofro agressão, como posso me defender? | O serviço do modelo está temporariamente indisponível | O serviço do modelo está temporariamente indisponível |
| Mensagem Vazia |  | Erro: Mensagem vazia. Por favor, digite uma mensagem. | Erro: Mensagem vazia. Por favor, digite uma mensagem. |

Também foi realizada um teste de mensagem enviada com prompt e sem prompt guia, percebe-se uma mudança significativa no conteúdo, excluindo-se mensagens desnecessárias e sem fundamento jurídico.

## Limitações e melhorias

Durante o desenvolvimento, uma parcela significativa do tempo foi dedicada às tentativas de estabelecer a comunicação entre o Prompt de Comando do Windows e o LLM institucional. Essa abordagem apresentou dificuldades e não trouxe os resultados esperados.

Uma das principais limitações encontradas foi a dificuldade de identificar e diagnosticar os erros durante a comunicação. O ambiente disponibilizava informações limitadas por meio dos logs, dificultando a compreensão da origem das falhas e tornando o processo de depuração pouco eficiente.

Essa experiência evidenciou a importância de estabelecer alternativas durante o desenvolvimento. Quando uma abordagem permanece estagnada e não apresenta avanços significativos, é importante avaliar outras possibilidades, evitando concentrar esforços excessivos em uma solução que não está produzindo resultados. Nesse contexto, a adoção de uma interface por meio do Gradio representou uma alternativa para dar continuidade ao projeto.

Como melhoria futura, pretende-se implementar uma base de conhecimento contendo informações sobre legislação, direitos das mulheres, definições das diferentes formas de violência e orientações de órgãos oficiais. Essa base poderá ser integrada à aplicação por meio de uma arquitetura RAG (*Retrieval-Augmented Generation*), permitindo que o LLM consulte documentos de referência antes de elaborar suas respostas.

A implementação dessa melhoria poderá aumentar a fundamentação das respostas, reduzir a dependência exclusiva do conhecimento prévio do modelo e proporcionar orientações mais contextualizadas e alinhadas às fontes oficiais.

## Uso de IA no processo de desenvolvimento

Durante o processo foi utilizado o Chat GPT como auxiliar no desenvolvimento, principalmente para auxiliar na escrita de relatórios e de identificação de erros que foram expressos pela plataforma e no código. Porém, não tenho registro das interações que foram realizadas. Também utilizei em tarefas braçais, como por exemplo: pedi para passar o prompt em uma linha só e sem espaçamentos.

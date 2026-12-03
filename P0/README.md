# ELAS INDEPENDENTES 🌷
### Assistente de orientação informativa sobre os direitos das mulheres no Brasil

## 1. Apresentação do projeto

O **ELAS INDEPENDENTES** é um projeto de tecnologia que utiliza Inteligência Artificial e Processamento de Linguagem Natural (PLN) para oferecer orientação informativa a mulheres que desejam compreender melhor seus direitos, identificar possíveis situações de violência doméstica e familiar e conhecer os canais oficiais de apoio e proteção disponíveis no Brasil.
A proposta consiste no desenvolvimento de um assistente virtual conversacional baseado em um Large Language Model (LLM), capaz de interpretar mensagens escritas em linguagem natural, identificar os principais assuntos apresentados pela usuária e fornecer informações iniciais de maneira acolhedora, clara, objetiva e responsável. Esse projeto é inicial e possui limitações, faz parte de uma trilha de capacitação em agentes de IA e é o projeto básico, portanto não inclui processos mais avançados e deixa aberta a possibilidade para melhorias.

## 2. Problema e justificativa 👩

A violência contra a mulher é um problema social que pode se manifestar de diferentes maneiras, nem sempre evidentes para quem vivencia a situação.Embora a violência física seja uma de suas manifestações mais conhecidas, existem outras formas de violência, como a psicológica, sexual, patrimonial e moral. Nem sempre as vítimas tem acesso às informações adequadas e ficam de mãos atadas para agir.Nesse contexto, o ELAS INDEPENDENTES propõe utilizar Inteligência Artificial Generativa para fornecer mensagens informativas e auxiliar a vítima na procura por ajuda. Esse é o projeto inicial, a ideia é realizar outras técnicas como RAG para aumentar a capacidade informativa do agente e evoluir em futuros projetos.

## 3. Objetivo geral 🎯

Desenvolver um assistente virtual baseado em um modelo de linguagem de grande escala (LLM) para oferecer orientação informativa sobre os direitos das mulheres no Brasil, contribuindo para a identificação preliminar de possíveis situações de violência doméstica e familiar e para a divulgação de canais oficiais de apoio e proteção.

## 4. Funcionamento do sistema

O ELAS INDEPENDENTES utiliza uma arquitetura baseada em aplicação Python, interface conversacional e comunicação com um modelo de linguagem de grande escala.

## 5. Arquitetura tecnológica 🛠️

O projeto utiliza tecnologias de desenvolvimento de aplicações Python (3.11.5) e integração com modelos de linguagem. Para o modelo de linguagem foi utilizado um LLM da instituição. Bibliotecas: gradio 6.32.0, openai 3.50.0 e os. As bibliotecas estão listadas no requirements.txt. Para os testes em ambiente institucional, foi necessária a utilização do docker, criação de um conteiner e envio para a execução no ambiente da instituição. Para um funcionamento mais responsável, é fornecido um prompt guia para o LLM orientado sobre tipos de informações a serem compartilhadas, responsabilidade associada às informações fornecidas e detalhes a serem omitidos como orientação jurídica, que deve ser fornecida por um profissional responsável.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

![Gradio](https://img.shields.io/badge/Gradio-F97316?style=for-the-badge&logo=gradio&logoColor=white)

![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

![AI](https://img.shields.io/badge/Generative_AI-8A2BE2?style=for-the-badge)

## 🚀 Possibilidades de evolução

A ideia é utilizar RAG com legislação específica e fornecer às mulheres um guia de como procurar ajuda, contendo passo a passo as medidas a serem tomadas.






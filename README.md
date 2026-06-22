# PetCare AI - Sistema Inteligente para Clínicas Veterinárias

Este é um projeto de estudo desenvolvido durante o workshop **Arcane 4** promovido pela **Pythonando**. O objetivo principal é construir um sistema inteligente de prontuário e assistência para clínicas veterinárias, integrando agentes autônomos, inteligência artificial generativa, banco de dados vetorial e automação de canais de comunicação.

---

## 🎯 Objetivos do Projeto

O PetCare AI foi concebido para automatizar tarefas operacionais e otimizar o tempo de médicos veterinários por meio de inteligência artificial, oferecendo:
1. **Triagem Rápida:** Classificação de risco e estado de urgência do paciente com base em parâmetros vitais.
2. **Transcrição de Consultas:** Conversão automática de áudios/vídeos de consultas gravadas em texto estruturado.
3. **Análise de Exames:** Leitura de laudos em PDF e extração inteligente de diagnósticos por meio de OCR avançado.
4. **Base de Conhecimento RAG (Retrieval-Augmented Generation):** Busca semântica em todo o histórico de consultas e exames de cada paciente para auxiliar o diagnóstico médico.
5. **Secretária Virtual Autônoma:** Integração com calendário para agendamento automático de consultas.
6. **Integração Omni-channel:** Comunicação automatizada via WhatsApp.

---

## 🚀 Tecnologias Utilizadas

O ecossistema do projeto baseia-se em tecnologias modernas de IA e desenvolvimento web:
* **Django (Python):** Framework web para a estrutura de backend, painel administrativo e gerência de dados do sistema.
* **Agno (antigo Phidata):** Framework de orquestração de agentes para construir assistentes autônomos equipados com ferramentas (Tools) e memória persistente em banco SQLite.
* **LangChain & LangChain Google GenAI:** Utilizados para cadeias estruturadas de processamento (`with_structured_output`) na geração de resumos e análise de exames.
* **Google Gemini API:** Utilização dos modelos `gemini-3.1-flash-lite` (raciocínio, estruturação e transcrição) e `gemini-embedding-001` (geração de embeddings vetoriais).
* **LanceDB:** Banco de dados vetorial leve em disco (armazenado na pasta `lancedb`) para a persistência e busca semântica em tempo de RAG.
* **Docling:** Ferramenta avançada de OCR e conversão de documentos para transformar laudos em formato PDF para Markdown legível por LLMs.
* **Evolution API & Docker:** API de integração de WhatsApp rodando em container Docker.
* **Google Calendar API:** Ferramenta integrada ao agente de secretaria para agendamento de reuniões e consultas.

---

## 💡 Principais Diferenciais e Ajustes de Implementação

### 1. Migração e Integração 100% Gratuita com Google Gemini
Diferente do projeto original que utilizava chaves pagas da OpenAI (com custo por chamada e limites severos para contas de teste), este projeto foi totalmente migrado para a API do **Google Gemini**. 
* Toda a engenharia de prompts e geração de embeddings utiliza o **limite gratuito de requisições diárias (Free Tier)** da Google AI Studio.
* O modelo escolhido foi o `gemini-3.1-flash-lite` devido ao seu tempo de resposta rápido, excelente precisão em tarefas de estruturação JSON e compatibilidade com ferramentas de RAG.

### 2. Transcrição de Áudio com a File API do Gemini
A API de transcrição utiliza o sistema de gerenciamento de arquivos nativo do novo SDK `google-genai`. Em vez de fazer streaming síncrono que poderia estourar limites de payload, o arquivo de vídeo/áudio da consulta é carregado temporariamente na nuvem da Google, processado de forma assíncrona até estar `ACTIVE`, transcrito e em seguida removido de forma segura.

### 3. Integração WhatsApp local e Simulação de Servidor
Para testes locais, o ambiente foi configurado utilizando **Portainer** e **Docker Desktop** para instanciar e gerenciar uma infraestrutura de microsserviços completa, simulando um servidor real de produção. A stack inclui:
* **Evolution API:** Gerenciamento de conexões e mensagens de WhatsApp.
* **PostgreSQL & Redis:** Banco de dados relacional e cache/fila necessários para dar suporte à API de mensageria.
* **Optimistic Hofstadter (ou container equivalente de suporte):** Utilizado no ecossistema local do Docker.
Dessa forma, o projeto Python comunica-se localmente com uma rede simulada e robusta de serviços idêntica ao ambiente produtivo em nuvem.

---

## 📸 Demonstração do Sistema

Abaixo, imagens da interface do sistema mostrando o fluxo completo:

### 1. Tela de Login e Acesso
![Tela de Login](./assets/Petcare-login.png)

### 2. Prontuário do Paciente e Análise de Consultas/Exames
![Prontuário e Consultas](./assets/Petcare-consulta.png)

### 3. Chatbot Integrado com Contexto de RAG e Histórico
![Chat RAG](./assets/Petcare-Chat.png)

---

---

## 🎓 Conclusão e Aprendizados do Projeto

O desenvolvimento deste projeto de estudo proporcionou aprendizados práticos fundamentais na construção de aplicações que utilizam IA Generativa:

* **Frameworks de Agentes vs. Chains Estruturadas:** Para fins didáticos e de experimentação durante o workshop, optou-se por utilizar **LangChain** (para cadeias de sumarização e OCR estruturado com Pydantic) e **Agno** (para a orquestração dos assistentes e da base de RAG) trabalhando em paralelo. Na prática e em um ambiente real de **produção**, recomenda-se padronizar a aplicação utilizando apenas um destes frameworks para evitar redundância de dependências, simplificar a manutenção do código e otimizar a performance.
* **Consumo Inteligente de APIs Gratuitas:** A migração para a API do Google Gemini provou ser uma alternativa altamente viável e sem custos para as etapas de desenvolvimento, prototipação e estudo, operando confortavelmente dentro dos limites diários gratuitos oferecidos.
* **Orquestração de Infraestrutura Local:** O uso do Portainer e Docker Desktop na gestão de banco relacional (PostgreSQL), armazenamento em cache (Redis) e mensageria (Evolution API) mostrou a importância de estruturar redes e serviços independentes que refletem cenários reais de deploy, facilitando testes locais rápidos e seguros.
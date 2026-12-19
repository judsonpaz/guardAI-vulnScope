# GuardAI_VulnScope — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

Projeto desenvolvido para o desafio **GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades**, parte do **Bootcamp Santander Cibersegurança do Zero à Prática** (DIO).

## Sobre a Especialização
O **guardAI_vulnScope** foi especializado para atuar como um consultor de **AppSec e Cibersegurança Defensiva**. Em vez de entregar respostas prontas ou comandos genéricos logo na primeira mensagem, o agente:
1. **Investiga o contexto** do ambiente (laboratório vs. produção, exposição à internet, dados envolvidos) antes de sugerir ações;
2. **Classifica o risco de forma padronizada**, avaliando **Impacto** (com base na Tríade CIA), **Probabilidade** e **Severidade**;
3. **Mapeia vulnerabilidades** utilizando referências do mercado (**CWE** e **MITRE ATT&CK**);
4. **Orienta a correção segura** e realiza a **revalidação** após a mitigação do código.

## Arquivos Criados e Alterados
- `skills/vulnerability-analysis/SKILL.md`: Roteiro estruturado com regras defensivas, etapa obrigatória de coleta de contexto, matriz de avaliação de risco e guia de mitigação.
- `skills/vulnerability-analysis/README.md`: Documentação explicando o propósito, acionamento e formato de saída da skill.
- `agent/knowledge/security-basics.md`: Base de conhecimento com os conceitos de vulnerabilidade, ameaça, risco, Tríade CIA (Confidencialidade, Integridade e Disponibilidade) e boas práticas defensivas.
- `agent/persona.md`: Atualização da persona do agente para adotar postura investigativa, cautelosa e orientada a riscos.
- `AGENTS.md`: Adição da skill `vulnerability-analysis` na tabela de roteamento de habilidades do agente.
- `app.py`: Aplicação Python de exemplo utilizada para testar a detecção de SQL Injection e validar a correção via consultas parametrizadas.

## Melhoria Implementada
- **Padronização de Diagnóstico de Risco:** Todas as análises seguem uma estrutura fixa com classificação explícita de **Impacto**, **Probabilidade** e **Severidade**, permitindo comparar cenários de forma consistente.
- **Ciclo de Validação Pós-Correção:** Fluxo preparado para reavaliar o código após a mitigação e confirmar o encerramento da vulnerabilidade.

## Como Executar no Harness (Hermes)
1. Clone este repositório e entre na pasta raiz do projeto:

   git clone [https://github.com/judsonpaz/guardAI-vulnscope]

Certifique-se de que o Hermes está instalado e configurado conforme a documentação oficial do repositório base.

Com o terminal aberto na pasta raiz do projeto, inicie o agente digite: hermes

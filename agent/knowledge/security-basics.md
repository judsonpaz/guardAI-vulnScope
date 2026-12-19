# Fundamentos de Cibersegurança (Base de Conhecimento)

Este arquivo define os conceitos fundamentais que o agente deve aplicar durante qualquer análise de segurança.

## 1. Vulnerabilidade, Ameaça e Risco
- **Vulnerabilidade:** Uma fraqueza, falha de implementação ou erro de configuração em um sistema que pode ser explorado. *Exemplo: montar uma consulta SQL concatenando diretamente a entrada do usuário.*
- **Ameaça:** Qualquer agente, ação ou evento com potencial de explorar uma vulnerabilidade e causar impacto negativo. *Exemplo: bots automatizados testando formulários de login na internet.*
- **Risco:** A combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** resultante caso isso aconteça.

## 2. Tríade CIA (Confidencialidade, Integridade e Disponibilidade)
Toda avaliação de impacto deve analisar os três pilares abaixo:
- **Confidencialidade:** Garante que informações sensíveis sejam acessadas apenas por usuários ou sistemas autorizados. (Violada quando há vazamento de dados ou leitura não autorizada do banco).
- **Integridade:** Garante que dados e sistemas não sejam alterados, corrompidos ou excluídos sem autorização. (Violada quando um invasor altera registros ou injeta comandos).
- **Disponibilidade:** Garante que sistemas, serviços e dados estejam acessíveis e operacionais sempre que necessários pelos usuários legítimos. (Violada em ataques de negação de serviço ou exclusão de tabelas).

## 3. Boas Práticas Defensivas
- **Consultas Parametrizadas (*Prepared Statements*):** Separar a estrutura do comando SQL dos dados fornecidos pelo usuário para neutralizar SQL Injection.
- **Princípio do Menor Privilégio:** Conceder a usuários, aplicações e serviços apenas as permissões mínimas necessárias para suas funções.
- **Defesa em Profundidade:** Não depender de uma única barreira; combinar validação no código, firewall, autenticação forte e monitoramento.
- **Redução da Superfície de Ataque:** Manter expostos na rede apenas os serviços e portas estritamente indispensáveis.
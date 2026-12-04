# Relatório de Segurança – Biblioteca Digital

## 1. Ferramentas utilizadas

- **SAST:** Bandit 1.9.4.
- **DAST:** OWASP ZAP 2.17.1.
- **Data das análises:** 03 e 04 de dezembro de 2026.

## 2. Análise estática – Bandit

Foi realizada uma análise estática do código Python da aplicação utilizando o Bandit.

Resultados:
- Linhas analisadas: 596.
- Problemas identificados: 0.
- Arquivos ignorados: 0.
- Problemas de severidade alta, média ou baixa: 0.

O resultado foi "No issues identified", indicando que a ferramenta não identificou problemas de segurança no código analisado.

Relatório salvo em: `docs/relatorio-bandit.txt`.

## 3. Análise dinâmica – OWASP ZAP

Foi utilizada a ferramenta OWASP ZAP 2.17.1 para analisar a aplicação publicada:

https://alicesa.pythonanywhere.com

A análise foi realizada em 03/12/2026 e interrompida manualmente em 86% de progresso.

Durante a execução:
- Foram realizadas 49.631 solicitações.
- Foram identificados 4 novos alertas durante a varredura.
- O relatório gerado apresentou estatísticas de respostas HTTP, incluindo 46% de respostas com status 5xx e 2% de falhas de rede.

Como a análise foi interrompida antes da conclusão, os resultados não representam uma varredura completa. A ausência de alertas no resumo do relatório parcial não comprova a ausência de vulnerabilidades.

## 4. Correções de segurança realizadas

Foram realizadas melhorias na configuração da aplicação:
- Desativação do modo DEBUG em produção.
- Configuração de ALLOWED_HOSTS.
- Configuração de CSRF_TRUSTED_ORIGINS.
- Configuração do cabeçalho Content Security Policy (CSP).
- Configuração de cookies CSRF com HttpOnly.
- Armazenamento da SECRET_KEY por variável de ambiente no ambiente de produção.

## 5. Limitações e riscos pendentes

A análise dinâmica precisa ser concluída para permitir uma avaliação mais completa das vulnerabilidades da aplicação.

Os alertas encontrados na análise anterior do ambiente local também precisam ser avaliados individualmente, considerando possíveis falsos positivos e a aplicação das correções.

As respostas HTTP 5xx observadas no relatório parcial também precisam ser investigadas.

## 6. Conclusão

A análise estática realizada pelo Bandit não identificou problemas de segurança nas linhas de código analisadas.

A análise dinâmica do OWASP ZAP permitiu identificar informações sobre o comportamento da aplicação publicada, mas foi interrompida antes de sua conclusão.

Foram implementadas melhorias de segurança na configuração do Django e os resultados obtidos foram registrados para documentação e acompanhamento.
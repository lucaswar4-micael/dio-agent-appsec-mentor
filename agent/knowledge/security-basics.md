# Fundamentos de segurança

Este arquivo reúne conceitos para apoiar análises defensivas. Consulte também a skill `skills/vulnerability-analysis/SKILL.md` para o processo de análise.

## Conceitos essenciais

- **Ativo:** dado, serviço, sistema ou recurso que precisa ser protegido.
- **Vulnerabilidade:** fraqueza que pode ser usada para afetar um ativo.
- **Ameaça:** circunstância ou agente capaz de explorar uma vulnerabilidade.
- **Risco:** combinação da possibilidade de um evento e das consequências que ele teria no contexto analisado.
- **Impacto:** efeito sobre pessoas, dados, operações ou serviços caso o problema se concretize.
- **Probabilidade:** estimativa contextual da chance de exploração. Considere exposição, pré-requisitos, controles existentes e evidências; não a trate como certeza.
- **Severidade:** síntese da gravidade do achado. Explique os critérios e as incertezas. Não invente uma pontuação ou escala se o usuário ou projeto não definiu uma.

## Tríade CIA

- **Confidencialidade:** somente pessoas e sistemas autorizados podem acessar a informação.
- **Integridade:** a informação e o comportamento do sistema não são alterados indevidamente.
- **Disponibilidade:** pessoas autorizadas conseguem acessar o sistema e os dados quando necessário.

Ao avaliar impacto, indique qual ou quais propriedades podem ser afetadas e por quê.

## Boas práticas defensivas

- Use consultas parametrizadas para separar instruções SQL dos valores fornecidos por usuários.
- Valide entradas de acordo com regras de negócio, mas não use validação como substituto de parametrização.
- Aplique menor privilégio a contas, processos, serviços e componentes.
- Armazene senhas usando mecanismos de hash próprios para senhas, com salt e parâmetros adequados; não armazene senhas em texto puro.
- Mantenha dependências e sistemas atualizados e remova componentes desnecessários.
- Proteja segredos, limite exposição de dados e registre eventos relevantes sem gravar credenciais.
- Valide correções com testes apropriados ao código e ao escopo autorizado.

## Análise responsável

Confirme autorização, ativos incluídos, ambiente, janela e limites antes de recomendar testes ativos. Prefira revisão de código e verificações locais quando isso for suficiente. Não execute nem oriente ações contra sistemas de terceiros sem autorização explícita.

Uma referência ao MITRE ATT&CK deve ser contextual e explicada. O ATT&CK descreve comportamentos adversários; não é uma classificação automática de vulnerabilidades e pode não haver um mapeamento adequado para cada achado.

# Plano de Ensino: Segurança de Aplicações

> Exemplo fictício, gerado com o modelo padrão da suíte.

## 1. Identificação

| Campo | Informação |
|---|---|
| Curso | Engenharia de Software |
| Código | [PREENCHER] |
| Nível | Graduação |
| Modalidade | Presencial |
| Carga horária | 60 h |
| Período | 2027/1 |
| Docente | [PREENCHER] |
| Pré-requisitos | [PREENCHER] |

## 2. Ementa

Fundamentos de segurança da informação. Vulnerabilidades em aplicações web. Autenticação e autorização. Criptografia aplicada. Modelagem de ameaças. Ciclo de desenvolvimento seguro. Testes de segurança. Resposta a incidentes.

## 3. Objetivos de aprendizagem

**Objetivo geral.** Ao concluir a disciplina, você será capaz de projetar e verificar aplicações que resistam às ameaças mais comuns.

| ID | Ao final, você será capaz de | Nível de Bloom |
|---|---|---|
| OE1 | explicar como confidencialidade, integridade e disponibilidade orientam decisões de projeto | Entender |
| OE2 | examinar uma aplicação web em busca de vulnerabilidades comuns | Analisar |
| OE3 | implementar autenticação, autorização e proteção de dados em uma API | Aplicar |
| OE4 | projetar controles de segurança com base em um modelo de ameaças | Criar |
| OE5 | justificar decisões de resposta diante de um incidente simulado | Avaliar |

## 4. Unidades de ensino

### Unidade 1: Raciocinar sobre riscos (12 h)

- **Tópicos:** Confidencialidade, integridade e disponibilidade; Ativos, ameaças e riscos; Diagramas de fluxo de dados; Modelagem de ameaças com STRIDE
- **Objetivos:** OE1, OE4
- **Como vamos trabalhar:** Instrução por pares
- **O que você produz:** Modelo de ameaças de um sistema simples

### Unidade 2: Encontrar vulnerabilidades (18 h)

- **Tópicos:** Superfície de ataque de uma aplicação web; Injeção de SQL e de comandos; Cross-site scripting (XSS); Falhas de controle de acesso; Análise estática e dinâmica; Relatório de vulnerabilidades
- **Objetivos:** OE2
- **Como vamos trabalhar:** Laboratório guiado
- **O que você produz:** Relatório de análise em ambiente isolado

### Unidade 3: Construir defesas (16 h)

- **Tópicos:** Senhas, sessões e autenticação multifator; Tokens e OAuth 2.0; Modelos de autorização; Criptografia simétrica e assimétrica; Hash, TLS e certificados
- **Objetivos:** OE3
- **Como vamos trabalhar:** Laboratório guiado
- **O que você produz:** API com controles de acesso

### Unidade 4: Operar com segurança (14 h)

- **Tópicos:** Requisitos e revisão de código seguros; Segurança no pipeline de entrega; Detecção e contenção de incidentes; Simulação de resposta a incidentes
- **Objetivos:** OE4, OE5
- **Como vamos trabalhar:** Aprendizagem baseada em projetos, Simulação
- **O que você produz:** Projeto integrador e registro da simulação

## 5. Metodologia

Antes do encontro, você lê ou assiste ao material indicado no Canvas. Em aula, resolvemos problemas e fazemos laboratórios. Depois, você registra o produto da unidade. As práticas ofensivas acontecem somente em ambiente isolado e autorizado.

## 6. Avaliação

| ID | Avaliação | Instrumento | Unidades | Em aula? | Peso |
|---|---|---|---|---|---|
| A1 | Prova 1 | Prova com questões objetivas e dissertativas | U1, U2 | Sim | 30% |
| A2 | Projeto integrador | Projeto em grupo com rubrica | U3, U4 | Não | 40% |
| A3 | Prova 2 | Estudo de caso dissertativo | U3, U4 | Sim | 30% |

**Devolutiva:** comentários por critério no Canvas em até 10 dias [SUPOSIÇÃO].

**Segunda chamada e recuperação:** [PREENCHER]

## 7. Matriz de alinhamento

| Objetivo | Unidades | Estratégias | Avaliações |
|---|---|---|---|
| OE1 | U1 | Instrução por pares | A1 |
| OE2 | U2 | Laboratório guiado | A1 |
| OE3 | U3 | Laboratório guiado | A2, A3 |
| OE4 | U1, U4 | Instrução por pares, Aprendizagem baseada em projetos, Simulação | A2 |
| OE5 | U4 | Aprendizagem baseada em projetos, Simulação | A3 |

## 8. Cronograma

Veja [cronograma.md](cronograma.md).

## 9. Bibliografia

[PENDENTE: gerar com canvas-ava-bibliografia]

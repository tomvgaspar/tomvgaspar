# Plano de organização do GitHub — tomvgaspar

## Estado observado

O perfil público apresenta atualmente um repositório: `tomvgaspar/tomvgaspar`, que é o repositório especial do README do perfil. Mantém a estrutura `assets/` e `scripts/` existente; substitui o `README.md` pelo novo ficheiro e adiciona `assets/banner-developer.png`. Não apagues os scripts nem os SVG existentes sem os rever.

## Repositórios a manter separados

| Repositório / área | Visibilidade sugerida | Objetivo |
|---|---|---|
| `tomvgaspar` | Público | README e identidade do perfil. |
| `tema-imporluxus` | Privado | Tema e código específico da loja/empresa. Não publicar sem autorização. |
| `imporluxus-business-platform` | Privado | Plataforma interna, dados de produtos e operações. |
| `woocommerce-lab` | Público, se tiver conteúdo genérico | Experiências, snippets e exemplos reproduzíveis de WooCommerce sem código proprietário. |
| `php-api-integration-examples` | Público, se tiver conteúdo genérico | Exemplos isolados de consumo de APIs, webhooks, tratamento de erros e autenticação fictícia. |
| `developer-portfolio` | Público, opcional | Portefólio independente se existir conteúdo suficiente para justificar um projeto próprio. |

Os nomes acima são propostas, não repositórios existentes. Só cria um repositório quando tiveres código, documentação e um objetivo claro para publicar.

## Organização interna recomendada

Para projetos públicos novos, usa uma estrutura simples e consistente:

```text
nome-do-projeto/
├── .github/
│   └── workflows/
├── docs/
├── src/                 # ou estrutura adequada à tecnologia
├── tests/
├── .gitignore
├── LICENSE              # escolher a licença conscientemente
└── README.md
```

Não forces esta estrutura em projetos pequenos ou em projetos WordPress que tenham convenções próprias.

## Ordem de prioridades

1. Atualizar o README do perfil e adicionar o banner.
2. Rever a descrição, website, tópicos e README do repositório `tomvgaspar`.
3. Rever cada repositório existente: objetivo, estado, licença, documentação, screenshots e segurança.
4. Arquivar apenas projetos realmente obsoletos; não apagar histórico útil.
5. Criar demonstrações públicas e genéricas a partir de aprendizagens reutilizáveis, sem copiar código interno.
6. Fixar no perfil os 3 a 6 melhores repositórios quando existirem projetos públicos suficientes.

## Critérios para fixar um repositório

- Tem README claro, em português ou inglês consistente.
- Explica o problema, funcionalidades, instalação e utilização.
- Inclui imagens ou demonstração quando isso ajuda a compreender o projeto.
- Tem licença explícita, se for para reutilização pública.
- Não contém credenciais, tokens, dados de clientes, dumps, ficheiros de configuração privados ou código pertencente a terceiros/empregador.
- Está minimamente mantido e os problemas conhecidos estão documentados.

## Texto sugerido para o campo Bio

`Programador focado em desenvolvimento web, WordPress, WooCommerce e integrações.`

## Texto sugerido para a descrição do repositório do perfil

`README do meu perfil GitHub — apresentação, tecnologias e projetos.`

## Tópicos sugeridos para o repositório do perfil

`profile`, `developer`, `web-development`, `php`, `wordpress`, `woocommerce`, `javascript`, `automation`

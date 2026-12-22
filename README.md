# Casa Jatobá

**Projeto conceitual: a cafeteria é fictícia.** Parte do [web-portfolio](https://github.com/HenriqueProgramadorBr/web-portfolio).

Site de uma página para uma cafeteria, com o conceito de revista sobre o café da casa. HTML, CSS e JavaScript puros.

## Executar

    python3 -m http.server 8000

Abra http://localhost:8000.

## Funcionalidades
Menu responsivo, abas de cardápio, galeria ampliável, formulário com validação (não envia nada), funcionamento básico sem JavaScript.

## Testar

    pip install playwright && playwright install chromium
    python3 tools/qa.py [caminho/para/axe.min.js]

## Documentação
`docs/`: pesquisa, textos, design, SEO, acessibilidade e QA. Créditos em `assets/CREDITOS.md`.

## Pendências
- Ilustrações no lugar de fotografias.
- Testar em Firefox, Safari, aparelho físico e leitor de tela.

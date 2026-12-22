# QA: Casa Jatobá

Data: 22/12/2026. Navegador: Chromium (Playwright). Comando: `python3 tools/qa.py axe.min.js`.

| Teste | Resultado |
|---|---|
| 320px sem rolagem horizontal | passou  |
| 320px sem erros de console ou rede | passou  |
| 360px sem rolagem horizontal | passou  |
| 360px sem erros de console ou rede | passou  |
| 768px sem rolagem horizontal | passou  |
| 768px sem erros de console ou rede | passou  |
| 1280px sem rolagem horizontal | passou  |
| 1280px sem erros de console ou rede | passou  |
| 1440px sem rolagem horizontal | passou  |
| 1440px sem erros de console ou rede | passou  |
| âncoras internas existem | passou  |
| um único h1 | passou  |
| primeiro Tab foca 'Pular para o conteúdo' | passou  |
| aba Gelados troca o painel | passou  |
| seta direita avança a aba | passou  |
| Home volta à primeira aba | passou  |
| galeria abre o visor | passou  |
| Esc fecha o visor | passou  |
| formulário vazio mostra 3 erros | passou  |
| foco vai ao primeiro erro | passou  |
| e-mail e mensagem inválidos são recusados | passou  |
| envio válido avisa que é demonstração | passou  |
| formulário é limpo | passou  |
| axe-core sem violações (1280px) | passou  |
| menu móvel abre | passou  |
| axe-core sem violações (360px, menu aberto) | passou  |
| Esc fecha o menu e devolve o foco | passou  |
| link do menu navega e fecha o menu | passou  |
| sem JavaScript: menu e os três cardápios visíveis | passou  |
| peso total abaixo de 1,5 MB | passou 272 KB |

## Defeitos encontrados e corrigidos

| Severidade | Descrição | Correção |
|---|---|---|
| Média | Aviso fora de landmark (axe) | elemento `aside` |
| Baixa | Aba do cardápio quebrava linha em 360 px; rótulos do mapa pequenos | ajuste de CSS |

## Não executado
Firefox, Safari, Edge, aparelho físico, leitor de tela, zoom de 200%, Lighthouse (não instalado).

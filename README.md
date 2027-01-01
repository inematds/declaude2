# Pânico na Anthropic: perde 200 bilhões em dois dias e o De-Claude

[![Pânico na Anthropic: perde 200 bilhões em dois dias e o De-Claude](guia/assets/banner.jpg)](https://inematds.github.io/declaude2/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Em dezembro de 2026, a Anthropic, dona do Claude, perdeu mais de 200 bilhões de dólares em valor de mercado em dois dias de bolsa. Na mesma semana nasceu o De-Claude, o protesto contra uma trava nova do Claude. Ninguém provou que uma coisa causou a outra. Dias depois, acharam um teste escondido no aplicativo do Claude para computador. Este kit gratuito explica o caso, procura rastro desse teste no seu computador e mostra o que fazer hoje. Serve para quem usou o aplicativo em dezembro. Precisa do Codex ou do Claude Code, para usar o pedido pronto, ou de Python 3.9 ou mais novo, para usar o programa.

**Não é oficial.** É um kit do INEMA, sem ligação com a Anthropic nem com a Sift. Foi testado com pastas de exemplo no Linux, e **não** em Mac ou Windows reais. O kit e o guia foram feitos com ajuda do Claude, que é da própria Anthropic: confira o código e as fontes.

## 📖 Guia de uso

O caso dia a dia, a tabela Umber Finch × Sift e as 4 ações de hoje: **https://inematds.github.io/declaude2/guia/**

## Peça para a sua IA fazer com você

Feche o aplicativo do Claude por completo, abra o Codex ou o Claude Code no terminal e cole o texto de **[pedidos/confira-meu-computador.md](pedidos/confira-meu-computador.md)**. Ele só lê os arquivos do próprio aplicativo. O que a IA ler passa pela empresa dela; se não quiser isso, use o programa abaixo ou olhe a pasta você mesmo, como mostra o [guia](https://inematds.github.io/declaude2/guia/#parte-3).

## Quanto custa

Nada. O guia, o programa e o pedido são grátis, e o programa não usa IA nem internet. Se você colar o pedido no Codex ou no Claude Code, ele usa o limite do plano que você já tem; dependendo da conta, passar do limite pode gerar cobrança extra, então veja as regras no site oficial de cada um. O kit não cobra nada.

## O que vem no kit

Este kit serve para você descobrir se o teste de dezembro deixou rastro no seu computador e para saber o que fazer com a resposta. Para isso, você recebe:

| Peça | Para que serve |
|---|---|
| [`confere.py`](confere.py) | procura os três arquivos do Umber Finch, os registros e o sinal da Sift, e explica cada resposta em português, inglês ou espanhol |
| [`pedidos/`](pedidos/) | o pedido pronto para a sua IA fazer uma busca parecida, em três idiomas |
| [`testes/`](testes/) | 14 testes que conferem as respostas em pastas de exemplo e se nada foi mudado |
| [`guia/`](guia/) | o caso explicado, com as fontes |

Não há playbook aqui. Para construir um sistema que troca de IA quando uma para, siga o [playbook do Declaude](https://github.com/inematds/declaude/blob/main/PLAYBOOK.md).

## Como o INEMA faz: independência do AL3 ao AL5

AL é o [nível de autonomia](https://www.inema.club/ia/niveis-de-autonomia-da-ia): quanto de uma tarefa a IA conduz. Aqui, a IA é uma peça: as regras, as receitas e os projetos ficam em arquivos que o Claude e o Codex leem.

No **exb** ([EngineBridge](https://github.com/inematds/enginebridge)), ferramenta aberta do INEMA, um arquivo diz qual IA faz cada etapa. Um vigia olha o uso de cada assinatura a cada cinco minutos. Aos 90%, ele avisa, e avisou em 28/12/2026. Aos 98%, está programado para passar os trabalhos novos para a reserva, que é outra conta ou outra IA. Até 01/01/2027, nenhuma troca automática tinha sido registrada.

| Degrau | Quem faz o quê | Peças abertas |
|---|---|---|
| AL3 | Você e a IA constroem juntos | [Agente por peças](https://inematds.github.io/agente-por-pecas-kit/guia/), [Fluxo salvo](https://inematds.github.io/fluxo-salvo/guia/), [exb-kit](https://inematds.github.io/exb-kit/guia/) |
| AL4 | A IA faz, e você revisa antes de sair | [inemaccbot](https://inematds.github.io/inemaccbot/guia/), [Portão das 5 perguntas](https://inematds.github.io/portao-5-perguntas/guia/) |
| AL5 | Roda sozinha, na hora marcada, e chama você na exceção | [Execução longa](https://inematds.github.io/execucao-longa/guia/), [Espera sem você](https://inematds.github.io/espera-sem-voce/guia/), [EngineBridge](https://inematds.github.io/enginebridge/guia/) |

Tarefa com dinheiro, contrato, saúde ou dado de cliente para no AL4: uma pessoa confere antes.

**O que ainda falta:** 7 das 41 etapas registradas de 20/11 a 20/12/2026 rodaram nas duas IAs, o resultado ainda muda quando a IA muda (trocou, teste de novo) e o exb ainda não está ligado a todos os sistemas.

**Onde encontrar:** [INEMA.CLUB](https://inema.club), aberto e grátis, é a base. [INEMA.PRO](https://inema.pro) é a assinatura, com acervo completo e trilhas. O mapa da estrutura está no [guia do exb-pub](https://inematds.github.io/exb-pub/guia/).

---

## Instalação técnica

Só biblioteca padrão do Python 3.9 ou mais novo. Testado em Linux com Python 3.12, em 01/01/2027.

```bash
git clone https://github.com/inematds/declaude2
cd declaude2
python3 testes/teste_confere.py
python3 confere.py
```

No Windows, use `py` no lugar de `python3`.

| Comando | O que faz |
|---|---|
| `python3 confere.py` | procura nas pastas do aplicativo |
| `python3 confere.py --pasta CAMINHO` | procura na pasta que você indicar (pode repetir) |
| `python3 confere.py --lang en` | responde em inglês (`es` para espanhol) |
| `python3 confere.py --json` | responde em JSON, para outro programa ler |

Saída: `0` = achou rastro; `1` = procurou e não achou; `2` = não deu para conferir.

**Onde ele olha**

| Sistema | Pasta de dados |
|---|---|
| Mac | `~/Library/Application Support/Claude` e registros em `~/Library/Logs/Claude` |
| Windows | `%LOCALAPPDATA%\Claude-Data`, `%APPDATA%\Claude` e as pastas da versão da loja |
| Linux | `~/.config/Claude` |

**O que cada sinal quer dizer**

| Sinal | Resposta |
|---|---|
| `umber-finch.json` | o aplicativo pediu permissão ao servidor; sozinho, não prova que o teste rodou |
| `umber-finch-2.json` (só no Mac) ou `[umber-finch] worker forked` nos registros | o teste foi ativado |
| `umber-finch-3.json` | o servidor aceitou um relatório; o que estava nele não dá para saber daqui |
| `s-cdn.anthropic.com` (ou um domínio da própria Sift) no cache | há um endereço ligado à Sift ali; sozinho, isso não confirma que houve envio nem mostra títulos |

**Limites.** Achar arquivo não prova que os seus dados foram enviados, e não achar não prova que nada aconteceu: o aplicativo apaga registros com o tempo. O programa não confere o navegador, o celular, o Claude Code no terminal nem a checagem chamada Glistening Summit, do código do site. Não publique os arquivos do aplicativo: podem ter chaves e dados da sua conta.

## O processo, do início ao fim

| Passo | O quê | Comando | Quem |
|---|---|---|---|
| 1 | Fechar o Claude por completo | no próprio aplicativo | 🧠 você |
| 2 | Procurar o rastro | `python3 confere.py`, ou colar o pedido na sua IA | ⚙️ programa ou 🤖 IA |
| 3 | Guardar o resultado | `python3 confere.py > minha-conferencia.txt` | 🧠 você |
| 4 | Atualizar o Claude no computador (20.3155.2 ou mais nova no canal estável, o padrão) e no celular, abrir de novo e ver a privacidade | no próprio aplicativo | 🧠 você |
| 5 | Passar as suas instruções para um arquivo e testar em outra IA | [kit Declaude](https://inematds.github.io/declaude/guia/) | 🧠 você + 🤖 IA |

Para quem mexe no kit: mudou o `confere.py` → `python3 testes/teste_confere.py`; mudou o pedido → mude nos três idiomas e no guia.

## Quem descobriu, e as fontes

O kit se apoia no trabalho destas pessoas:

- [LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report): abriu o módulo escondido e publicou o relatório técnico.
- [WildVariable](https://x.com/WildVariable01/status/2137028909870858703): levou a descoberta a público.
- [LayoutXML (Rokas)](https://github.com/LayoutXML/Umber-Finch-check): mostrou o que cada arquivo quer dizer. O programa dele também procura o Glistening Summit.
- [Patrick Wardle, Objective-See](https://objective-see.org/blog/blog_0x8B.html): analisou a versão do Mac.
- [David Bellamy](https://github.com/DavidBellamy/claude-sift-beacon-evidence): mostrou um título de conversa indo para a Sift.

Páginas oficiais da Anthropic: [o teste contra fraude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude), [os títulos enviados à Sift](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider) e [o bloqueio de 18/12](https://www.anthropic.com/news/expanding-safeguards-ai-research).

Licença MIT.

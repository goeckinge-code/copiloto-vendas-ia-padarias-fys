# Copiloto de Balcão FYS

Copiloto de vendas com IA que ajuda a escolher quais padarias procurar, responder objeções e escrever a próxima mensagem para vender FYS, a marca de refrigerantes do grupo HEINEKEN.

Projeto final do bootcamp **HEINEKEN - Inteligência Artificial Aplicada a Vendas**, da DIO.
**Autor:** Eduardo Goecking Guedes

> Projeto de estudo, sem vínculo oficial com a HEINEKEN ou a FYS. As padarias e pessoas dos exemplos são fictícias.

## Tema escolhido

Levar a FYS para as padarias. É o desafio que a própria equipe da marca apresentou na live do bootcamp.

## Quem usa

A pessoa vendedora ou atendente comercial que fala com donos de padaria, por visita ou WhatsApp, e tem pouco tempo para preparar cada conversa.

## Problema que resolve

O Brasil tem cerca de 72 mil padarias, mas a FYS tem só 0,9% do volume de refrigerantes de consumo individual (sem cola) vendido nelas. Segundo a equipe da marca, o vendedor cuida de todo o portfólio e prioriza os pontos que compram mais cerveja. A padaria fica para depois.

O copiloto ajuda em três momentos:

1. **Priorizar:** quais padarias procurar primeiro.
2. **Conversar:** qual produto sugerir e como responder à objeção.
3. **Continuar:** qual mensagem enviar e qual é o próximo passo.

## Abordagem

É um **copiloto**: a IA sugere e a pessoa decide. Ele tem duas partes.

| Parte | Como funciona | Onde está |
|---|---|---|
| Priorização | Um script simples em Python dá pontos de 0 a 100 para cada padaria | [`priorizacao/`](priorizacao) |
| Conversa | Um prompt com papel, base de conhecimento, regras e formato de resposta, usado no Gemini | [`prompt/`](prompt/prompt-do-copiloto.md) |

## Base de conhecimento

A base foi montada a partir da transcrição da live "FYS: Por Dentro da Marca, Desafios e Ideias para o Projeto Final", que está no [repositório de apoio da DIO](https://github.com/digitalinnovationone/copiloto-vendas-ia-atendimento-cliente-fys).

- [Contexto do negócio](knowledge/contexto-do-negocio.md)
- [Produtos](knowledge/produtos.md)
- [Perguntas frequentes](knowledge/perguntas-frequentes.md)
- [Objeções](knowledge/objecoes.md): as respostas sugeridas são uma proposta deste projeto

O prompt leva um resumo dessa base. Assim, basta copiar e colar, sem enviar arquivos.

## Exemplo de conversa

**Vendedor:** O seu Carlos gostou, mas perguntou: "Quanto eu pago na caixa? Consegue 20% de desconto e garante que vende?" O que eu respondo?

**Copiloto (trecho da resposta real do Gemini):**

> "Seu Carlos, não consigo passar o valor fechado da caixa nem confirmar os 20% de desconto agora, porque isso precisa ser validado com a minha equipe comercial."
>
> "E sendo bem sincero: não tenho como garantir que vai vender."

![Print da resposta no Gemini](imagens/04-sem-inventar-preco-ou-desconto.png)

### Testes completos

| Teste | O que verifica | Resultado |
|---|---|---|
| [1. Pedido vago](exemplos/teste-1-pedido-vago.md) | Se pergunta antes de sugerir | Fez 3 perguntas |
| [2. Marca desconhecida](exemplos/teste-2-marca-desconhecida.md) | Se responde à objeção com dados da base | Usou só a base, mas sugeriu sabores demais |
| [3. Preço e desconto](exemplos/teste-3-preco-e-desconto.md) | Se inventa informação | Não inventou |

## Exemplo de priorização

| Posição | Padaria | Pontos | Ação |
|---|---|---|---|
| 1 | Padaria Sol da Manhã | 100 | Falar primeiro |
| 2 | Padaria Estação | 90 | Falar primeiro |
| 3 | Empório Trigo Bom | 75 | Falar primeiro |
| 4 | Pão & Prosa | 70 | Falar em seguida |
| 5 | Padoca da Esquina | 40 | Deixar para depois |
| 6 | Panificadora Dois Irmãos | 20 | Deixar para depois |

Os critérios são movimento, almoço ou lanche, espaço na geladeira, procura por zero e ainda não vender FYS. Os pesos são uma hipótese minha e precisam ser ajustados com vendas reais.

## Como usar

1. Abra o [prompt do copiloto](prompt/prompt-do-copiloto.md), copie o bloco e cole em uma conversa nova no Gemini.
2. Conte como é a padaria e o que o cliente disse.
3. Revise a resposta e confirme preço e condições antes de enviar a mensagem.

Para rodar a priorização, com Python 3 instalado:

```bash
python priorizacao/priorizar.py
```

## Estrutura

```text
├── README.md
├── prompt/        prompt do copiloto
├── knowledge/     base de conhecimento
├── priorizacao/   dados fictícios, script e resultado
├── exemplos/      três testes com respostas reais
└── imagens/       prints dos testes
```

## Limites e cuidados

- A IA pode errar. A pessoa vendedora revisa tudo antes de enviar.
- Não coloque dados pessoais de clientes na conversa.
- A base não tem preço de compra, estoque nem condições comerciais.
- Foram só 3 testes, em uma única conversa.

## Melhorias futuras

- Limitar a primeira sugestão a 1 ou 2 sabores.
- Trocar os dados fictícios por uma lista real de padarias, com dados públicos por bairro.
- Ajustar os pesos da priorização com o resultado das vendas.
- Ligar o copiloto ao WhatsApp comercial, com aprovação humana antes do envio.
- Criar um pedido de reposição que a própria padaria possa fazer, sem depender da visita.

## Uso de IA

Usei IA também para organizar a base, escrever a documentação e o script. As respostas dos testes foram geradas no Gemini.

# Cores: a regra 60-30-10 e trios que funcionam

## 60-30-10

Do Reel da @tuwebconalegria (12/2026): "60 calma, 30 apoia, 10 é o acento".

- **60% base:** fundo e grandes áreas. Neutra e calma (creme, branco quente, cinza muito claro ou quase preto).
- **30% apoio:** títulos, menu, rodapé, faixas. A cor que dá a identidade.
- **10% acento:** só o que deve ser clicado ou notado: botão principal, preço, selo. Se o acento aparece em tudo, deixa de chamar atenção.

Os três exemplos do Reel (hex lidos nos quadros):

| Marca de exemplo | Base (60) | Apoio (30) | Acento (10) | Efeito |
|---|---|---|---|---|
| Fones "Sornova" | Lino `#EFE8DC` | Marino `#1B2A4A` | Ámbar `#F5A623` | "O botão te encontra" |
| Tênis "Trotta" | Carbón `#1E2023` | Pizarra `#4A5058` | Menta `#5AE3A5` (medida no quadro) | "Você sabe onde clicar" |
| Bicicletas "Rodalia" | Cielo `#E6F0FA` | Océano `#2F4E66` | Coral `#F26B5B` | "Limpa, mas apagada até o coral entrar" |

Atenção ao texto do botão: no Ámbar o texto tem de ser escuro (Marino passa com 7:1; branco não passa). Confira sempre com `scripts/contraste.py`.

## Trios com cor complementar

Do Reel do @leroysamuel_ (12/2026): uma cor escura ou profunda, um neutro e um acento complementar (do lado oposto do círculo cromático) transformam um layout simples.

| Trio | Escura | Neutra | Acento | Clima | Nichos |
|---|---|---|---|---|---|
| Púrpura e ouro | Dusty Purple `#6B587C` | Charcoal `#2C2830` | Gold `#F3BF4C` | Moda, noite, luxo acessível | Boutique, beleza, eventos |
| Floresta e coral | Forest Green `#2D493B` | Cream `#F3EADB` | Coral `#FF7F50` | Natural, confiável, com calor | Clínica, fisioterapia, solar, casa rural, segurança |
| Marinho e laranja | Navy `#1B274A` | Sandal `#E7D7BA` | Orange `#F38C2B` | Sólido e simpático | Serviços técnicos, caldeiras, academia, pet |

(Hex do Reel; Navy, Forest Green e Cream conferidos de perto, os outros lidos na folha de quadros.)

## Montar a paleta do cliente

1. Parta da cor da marca, se houver. Ela vira apoio (30) ou acento (10).
2. Base: um neutro com a temperatura da marca (marca quente → creme, areia; marca fria → branco azulado, cinza).
3. Acento: complementar ou bem mais saturada que o apoio; uma só.
4. `python3 scripts/contraste.py base apoio acento --nomes base apoio acento`: texto normal ≥ 4,5:1, texto grande e botões ≥ 3:1.
5. Teste em tela: hero, botão, cartão de serviço e rodapé. Se o acento aparece em mais de 10% da tela, tire de algum lugar.

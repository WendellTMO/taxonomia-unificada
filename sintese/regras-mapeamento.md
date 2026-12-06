# Regras de mapeamento da síntese

Definidas em 20/11/2026. A síntese é híbrida: começa dedutiva pelo Gang of Eight e cria categorias novas de forma indutiva. As regras seguem a síntese temática de Cruzes e Dybå (2011).

## 1. Que categorias entram no mapeamento

- Entram as categorias que descrevem o **tipo do defeito**: o que está errado no artefato.
- Ficam no **eixo de efeito** as categorias que descrevem o que acontece depois: sintomas (Drosos), falhas (Mutiny), impactos (Xu et al.), consequências (Zhang et al. TSE) e gravidade (BugsInKube). Elas alimentam a matriz categoria × impacto (QP3).
- Ficam em **outra dimensão** as categorias que classificam por outro critério: componente do sistema (BugsInKube), estágio de validação sem tipo definido (Runtime do Nekrasov), causa dentro do LLM (dimensão 2 do Nekrasov) e grupos genéricos de manutenção (General Maintenance do Ribeiro).

## 2. Ponto de partida

As oito categorias do Gang of Eight (Rahman et al., 2020) são o código inicial: Conditional, Configuration Data, Dependency, Documentation, Idempotency, Security, Service e Syntax, com as definições do artigo original.

## 3. Tipo de correspondência

Cada categoria de origem recebe um destes tipos em relação à categoria unificada:

| Tipo | Quando usar |
| --- | --- |
| Equivalente | Mesma definição, com outro nome ou não |
| Mais restrita | A categoria de origem é um caso particular da unificada |
| Mais ampla | A categoria de origem cobre a unificada e mais coisas |
| Parcial | As duas se sobrepõem só em parte |
| Nova | Nenhuma categoria existente serve; a origem dá nome a uma categoria nova |

## 4. Quando criar uma categoria nova

- Uma categoria nova de primeiro nível nasce quando a categoria de origem não cabe em nenhuma das oito sem perder o sentido.
- Antes de criar, testo se ela cabe como subcategoria de uma das oito.
- Uma categoria nova com apoio de um só estudo fica marcada como **específica**. Ela responde à QP2 (o que é próprio de uma tecnologia ou de um nível).

## 5. Quando dividir uma categoria do Gang of Eight

Uma categoria do Gang of Eight ganha subcategoria quando pelo menos duas fontes sustentam a divisão. É o caso de Configuration Data, Service e Security, que receberiam categorias demais sem a divisão.

As subcategorias precisam cobrir todos os defeitos da categoria. Todo destino nela cai em pelo menos uma subcategoria, e nenhum defeito fica só na categoria de cima. `sintese.py` verifica isso.

- Configuration Data se divide por domínio (o que está sendo configurado), seguindo o Gang of Eight e a replicação. Os argumentos do próprio recurso de IaC formam a subcategoria Resource Arguments.
- Idempotency mantém o nome do Gang of Eight e ganha uma definição ampliada, que cobre a reconciliação de estado. A idempotência estrita vira a subcategoria Non-idempotence.

## 6. Mais de um destino

Uma categoria de origem pode ir para mais de uma categoria unificada quando o próprio estudo mostra que ela junta dois tipos de defeito (por exemplo, Data Fields do Zhang TSE tem uma subcategoria de sintaxe). Na proporção de categorias acomodadas, ela conta como "coube no Gang of Eight" só se todos os destinos forem do Gang of Eight.

## 7. Gang of Eight e replicação como uma fonte

O Gang of Eight e a sua replicação (Oliveira et al., 2025) contam como uma única fonte, porque a replicação usa as mesmas categorias por construção.

## O que vira resultado

- A proporção de categorias de origem que coube nas oito do Gang of Eight, contra a proporção que pediu categoria nova.
- O número de estudos que sustenta cada categoria unificada.

## Conflito de interesse

O autor da revisão é autor de um dos estudos que usam o Gang of Eight como base (Oliveira et al., 2025). As regras acima foram escritas antes do mapeamento. A proporção de categorias acomodadas mostra o quanto a base serviu, e a comparação com as 9 categorias de El Hayani et al. (2027) dá um segundo enquadramento independente.

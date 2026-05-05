# ⚔️ Exemplo de Batalha - Sistema RPG 2026

## Cenário Exemplo

**Jogador 1 (Player A):**
- Ataque: 25
- Defesa: 15
- Velocidade: 20
- HP: 120

**Jogador 2 (Player B):**
- Ataque: 22
- Defesa: 18
- Velocidade: 18
- HP: 120

---

## Resultado da Batalha

### Quem Ataca Primeiro?
Player A tem 20 velocidade vs Player B tem 18
**→ Player A ataca primeiro!**

### Rodada 1:

**Player A ataca:**
- Dano base: 25 (variação ±20%) = ~20-30
- Defesa de B reduz: 18 * 0.5 = 9
- Dano final: 24 - 9 = **15 dano**
- HP de B: 120 - 15 = 105

**Player B contra-ataca:**
- Dano base: 22 (variação ±20%) = ~18-26
- Defesa de A reduz: 15 * 0.5 = 7.5
- Dano final: 22 - 7.5 = **14 dano**
- HP de A: 120 - 14 = 106

### Rodada 2:

**Player A ataca:**
- Dano: 26 (após variação)
- Dano final: 26 - 9 = **17 dano**
- HP de B: 105 - 17 = 88

**Player B contra-ataca:**
- Dano: 21 (após variação)
- Dano final: 21 - 7.5 = **13 dano**
- HP de A: 106 - 13 = 93

### Rodada 3-10... [continuaria]

**Resultado:** Player A vence com ~40 HP restante

---

## 📊 Cálculo de Recompensas

**Vencedor (Player A):**
```
Base XP: 30
Bônus por nível: Level * 2 = 5 * 2 = 10
Total: 30 + 10 = 40 XP
```

**Perdedor (Player B):**
```
Consolação XP: 10 XP
```

---

## 🎯 Estratégias de Batalha

### Estratégia 1: Tanque (Defesa Alta)
```
Build: Escudo de Diamante (+40 DEF)
Stats: ATK 15, DEF 55, VEL 15

Vantagem: Resiste muito dano
Desvantagem: Ataca lento, pode perder por timeout
```

### Estratégia 2: Assassino (Ataque + Velocidade)
```
Build: Espada de Ouro (+25 ATK) + Capa de Velocidade (+20 VEL)
Stats: ATK 40, DEF 10, VEL 35

Vantagem: Mata rápido, ataca primeiro
Desvantagem: Morre rápido se acertar
```

### Estratégia 3: Balanceado (Melhor em Geral)
```
Build: Armadura Lendária (+60 DEF, +15 ATK)
Stats: ATK 30, DEF 70, VEL 20

Vantagem: Bom em tudo, versátil
Desvantagem: Nenhum, é OP
```

---

## 📈 Escalamento com Níveis

### Nível 1:
- ATK: 10, DEF: 10, VEL: 10
- HP: 100

### Nível 10:
- ATK: 28, DEF: 19, VEL: 19
- HP: 145

### Nível 20:
- ATK: 48, DEF: 29, VEL: 29
- HP: 195

**Cada nível:** +2 ATK, +1 DEF, +1 VEL, +5 HP

---

## 💡 Dicas Avançadas

1. **Velocidade é Rei:** Sempre atacar primeiro é 70% da vitória
2. **Defesa importa:** Cada ponto reduz ~2 dano por ataque
3. **Níveis vencem:** Nível 20 quase sempre bate nível 5
4. **Items são essenciais:** +20 velocidade muda tudo
5. **Cooldown estratégico:** Use 5 min entre lutas para recuperar

---

## 🔢 Fórmula Exata

### Dano Causado:
```
Dano = MAX(1, (Ataque ± 20%) - (Defesa Inimiga * 0.5))
```

### XP Ganho:
```
XP_Vencedor = 30 + (Level_Vencedor * 2)
XP_Perdedor = 10
```

### Próximo Nível:
```
XP_Necessário = Level * 100 (mínimo 100)
```

### Stats ao Subir:
```
Novo_ATK = ATK + 2
Novo_DEF = DEF + 1
Novo_VEL = VEL + 1
Novo_HP = HP + 5
```

---

## 🎮 Simulador de Batalha

Você pode usar o comando `/stats` para comparar seus stats com um oponente antes de desafiá-lo!

**Exemplo:**
```
/stats @oponente
→ Mostra ATK, DEF, VEL
→ Você pode calcular suas chances
→ Se tiver mais velocidade, você tem vantagem!
```

---

## 🏆 Exemplos de Placar

```
🥇 Player A     | 47 Wins | Level 32
🥈 Player B     | 38 Wins | Level 28  
🥉 Player C     | 35 Wins | Level 25
4️⃣ Player D     | 31 Wins | Level 22
5️⃣ Player E     | 28 Wins | Level 20
```

---

**Boa sorte nas batalhas! 🎯⚔️🏆**

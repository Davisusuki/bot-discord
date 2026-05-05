# 🎮 Sistema RPG de Batalha - 2026

## 🆕 Novas Features Adicionadas

### 📊 Sistema de XP Elaborado com Batalhas
O bot agora possui um **sistema de RPG completo** com mecânicas de batalha avançadas!

---

## ⚔️ **COMANDOS DE BATALHA**

### `/batalha @usuario`
Desafia outro usuário para uma batalha épica!

**Características:**
- 🎯 Sistema de turnos com ataque/defesa/contra-ataque
- 💪 Dano calculado baseado em **Ataque vs Defesa**
- ⚡ Velocidade determina quem ataca primeiro
- 🏆 Vencedor ganha **30 + (Level * 2) XP**
- 📈 Perdedor ganha **10 XP** (consolação)
- ⏱️ Cooldown de **5 minutos** entre batalhas
- 🔥 Sistema de **Streak** (sequência de vitórias)
- 💾 Histórico de **Wins/Losses**

---

## 📈 **SISTEMA DE STATS**

Cada jogador tem 3 stats principais:
- **⚔️ Ataque**: Dano causado em batalhas
- **🛡️ Defesa**: Reduz dano recebido
- **⚡ Velocidade**: Determina turno em batalhas

**Ao subir de nível:**
- +2 Ataque
- +1 Defesa  
- +1 Velocidade
- +5 HP Máximo

---

## 🎁 **SISTEMA DE ITEMS**

### `/loja`
Visualiza todos os itens disponíveis com seus bônus!

**Items Disponíveis:**
| Item | Tipo | Bônus | Raridade |
|------|------|-------|----------|
| Espada de Ferro | 🗡️ | +10 Ataque | Comum |
| Escudo de Bronze | 🛡️ | +15 Defesa | Comum |
| Espada de Ouro | ⚔️ | +25 Ataque | Raro |
| Escudo de Diamante | 💎🛡️ | +40 Defesa | Raro |
| Capa de Velocidade | 👕⚡ | +20 Velocidade | Raro |
| Armadura Lendária | 🔱 | +60 Defesa, +15 Ataque | Lendário |

---

## 📱 **COMANDOS DE PERFIL**

### `/perfil`
Mostra seu perfil completo com:
- Level e XP
- Stats totais (incluindo items)
- Histórico de batalhas (Wins/Losses/Streak)
- GIF de perfil personalizado por level

### `/stats [@usuario]`
Mostra stats detalhados de um jogador:
- Battle Stats (Ataque, Defesa, Velocidade, HP)
- Progression (Level, XP, Wins, Losses)
- Items equipados

### `/placar`
Ranking global dos **10 maiores vencedores de 2026**!
- Mostra top players por número de vitórias
- Mostra seus níveis
- Atualizado em tempo real

---

## 🇧🇷 **MEMES BRASIL 2026**

### `/meme`
Envia memes aleatórios de subreddits em inglês

### `/memebr` (NOVO! 🎉)
Envia **memes brasileiros específicos de 2026**!

**Subreddits BR:**
- r/brasil
- r/BrasilMemesnomemes  
- r/circojeca
- r/MemesElectorais2026
- r/BR_COMUNISTA

**Também gera memes locais sobre:**
- 🗳️ Eleição 2026
- 💰 Inflação
- 🌡️ Clima do Brasil
- 😂 Humor BR clássico

---

## 🎵 **OUTROS COMANDOS (Já Existentes)**

### `/play [música]`
Toca música do YouTube na call

### `/xp`
Mostra progresso de XP

---

## 💡 **COMO GANHAR XP?**

1. **Por mensagens:** +10 XP por mensagem
2. **Vencendo batalhas:** +30 XP (base) + (Level * 2) bônus
3. **Perdendo batalhas:** +10 XP (consolação)

---

## 🔧 **ESTRUTURA DE DADOS**

Cada jogador agora tem:

```json
{
  "xp": 150,
  "level": 5,
  "ataque": 20,
  "defesa": 15,
  "velocidade": 18,
  "hp_max": 125,
  "items": ["espada_ouro", "capa_velocidade"],
  "wins": 8,
  "losses": 2,
  "streak": 3,
  "ultima_batalha": "2026-05-04T15:30:00"
}
```

---

## 🚀 **PRÓXIMAS FEATURES (Em Desenvolvimento)**

- [ ] Sistema de compra de items com XP
- [ ] Items únicos por raridade
- [ ] Boss battles
- [ ] Clãs/Times
- [ ] Torneios
- [ ] Sistema de spells/magias
- [ ] Mais subreddits de memes BR

---

## 📝 **NOTAS**

- ✅ Todos os dados são salvos em `xp_data.json`
- ✅ Sistema de cooldown previne spam de batalhas
- ✅ Mecânica realista: defesa reduz dano
- ✅ Velocidade influencia na ordem de ataque
- ✅ Dano varia (+/- 20%) para mais realismo
- ✅ Sistema anti-exploração com cooldowns

---

**Última Atualização:** 04 de Maio de 2026
**Versão:** 2.0 - RPG System Release

Divirta-se! 🎮⚔️🏆

# 🎮 Guia Rápido - Bot Discord RPG 2026

## 🚀 Como Usar

### Instalação
```bash
pip install -r requirements.txt
python main.py
```

---

## 📋 Comandos Principais

### Perfil & Stats
```
/perfil              → Mostra seu perfil com foto de nível
/stats [@usuario]    → Stats detalhados (Ataque, Defesa, Velocidade)
/placar              → Top 10 vencedores de batalhas
```

### Batalhas 🎯
```
/batalha @usuario    → Desafia para batalha em turnos
```

**Como funciona:**
1. Você e o oponente têm HP baseado no nível
2. Jogador com mais velocidade ataca primeiro
3. Dano = Ataque - (Defesa * 0.5)
4. Vencedor ganha XP!

### Items 🎁
```
/loja               → Ver todos os items e seus bônus
```

**Raridades:**
- 🟦 Comum (Espada de Ferro, Escudo de Bronze)
- 🟦 Raro (Espada de Ouro, Escudo de Diamante, Capa de Velocidade)
- 🟦 Lendário (Armadura Lendária)

### Memes 😂
```
/meme               → Meme aleatório (Inglês)
/memebr             → Meme Brasileiro 2026 🇧🇷
```

### Música 🎵
```
/play [música]      → Toca música do YouTube
/xp                 → Mostra progresso de XP
```

---

## 💡 Dicas & Estratégias

### Ganhar XP Rapidinho
1. **Chat ativo:** +10 XP por mensagem
2. **Vencer batalhas:** +30+ XP por vitória
3. **Subir de nível:** Ganha +2 ATK, +1 DEF, +1 VEL, +5 HP

### Vencer Batalhas
- 🔥 **Ataque Alto:** Mais dano
- 🛡️ **Defesa Alta:** Menos dano recebido  
- ⚡ **Velocidade Alta:** Ataca primeiro (super importante!)

### Build Recomendado
1. **Capa de Velocidade** → Sempre ataca primeiro
2. **Armadura Lendária** → Defesa + Ataque
3. **Níveis altos** → Stats naturalmente fortes

---

## 📊 Sistema de XP

```
Nível 1 → 100 XP
Nível 2 → 100 XP (total 200)
Nível 3 → 200 XP (total 400)
Nível 4 → 300 XP (total 700)
```

**Subir de nível dá:**
- +2 Ataque
- +1 Defesa
- +1 Velocidade
- +5 HP Máximo

---

## 🏆 Estatísticas Rastreadas

```json
{
  "level": 10,
  "xp": 45,
  "ataque": 30,
  "defesa": 25,
  "velocidade": 28,
  "hp_max": 150,
  "wins": 12,
  "losses": 3,
  "streak": 5
}
```

---

## ⏱️ Regras Importantes

- ⏲️ **Cooldown de 5 min** entre batalhas
- 🔥 **Streak:** Reseta se perder
- 💪 **Defesa:** Reduz 50% do dano
- ⚡ **Velocidade:** Quem tem mais ataca primeiro
- 📈 **Scaling:** Tudo escala com nível

---

## 🐛 Troubleshooting

**Bot não responde?**
- Verifique se está online: `/perfil`
- Certifique-se de ter permissões

**Erro em batalha?**
- Espere 5 minutos (cooldown)
- Verifique se é um usuário real (não bot)

**Meme não carrega?**
- Pode ser lag da API Reddit
- Tente `/meme` novamente

---

## 📞 Suporte

Dúvidas sobre os comandos? Use:
- `/perfil` para ver sua situação atual
- `/stats` para análise detalhada

---

**Aproveite e divirta-se! 🎮🔥**

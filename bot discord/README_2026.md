# 🎮 Bot Discord RPG 2026 - Sistema de Batalha Completo

Um bot Discord totalmente funcional com **sistema RPG de batalhas em turnos**, **memes brasileiros 2026** e **progressão de personagem**.

![Status](https://img.shields.io/badge/Status-Active-brightgreen)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Discord.py](https://img.shields.io/badge/Discord.py-Latest-blueviolet)

---

## ✨ Features

### ⚔️ Sistema de Batalha
- Batalhas em turnos com até 20 rodadas
- Velocidade determina quem ataca primeiro
- Dano realista: `Ataque - (Defesa * 0.5)`
- Variação dinâmica de dano (±20%)
- Recompensa escalonada de XP
- Cooldown de 5 minutos entre batalhas

### 📊 Sistema de Stats
- **Ataque:** Aumenta dano causado
- **Defesa:** Reduz dano recebido
- **Velocidade:** Determina turno nas batalhas
- **HP Máximo:** Aumenta ao subir de nível

### 🎁 Sistema de Items
- 6 items disponíveis com raridades diferentes
- Bônus dinâmicos (Ataque, Defesa, Velocidade)
- Raridades: Comum, Raro, Épico, Lendário

### 🇧🇷 Memes Brasil 2026
- Subreddits brasileiros configurados
- Referências a eleição 2026, inflação, humor BR
- Fallback para memes locais se API falhar

### 📈 Progressão
- XP por mensagens (+10 por mensagem)
- XP por batalhas (30+ ao vencer)
- Subida automática de nível
- Histórico de Wins/Losses/Streak
- Ranking global top 10

---

## 🚀 Quick Start

### 1. Instalação
```bash
# Clone ou baixe o projeto
cd "bot discord"

# Instale dependências
pip install -r requirements.txt

# Crie arquivo .env
echo "DISCORD_TOKEN=seu_token_discord_aqui" > .env
```

### 2. Token do Discord
1. Vá para [Discord Developer Portal](https://discord.com/developers/applications)
2. Crie uma Nova Aplicação
3. Vá em "Bot" → "Add Bot"
4. Copie o Token
5. Ative "Message Content Intent"
6. Cole o token no `.env`

### 3. Adicionar ao Servidor
1. Em OAuth2 → URL Generator
2. Selecione `bot`
3. Selecione permissões: `Send Messages`, `Read Messages/View Channels`, `Connect`, `Speak`
4. Use a URL gerada para convidar

### 4. Rodar
```bash
python main.py
```

---

## 📱 Comandos

### Perfil & Stats
```
/perfil              → Seu perfil completo
/stats [@usuario]    → Stats detalhados
/placar              → Ranking global (top 10)
```

### Batalhas
```
/batalha @usuario    → Desafiar para batalha
```

### Items
```
/loja                → Ver items disponíveis
```

### Memes
```
/meme                → Meme aleatório (Inglês)
/memebr              → Meme Brasileiro 2026 🇧🇷
```

### Música
```
/play [música]       → Toca música do YouTube
/xp                  → Mostra progresso XP
```

---

## 📊 Como Ganhar XP

| Ação | XP | Notas |
|------|----|----|
| Mensagem | +10 | Automático |
| Vencer Batalha | 30+ | Base + Nível * 2 |
| Perder Batalha | +10 | Consolação |
| Subir Nível | +2 ATK, +1 DEF, +1 VEL, +5 HP | Automático |

---

## ⚔️ Exemplo de Batalha

```
Player A (ATK: 25, DEF: 15, VEL: 20, HP: 120)
vs
Player B (ATK: 22, DEF: 18, VEL: 18, HP: 120)

✓ Player A ataca primeiro (velocidade maior)
  Dano: 25 (±20%) - (18 * 0.5) = ~15 dano
  
✓ Player B contra-ataca
  Dano: 22 (±20%) - (15 * 0.5) = ~14 dano
  
✓ Continua até alguém chegar a 0 HP
  Máximo 20 turnos

RESULTADO: Player A vence
Recompensa: 30 + (Level * 2) XP
```

---

## 🎁 Items Disponíveis

| Item | Bônus | Raridade | Emoji |
|------|-------|----------|-------|
| Espada de Ferro | +10 ATK | Comum | 🗡️ |
| Escudo de Bronze | +15 DEF | Comum | 🛡️ |
| Espada de Ouro | +25 ATK | Raro | ⚔️ |
| Escudo de Diamante | +40 DEF | Raro | 💎🛡️ |
| Capa de Velocidade | +20 VEL | Raro | 👕⚡ |
| Armadura Lendária | +60 DEF, +15 ATK | Lendário | 🔱 |

---

## 📈 Escalamento

```
Nível 1: ATK 10, DEF 10, VEL 10, HP 100
Nível 5: ATK 18, DEF 14, VEL 14, HP 120
Nível 10: ATK 28, DEF 19, VEL 19, HP 145
Nível 20: ATK 48, DEF 29, VEL 29, HP 195

Por nível: +2 ATK, +1 DEF, +1 VEL, +5 HP
```

---

## 📁 Estrutura do Projeto

```
bot discord/
├── main.py                    # Bot principal (632 linhas)
├── xp_data.json              # Database (criado automaticamente)
├── requirements.txt          # Dependências
├── .env                      # Token (não fazer push)
├── bin/
│   └── ffmpeg.exe           # Para áudio
│
└── 📚 DOCUMENTAÇÃO
    ├── NOVIDADES_2026.md             # O que foi adicionado
    ├── GUIA_RAPIDO.md                # Como usar
    ├── EXEMPLO_BATALHA.md            # Passo a passo de batalha
    ├── DOCUMENTACAO_TECNICA.md       # Para devs
    ├── RESUMO_ATUALIZACAO.md         # Overview geral
    └── ARQUIVOS_PROJETO.md           # Organização de arquivos
```

---

## 📚 Documentação

| Arquivo | Para | Conteúdo |
|---------|------|----------|
| `GUIA_RAPIDO.md` | Novos usuários | Como usar, dicas, estratégias |
| `EXEMPLO_BATALHA.md` | Intermediários | Passo a passo, fórmulas, builds |
| `DOCUMENTACAO_TECNICA.md` | Desenvolvedores | Código, API, extensões |
| `NOVIDADES_2026.md` | Todos | Features adicionadas |
| `RESUMO_ATUALIZACAO.md` | Todos | Visão geral das mudanças |
| `ARQUIVOS_PROJETO.md` | Organizacional | Guia de arquivos |

---

## 🔧 Customização

### Mudar XP de Mensagem
```python
# main.py, linha ~310
add_xp(message.author.id, 10)  # Mude 10 para outro valor
```

### Adicionar Item
```python
# main.py, linha ~52
ITEMS = {
    "novo_item": {
        "nome": "Nome",
        "ataque": 20,
        "raridade": "raro",
        "emoji": "🔥"
    }
}
```

### Mudar Cooldown de Batalha
```python
# main.py, busque por "timedelta(minutes=5)"
# Mude 5 para outro valor
```

---

## 🐛 Troubleshooting

| Problema | Solução |
|----------|---------|
| Bot offline | Verifique token no `.env` |
| Comandos não funcionam | Ative "Message Content Intent" no Discord Developer Portal |
| Erro 401 | Token incorreto ou expirado |
| Meme não carrega | Tente novamente (lag da API Reddit) |
| Erro de permissões | Adicione permissões ao bot no servidor |

---

## 🚀 Próximas Features

- [ ] Sistema de compra de items com XP
- [ ] Bosses/PvE
- [ ] Clãs/Teams
- [ ] Spells/Magias
- [ ] Mais subreddits BR
- [ ] Dashboard web
- [ ] Backup automático

---

## 📊 Estatísticas

- **Linhas de código:** 632
- **Comandos:** 10
- **Items:** 6
- **Subreddits BR:** 5
- **Funções principais:** 8
- **Documentação:** 6 arquivos

---

## ⚖️ Licença

Livre para usar e modificar pessoalmente. Créditos apreciados se distribuir.

---

## 📞 Suporte

Dúvidas? Abra um issue ou veja a documentação:
- `/perfil` - Veja sua situação
- `/stats` - Analise seus stats
- Leia `GUIA_RAPIDO.md` - Comece aqui!

---

## 🎮 Diversão Garantida!

Este bot é projetado para diversão, competição e progressão. Divirta-se!

```
⚔️ Batalhe amigos
🏆 Suba no ranking  
🇧🇷 Ria dos memes BR
📈 Progrida seu personagem
```

---

**Versão:** 2.0 RPG System Complete  
**Data:** 04 de Maio de 2026  
**Status:** ✅ Pronto para Produção

Boa sorte! 🚀⚔️💎

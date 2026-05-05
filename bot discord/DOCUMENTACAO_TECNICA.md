# 🔧 Documentação Técnica - Bot RPG 2026

## 📁 Estrutura do Projeto

```
bot discord/
├── main.py                    # Arquivo principal
├── xp_data.json              # Banco de dados de usuários (criado automaticamente)
├── requirements.txt          # Dependências Python
├── .env                      # Token do Discord (NÃO FAZER PUSH)
├── bin/
│   └── ffmpeg.exe           # Para reproduzir áudio
├── NOVIDADES_2026.md         # Changelog e features
├── GUIA_RAPIDO.md            # Guia de uso rápido
├── EXEMPLO_BATALHA.md        # Exemplo de como batalhas funcionam
└── DOCUMENTACAO_TECNICA.md   # Este arquivo
```

---

## 🔐 Estrutura de Dados (xp_data.json)

```json
{
  "123456789": {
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
    "ultima_batalha": "2026-05-04T15:30:00.123456"
  },
  "987654321": {
    "xp": 75,
    "level": 3,
    ...
  }
}
```

**Campos:**
- `xp`: XP atual (reseta ao subir de nível)
- `level`: Nível do jogador
- `ataque`: Stat base (aumenta ao subir nível)
- `defesa`: Stat base (aumenta ao subir nível)
- `velocidade`: Stat base (aumenta ao subir nível)
- `hp_max`: HP máximo em uma batalha
- `items`: Lista de IDs de items equipados
- `wins`: Total de vitórias
- `losses`: Total de derrotas
- `streak`: Vitórias consecutivas
- `ultima_batalha`: ISO timestamp da última batalha (para cooldown)

---

## 🎁 Sistema de Items

Definido na constante `ITEMS`:

```python
ITEMS = {
    "espada_ferro": {"nome": "Espada de Ferro", "ataque": 10, "raridade": "comum", "emoji": "🗡️"},
    "escudo_bronze": {"nome": "Escudo de Bronze", "defesa": 15, "raridade": "comum", "emoji": "🛡️"},
    "espada_ouro": {"nome": "Espada de Ouro", "ataque": 25, "raridade": "raro", "emoji": "⚔️"},
    # ... mais items
}
```

**Como adicionar novo item:**
```python
"meu_item": {
    "nome": "Nome Exibido",
    "ataque": 10,      # Opcional
    "defesa": 15,      # Opcional
    "velocidade": 5,   # Opcional
    "raridade": "raro",
    "emoji": "🎯"
}
```

---

## 🎮 Funções Principais

### `init_player(user_id)`
Inicializa um novo jogador com stats padrão se não existir.

```python
init_player("123456789")
# Cria entrada com: xp=0, level=1, ataque=10, defesa=10, velocidade=10, etc.
```

### `get_stats_totais(user_id)`
Retorna stats totais (base + bônus de items).

```python
stats = get_stats_totais("123456789")
# {"ataque": 35, "defesa": 55, "velocidade": 30}
```

### `add_xp(user_id, amount=10)`
Adiciona XP e verifica se o jogador subiu de nível.

```python
add_xp("123456789", 50)  # Adiciona 50 XP
# Retorna True se subiu de nível, False caso contrário
```

**Ao subir de nível:**
- +2 Ataque
- +1 Defesa
- +1 Velocidade
- +5 HP Máximo

### `simular_batalha(user1_id, user2_id)`
Simula uma batalha completa com turnos.

```python
vencedor, rodadas, stats_final = simular_batalha("user1", "user2")
# vencedor: 1 ou 2
# rodadas: lista de strings descrevendo cada rodada
# stats_final: {"hp_final": 45, "hp_maximo": 100}
```

**Mecânica:**
1. Determina quem ataca primeiro (velocidade)
2. Itera até 20 turnos ou alguém chegar a 0 HP
3. Calcula dano: `Ataque - (Defesa * 0.5)`
4. Aplica variação de ±20% no dano

---

## 📱 Comandos Implementados

### `/perfil`
- **Função:** `perfil(interaction)`
- **Dados usados:** Level, XP, Stats, Wins/Losses/Streak
- **Salva:** Não
- **Arquivo:** `main.py` linha ~545

### `/stats [usuario]`
- **Função:** `stats(interaction, usuario)`
- **Parâmetro:** usuario (opcional, padrão: autor)
- **Retorna:** Stats totais e itens
- **Arquivo:** `main.py` linha ~570

### `/loja`
- **Função:** `loja(interaction)`
- **Retorna:** Lista de todos os items
- **Não permite comprar:** Em desenvolvimento
- **Arquivo:** `main.py` linha ~600

### `/placar`
- **Função:** `placar(interaction)`
- **Retorna:** Top 10 por wins
- **Limite:** 10 pessoas
- **Nota:** Usa `bot.fetch_user()` (pode ser lento)
- **Arquivo:** `main.py` linha ~630

### `/batalha @usuario`
- **Função:** `batalha(interaction, opponent)`
- **Validações:**
  - Não pode lutar com si mesmo
  - Não pode lutar contra bots
  - Cooldown de 5 minutos
- **Recompensa:** XP baseado em nível
- **Arquivo:** `main.py` linha ~565

### `/meme`
- **Função:** `meme(interaction)`
- **API:** meme-api.com
- **Subreddits:** ["memes", "dankmemes", etc]
- **Timeout:** 5 segundos

### `/memebr` (NOVO)
- **Função:** `memebr(interaction)`
- **Subreddits BR:** ["brasil", "circojeca", etc]
- **Fallback:** Referências locais se API falhar
- **Arquivo:** `main.py` linha ~495

---

## 🎮 Event Handlers

### `on_ready()`
Sincroniza comandos com Discord quando o bot inicia.

```python
@bot.event
async def on_ready():
    await bot.tree.sync()  # Sincroniza slash commands
    print(f"✅ Online as {bot.user}")
```

### `on_message(message)`
Processa mensagens e adiciona XP aos usuários.

```python
@bot.event
async def on_message(message):
    if message.author.bot:
        return
    
    leveled_up = add_xp(message.author.id, 10)  # +10 XP por mensagem
    
    if leveled_up:
        await message.channel.send(f"🎉 {message.author.mention} leveled up!")
```

---

## 🔧 Como Modificar

### Adicionar novo comando:
```python
@bot.tree.command(name="meucomando", description="Descrição")
async def meucomando(interaction: discord.Interaction):
    await interaction.response.send_message("Resposta")
```

### Mudar XP de mensagem:
```python
# Linha onde tem "add_xp(message.author.id, 10)"
add_xp(message.author.id, 25)  # 25 XP por mensagem
```

### Mudar XP de batalha:
```python
# Dentro da função batalha, procure:
xp_vencedor = 30 + (player1["level"] if vencedor_num == 1 else player2["level"]) * 2
# Mude a fórmula, ex: xp_vencedor = 50 + (player1["level"] * 3)
```

### Mudar requisito de nível:
```python
# Dentro de add_xp, procure:
required_xp = max(level * 100, 1)
# Mude para, ex: required_xp = level * 150
```

### Adicionar novo item:
```python
ITEMS = {
    # ... items existentes
    "minha_arma": {
        "nome": "Minha Arma",
        "ataque": 50,
        "raridade": "épico",
        "emoji": "⚡"
    }
}
```

---

## 🐛 Debug & Troubleshooting

### Verificar dados de um usuário:
```python
# Adicione temporariamente no on_message:
print(xp_data[str(message.author.id)])
```

### Resetar dados de um usuário:
```python
# Dentro do bot:
xp_data.pop("123456789")  # Remove usuário
save_xp()  # Salva mudanças
```

### Ver token errado:
```
Erro: discord.errors.HTTPException: 401 Unauthorized
→ Token errado no .env
```

### Bot não vê mensagens:
```
Erro: commands não funcionam
→ Ativa "Message Content Intent" no Discord Developer Portal
```

---

## 📊 Performance

- **Memória:** ~1KB por usuário
- **Disco:** ~50KB por 100 usuários
- **Salvamento:** Automático após cada mudança
- **Leitura:** Instantânea (dados em memória)

---

## 🔐 Segurança

**NÃO FAZER:**
```
❌ Colocar token no código
❌ Fazer push de .env
❌ Compartilhar token em lugar público
```

**FAZER:**
```
✅ Usar .env com DISCORD_TOKEN=seu_token
✅ Adicionar .env ao .gitignore
✅ Rotacionar token se vazar
```

---

## 📚 Dependências

- `discord.py`: Para bot Discord
- `yt-dlp`: Para música (YouTube)
- `python-dotenv`: Para variáveis de ambiente
- `requests`: Para memes (API Reddit)

---

## 🚀 Melhorias Futuras

- [ ] Banco de dados SQL (PostgreSQL)
- [ ] Sistema de compra de items
- [ ] Items únicos por raridade
- [ ] Boss battles (PvE)
- [ ] Clãs/Times
- [ ] Torneios
- [ ] Spells/Magias
- [ ] Mais subreddits BR
- [ ] Dashboard web
- [ ] Bot multilingue

---

**Versão:** 2.0 RPG System
**Última Atualização:** 04/05/2026
**Mantido por:** Discord Bot Team

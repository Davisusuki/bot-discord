import discord
from discord.ext import commands
import os
import asyncio
import yt_dlp
from dotenv import load_dotenv
import json
import requests
import random
from datetime import datetime, timedelta

# ===================== CONFIG =====================

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

FFMPEG_PATH = os.path.join(os.path.dirname(__file__), "bin", "ffmpeg.exe")

intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

# NEVER use None here
bot = commands.Bot(command_prefix="!", intents=intents)

MAX_DURATION = 600        # 10 minutes
MAX_QUEUE = 100

queues = {}
xp_data = {}

XP_FILE = "xp_data.json"

# Load XP from file
if os.path.exists(XP_FILE):
    with open(XP_FILE, "r") as f:
        xp_data = json.load(f)

ytdlp_opts = {
    "format": "bestaudio",
    "quiet": True
}

ffmpeg_opts = {
    "before_options": "-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5",
    "options": "-vn"
}

# ===================== ITEMS & RARIDADES =====================

ITEMS = {
    "espada_ferro": {"nome": "Espada de Ferro", "ataque": 10, "raridade": "comum", "emoji": "🗡️"},
    "escudo_bronze": {"nome": "Escudo de Bronze", "defesa": 15, "raridade": "comum", "emoji": "🛡️"},
    "espada_ouro": {"nome": "Espada de Ouro", "ataque": 25, "raridade": "raro", "emoji": "⚔️"},
    "escudo_diamante": {"nome": "Escudo de Diamante", "defesa": 40, "raridade": "raro", "emoji": "💎🛡️"},
    "capa_velocidade": {"nome": "Capa de Velocidade", "velocidade": 20, "raridade": "raro", "emoji": "👕⚡"},
    "armadura_lendaria": {"nome": "Armadura Lendária", "defesa": 60, "ataque": 15, "raridade": "lendário", "emoji": "🔱"},
}

RARIDADES_CORES = {
    "comum": discord.Color.dark_gray(),
    "raro": discord.Color.blue(),
    "épico": discord.Color.purple(),
    "lendário": discord.Color.gold()
}

# ===================== MEMES BR 2026 =====================

MEMES_BR = {
    "subreddits": ["brasil", "BrasilMemesnomemes", "circojeca", "MemesElectorais2026", "BR_COMUNISTA"],
    "referencias": [
        {"titulo": "2026 é ano de eleição!", "desc": "Time A vs Time B na disputa presidencial"},
        {"titulo": "Políticos em 2026", "desc": "Promessas, promessas, promessas..."},
        {"titulo": "Inflação 2026", "desc": "Café a R$50 reais"},
        {"titulo": "Ar condicionado BR", "desc": "Quente pra caramba!"},
        {"titulo": "Burrice coletiva", "desc": "A especialidade brasileira"},
    ]
}

# ===================== FUNCTIONS =====================

def save_xp():
    with open(XP_FILE, "w") as f:
        json.dump(xp_data, f, indent=4)

def init_player(user_id):
    """Inicializa um novo jogador com stats básicos"""
    user_id = str(user_id)
    if user_id not in xp_data:
        xp_data[user_id] = {
            "xp": 0,
            "level": 1,
            "ataque": 10,
            "defesa": 10,
            "velocidade": 10,
            "hp_max": 100,
            "items": {},
            "wins": 0,
            "losses": 0,
            "ultima_batalha": None,
            "streak": 0
        }
        save_xp()
    return xp_data[user_id]

def get_stats_totais(user_id):
    """Retorna stats total (base + items)"""
    user_id = str(user_id)
    init_player(user_id)
    player = xp_data[user_id]
    
    ataque = player.get("ataque", 10)
    defesa = player.get("defesa", 10)
    velocidade = player.get("velocidade", 10)
    
    # Bônus dos items
    for item_id in player.get("items", {}):
        if item_id in ITEMS:
            ataque += ITEMS[item_id].get("ataque", 0)
            defesa += ITEMS[item_id].get("defesa", 0)
            velocidade += ITEMS[item_id].get("velocidade", 0)
    
    return {"ataque": ataque, "defesa": defesa, "velocidade": velocidade}

def search_music(search):
    with yt_dlp.YoutubeDL(ytdlp_opts) as ydl:
        info = ydl.extract_info(f"ytsearch:{search}", download=False)["entries"][0]

    if info.get("duration") and info["duration"] > MAX_DURATION:
        return None, "⏱️ Song too long."

    return {
        "url": info["webpage_url"],
        "title": info["title"],
        "thumb": info.get("thumbnail"),
        "author": None
    }, None


def add_xp(user_id, amount=10):
    user_id = str(user_id)
    init_player(user_id)
    
    xp_data[user_id]["xp"] += amount

    level = xp_data[user_id]["level"]
    required_xp = max(level * 100, 1)

    leveled_up = False
    while xp_data[user_id]["xp"] >= required_xp:
        xp_data[user_id]["xp"] -= required_xp
        xp_data[user_id]["level"] += 1
        level = xp_data[user_id]["level"]
        required_xp = max(level * 100, 1)
        leveled_up = True
        
        # Aumenta stats ao subir de nível
        xp_data[user_id]["ataque"] += 2
        xp_data[user_id]["defesa"] += 1
        xp_data[user_id]["velocidade"] += 1
        xp_data[user_id]["hp_max"] += 5

    save_xp()
    return leveled_up

def simular_batalha(user1_id, user2_id):
    """Simula uma batalha entre dois jogadores com turnos"""
    user1_id = str(user1_id)
    user2_id = str(user2_id)
    
    init_player(user1_id)
    init_player(user2_id)
    
    p1 = xp_data[user1_id]
    p2 = xp_data[user2_id]
    
    stats1 = get_stats_totais(user1_id)
    stats2 = get_stats_totais(user2_id)
    
    hp1 = p1.get("hp_max", 100)
    hp2 = p2.get("hp_max", 100)
    
    rodadas = []
    turno = 1
    max_turnos = 20
    
    # Determina quem ataca primeiro
    primeiro = 1 if stats1["velocidade"] >= stats2["velocidade"] else 2
    
    while hp1 > 0 and hp2 > 0 and turno <= max_turnos:
        if primeiro == 1:
            # Jogador 1 ataca
            dano_base = random.randint(int(stats1["ataque"] * 0.8), int(stats1["ataque"] * 1.2))
            defesa = int(stats2["defesa"] * 0.5)
            dano_final = max(1, dano_base - defesa)
            hp2 -= dano_final
            rodadas.append(f"**Rodada {turno}:** Jogador 1 ataca com {dano_final} de dano!")
            
            if hp2 <= 0:
                break
            
            # Jogador 2 contra-ataca
            dano_base = random.randint(int(stats2["ataque"] * 0.8), int(stats2["ataque"] * 1.2))
            defesa = int(stats1["defesa"] * 0.5)
            dano_final = max(1, dano_base - defesa)
            hp1 -= dano_final
            rodadas.append(f"Jogador 2 contra-ataca com {dano_final} de dano!")
        else:
            # Jogador 2 ataca primeiro
            dano_base = random.randint(int(stats2["ataque"] * 0.8), int(stats2["ataque"] * 1.2))
            defesa = int(stats1["defesa"] * 0.5)
            dano_final = max(1, dano_base - defesa)
            hp1 -= dano_final
            rodadas.append(f"**Rodada {turno}:** Jogador 2 ataca com {dano_final} de dano!")
            
            if hp1 <= 0:
                break
            
            # Jogador 1 contra-ataca
            dano_base = random.randint(int(stats1["ataque"] * 0.8), int(stats1["ataque"] * 1.2))
            defesa = int(stats2["defesa"] * 0.5)
            dano_final = max(1, dano_base - defesa)
            hp2 -= dano_final
            rodadas.append(f"Jogador 1 contra-ataca com {dano_final} de dano!")
        
        turno += 1
    
    if hp1 > 0:
        return 1, rodadas, {"hp_final": hp1, "hp_maximo": p1.get("hp_max", 100)}
    else:
        return 2, rodadas, {"hp_final": hp2, "hp_maximo": p2.get("hp_max", 100)}


async def play_next(guild, channel):
    queue = queues.get(guild.id)

    if not queue:
        await asyncio.sleep(5)
        if guild.voice_client:
            await guild.voice_client.disconnect()
        return

    music = queue.pop(0)

    with yt_dlp.YoutubeDL(ytdlp_opts) as ydl:
        info = ydl.extract_info(music["url"], download=False)
        audio_url = info["url"]

    source = discord.FFmpegOpusAudio(
        audio_url,
        executable=FFMPEG_PATH,
        **ffmpeg_opts
    )

    vc = guild.voice_client

    def after(error):
        if error:
            print("Audio error:", error)
        asyncio.run_coroutine_threadsafe(
            play_next(guild, channel),
            bot.loop
        )

    vc.play(source, after=after)

    embed = discord.Embed(
        title="▶️ Now playing",
        description=music["title"],
        color=discord.Color.green()
    )
    embed.set_thumbnail(url=music["thumb"])
    embed.set_footer(text=f"Requested by {music['author']}")
    await channel.send(embed=embed)

# ===================== GIFS =====================

GIFS_COMPARTILHADOS = [
    "https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExaHIxNnA0MnV2Z3J5dzgweHV3OHRvd3FpbTE1enJ3cnkwb285aG56MyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/jcZWu7U5N7aq9h2Dlt/giphy.gif",
    "https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExa202NW40bWg3NmR6ZmhhZWE4MzI1a21nZ3VyY2dhemhzbjJidzZtcyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/oJAb76B0vpLc2BGFSi/giphy.gif",
    "https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExOHpvbjNyNnM5c3BycTV3dHgxeTd0MHpyMWhoMThpc3p3Ymh0Zm5qMCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/51DjsXLhUfFozdos7F/giphy.gif",
]

PROFILE_GIFS = {
    1: GIFS_COMPARTILHADOS[0],
    2: GIFS_COMPARTILHADOS[1],
    3: GIFS_COMPARTILHADOS[2],
    # Add more for higher levels
}

# ===================== EVENTS =====================

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"✅ Online as {bot.user}")


@bot.event
async def on_message(message):
    if message.author.bot:
        return

    leveled_up = add_xp(message.author.id, 10)

    if leveled_up:
        await message.channel.send(
            f"🎉 {message.author.mention} leveled up!"
        )

    await bot.process_commands(message)

# ===================== COMMANDS =====================

@bot.tree.command(name="perfil", description="Shows your profile and level")
async def perfil(interaction: discord.Interaction):
    user = interaction.user
    user_id = str(user.id)
    
    init_player(user_id)
    player = xp_data[user_id]
    stats = get_stats_totais(user_id)

    level = player["level"]
    xp = player["xp"]
    required_xp = max(level * 100, 1)

    gif_url = PROFILE_GIFS.get(level, PROFILE_GIFS[1])

    embed = discord.Embed(
        title=f"⚔️ {user.display_name}'s Profile",
        description=f"**Level:** {level}\n**XP:** {xp}/{required_xp}",
        color=discord.Color.blue()
    )
    embed.add_field(name="📊 Stats", value=f"**Ataque:** {stats['ataque']}\n**Defesa:** {stats['defesa']}\n**Velocidade:** {stats['velocidade']}", inline=False)
    embed.add_field(name="⚡ Batalhas", value=f"**Wins:** {player.get('wins', 0)}\n**Losses:** {player.get('losses', 0)}\n**Streak:** {player.get('streak', 0)}", inline=False)
    embed.set_image(url=gif_url)
    embed.set_footer(text="Discord Bot RPG | 2026")

    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="stats", description="Shows detailed battle stats")
async def stats(interaction: discord.Interaction, usuario: discord.Member = None):
    """Mostra os stats detalhados de um jogador"""
    if usuario is None:
        usuario = interaction.user
    
    user_id = str(usuario.id)
    init_player(user_id)
    
    player = xp_data[user_id]
    stats = get_stats_totais(user_id)
    
    embed = discord.Embed(
        title=f"📊 Stats de {usuario.display_name}",
        color=discord.Color.blue()
    )
    
    embed.add_field(
        name="⚔️ Battle Stats",
        value=f"**Ataque:** {stats['ataque']}\n**Defesa:** {stats['defesa']}\n**Velocidade:** {stats['velocidade']}\n**HP Max:** {player.get('hp_max', 100)}",
        inline=True
    )
    
    embed.add_field(
        name="📈 Progression",
        value=f"**Level:** {player['level']}\n**XP:** {player['xp']}/{max(player['level'] * 100, 1)}\n**Wins:** {player.get('wins', 0)}\n**Losses:** {player.get('losses', 0)}",
        inline=True
    )
    
    if player.get("items"):
        items_txt = "\n".join([f"{ITEMS[item].get('emoji', '📦')} {ITEMS[item]['nome']}" for item in player["items"]])
        embed.add_field(name="🎁 Itens", value=items_txt, inline=False)
    
    embed.set_footer(text="Sistema RPG 2026")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="loja", description="Buys items to increase stats")
async def loja(interaction: discord.Interaction):
    """Mostra itens disponíveis na loja"""
    user_id = str(interaction.user.id)
    init_player(user_id)
    
    embed = discord.Embed(
        title="🏪 Loja de Itens RPG 2026",
        description="Use `/comprar item_id` para comprar",
        color=discord.Color.gold()
    )
    
    for idx, (item_id, item_data) in enumerate(ITEMS.items(), 1):
        stats_txt = []
        if item_data.get("ataque"):
            stats_txt.append(f"⚔️ +{item_data['ataque']} Ataque")
        if item_data.get("defesa"):
            stats_txt.append(f"🛡️ +{item_data['defesa']} Defesa")
        if item_data.get("velocidade"):
            stats_txt.append(f"⚡ +{item_data['velocidade']} Velocidade")
        
        stats_str = " | ".join(stats_txt) if stats_txt else "Comum"
        
        embed.add_field(
            name=f"{item_data['emoji']} {item_data['nome']} `[{item_id}]`",
            value=f"*{item_data['raridade'].upper()}*\n{stats_str}",
            inline=True
        )
    
    embed.set_footer(text="Em breve: Sistema de compra com XP!")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="placar", description="Shows global battle rankings")
async def placar(interaction: discord.Interaction):
    """Mostra o placar global de vitórias"""
    if not xp_data:
        await interaction.response.send_message("Nenhum dado de batalha ainda!")
        return
    
    # Ordena por wins
    ranking = sorted(
        [(uid, p.get("wins", 0), p.get("level", 1)) for uid, p in xp_data.items()],
        key=lambda x: x[1],
        reverse=True
    )[:10]
    
    embed = discord.Embed(
        title="🏆 Placar Global - Maiores Vencedores 2026",
        color=discord.Color.gold()
    )
    
    for idx, (uid, wins, level) in enumerate(ranking, 1):
        try:
            user = await bot.fetch_user(int(uid))
            medals = "🥇" if idx == 1 else "🥈" if idx == 2 else "🥉" if idx == 3 else f"{idx}️⃣"
            embed.add_field(
                name=f"{medals} {user.display_name}",
                value=f"**{wins}** Vitórias | Level {level}",
                inline=False
            )
        except:
            pass
    
    embed.set_footer(text="Atualizado em tempo real")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="play", description="Plays a song from YouTube")
@discord.app_commands.describe(search="Song name or URL")
async def play(interaction: discord.Interaction, search: str):
    # Defer the response to avoid timeout (extends to 15 minutes)
    await interaction.response.defer()
    
    if not interaction.user.voice:
        await interaction.followup.send("You need to be in a voice channel!")
        return

    vc = interaction.guild.voice_client
    if not vc:
        vc = await interaction.user.voice.channel.connect()

    music, error = search_music(search)
    if error:
        await interaction.followup.send(error)
        return

    music["author"] = interaction.user.mention

    if interaction.guild.id not in queues:
        queues[interaction.guild.id] = []

    queues[interaction.guild.id].append(music)

    if not vc.is_playing():
        await play_next(interaction.guild, interaction.channel)

    embed = discord.Embed(
        title="🎵 Song added to queue",
        description=music["title"],
        color=discord.Color.green()
    )
    embed.set_thumbnail(url=music["thumb"])
    embed.set_image(url=random.choice(GIFS_COMPARTILHADOS))
    await interaction.followup.send(embed=embed)

@bot.tree.command(name="xp", description="Solo leveling system - shows your progress")
async def xp_command(interaction: discord.Interaction):
    user_id = str(interaction.user.id)
    if user_id not in xp_data:
        xp_data[user_id] = {"xp": 0, "level": 1}

    level = xp_data[user_id]["level"]
    xp = xp_data[user_id]["xp"]
    required_xp = max(level * 100, 1)

    embed = discord.Embed(
        title=f"{interaction.user.display_name}'s Solo Leveling",
        description=f"**Current Level:** {level}\n**XP:** {xp}/{required_xp}\n**Next Level:** {required_xp - xp} XP remaining",
        color=discord.Color.purple()
    )
    embed.set_footer(text="Keep interacting to gain XP!")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="meme", description="Sends a current 2026 meme")
async def meme(interaction: discord.Interaction):
    subreddits = ["memes", "dankmemes", "ProgrammerHumor", "wholesomememes", "meirl", "AdviceAnimals"]
    subreddit = random.choice(subreddits)
    try:
        response = requests.get(f"https://meme-api.com/gimme/{subreddit}", timeout=5)
        if response.status_code == 200:
            data = response.json()
            embed = discord.Embed(
                title=data.get("title", "Current Meme"),
                color=discord.Color.random()
            )
            embed.set_image(url=data["url"])
            embed.set_footer(text=f"Subreddit: r/{data.get('subreddit', subreddit)} | 2026 Memes!")
            await interaction.response.send_message(embed=embed)
        else:
            await interaction.response.send_message("Error fetching meme. Try again!")
    except:
        await interaction.response.send_message("Meme API error!")

@bot.tree.command(name="memebr", description="Sends a 2026 Brazilian meme 🇧🇷")
async def memebr(interaction: discord.Interaction):
    """Envia memes sobre Brasil 2026"""
    try:
        # Tenta pegar de subreddits brasileiros
        subreddit = random.choice(MEMES_BR["subreddits"])
        response = requests.get(f"https://meme-api.com/gimme/{subreddit}", timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            embed = discord.Embed(
                title=data.get("title", "Meme BR 2026"),
                color=discord.Color.green()
            )
            embed.set_image(url=data["url"])
            embed.set_footer(text=f"r/{data.get('subreddit', subreddit)} | Brasil 2026 🇧🇷")
            await interaction.response.send_message(embed=embed)
        else:
            # Se falhar, usa uma referência local
            ref = random.choice(MEMES_BR["referencias"])
            embed = discord.Embed(
                title=f"🇧🇷 {ref['titulo']}",
                description=ref["desc"],
                color=discord.Color.green()
            )
            embed.set_footer(text="Brasil 2026 | Meme Clássico BR")
            await interaction.response.send_message(embed=embed)
    except:
        # Fallback para referências locais
        ref = random.choice(MEMES_BR["referencias"])
        embed = discord.Embed(
            title=f"🇧🇷 {ref['titulo']}",
            description=ref["desc"],
            color=discord.Color.green()
        )
        embed.set_footer(text="Brasil 2026 | Meme BR")
        await interaction.response.send_message(embed=embed)

@bot.tree.command(name="batalha", description="Challenges another user to an XP battle")
@discord.app_commands.describe(opponent="User to challenge")
async def batalha(interaction: discord.Interaction, opponent: discord.Member):
    """Sistema de batalha elaborado com turnos, stats e recompensas"""
    if opponent == interaction.user:
        await interaction.response.send_message("❌ Você não pode lutar com você mesmo!")
        return
    
    if opponent.bot:
        await interaction.response.send_message("❌ Você não pode lutar contra bots!")
        return

    user_id = str(interaction.user.id)
    opp_id = str(opponent.id)

    # Verifica cooldown
    init_player(user_id)
    init_player(opp_id)
    
    player1 = xp_data[user_id]
    player2 = xp_data[opp_id]
    
    # Cooldown de 5 minutos entre batalhas
    if player1.get("ultima_batalha"):
        ultima = datetime.fromisoformat(player1["ultima_batalha"])
        if datetime.now() - ultima < timedelta(minutes=5):
            await interaction.response.send_message(f"⏱️ Você precisa esperar mais {int((timedelta(minutes=5) - (datetime.now() - ultima)).total_seconds() / 60)} minutos!")
            return

    # Simula a batalha
    vencedor_num, rodadas, stats_final = simular_batalha(user_id, opp_id)
    
    vencedor_id = user_id if vencedor_num == 1 else opp_id
    perdedor_id = opp_id if vencedor_num == 1 else user_id
    
    vencedor = interaction.user if vencedor_num == 1 else opponent
    perdedor = opponent if vencedor_num == 1 else interaction.user
    
    # Calcula recompensa baseada no nível
    xp_vencedor = 30 + (player1["level"] if vencedor_num == 1 else player2["level"]) * 2
    xp_perdedor = 10  # Consolation XP
    
    # Atualiza stats
    xp_data[vencedor_id]["wins"] = xp_data[vencedor_id].get("wins", 0) + 1
    xp_data[vencedor_id]["streak"] = xp_data[vencedor_id].get("streak", 0) + 1
    xp_data[perdedor_id]["losses"] = xp_data[perdedor_id].get("losses", 0) + 1
    xp_data[perdedor_id]["streak"] = 0
    
    xp_data[vencedor_id]["ultima_batalha"] = datetime.now().isoformat()
    xp_data[perdedor_id]["ultima_batalha"] = datetime.now().isoformat()
    
    add_xp(vencedor_id, xp_vencedor)
    add_xp(perdedor_id, xp_perdedor)
    
    # Cria a descrição das rodadas (máximo 10 últimas)
    rodadas_txt = "\n".join(rodadas[-10:])
    
    embed = discord.Embed(
        title="⚔️ BATALHA RPG 2026",
        color=discord.Color.red()
    )
    
    embed.add_field(
        name="🏆 RESULTADO",
        value=f"**VENCEDOR:** {vencedor.mention}\n**PERDEDOR:** {perdedor.mention}",
        inline=False
    )
    
    embed.add_field(
        name="💥 Resumo da Batalha",
        value=rodadas_txt,
        inline=False
    )
    
    embed.add_field(
        name="⭐ Recompensas",
        value=f"{vencedor.mention}: **+{xp_vencedor} XP** 🎉\n{perdedor.mention}: **+{xp_perdedor} XP** (consolação)",
        inline=False
    )
    
    embed.set_image(url=random.choice(GIFS_COMPARTILHADOS))
    embed.set_footer(text=f"Streak do {vencedor.name}: {xp_data[vencedor_id]['streak']} 🔥")
    
    await interaction.response.send_message(embed=embed)

bot.run(TOKEN)

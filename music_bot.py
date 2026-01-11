import discord
from discord.ext import commands
import yt_dlp

# ---------- НАСТРОЙКИ ----------

TOKEN = "MTQ1OTg4MTg0MjUyOTQwNzEwMg.GNYoyX.IoVbiqzvVesgECksrh-_tPcdu46w9KmgqnikrA"
PREFIX = "!"

YDL_OPTIONS = {
    "format": "bestaudio/best",
    "quiet": True,
    "noplaylist": True,
}

FFMPEG_OPTIONS = {
    "before_options": "-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5",
    "options": "-vn",
}

# ---------- BOT ----------

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=PREFIX, intents=intents)

# ---------- EVENTS ----------

@bot.event
async def on_ready():
    print(f"Бот запущен как {bot.user}")

# ---------- COMMANDS ----------

@bot.command()
async def join(ctx):
    if ctx.author.voice is None:
        await ctx.send("Ты не в голосовом канале")
        return

    if ctx.voice_client is not None:
        return

    await ctx.author.voice.channel.connect()

@bot.command()
async def leave(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()

@bot.command()
async def play(ctx, *, query: str):
    if ctx.author.voice is None:
        await ctx.send("Ты не в голосовом канале")
        return

    if ctx.voice_client is None:
        await ctx.author.voice.channel.connect()

    vc = ctx.voice_client

    if vc.is_playing():
        vc.stop()

    # Если не ссылка — ищем на YouTube
    if not query.startswith("http"):
        query = f"ytsearch1:{query}"

    with yt_dlp.YoutubeDL(YDL_OPTIONS) as ydl:
        info = ydl.extract_info(query, download=False)

        # если поиск — берём первый результат
        if "entries" in info:
            info = info["entries"][0]

        audio_url = info["url"]

    source = await discord.FFmpegOpusAudio.from_probe(
        audio_url,
        **FFMPEG_OPTIONS
    )

    vc.play(source)

@bot.command()
async def stop(ctx):
    if ctx.voice_client and ctx.voice_client.is_playing():
        ctx.voice_client.stop()

# ---------- RUN ----------

bot.run("MTQ1OTg4MTg0MjUyOTQwNzEwMg.GNYoyX.IoVbiqzvVesgECksrh-_tPcdu46w9KmgqnikrA")



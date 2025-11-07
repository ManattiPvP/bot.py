import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
client = commands.Bot(command_prefix='!', intents=intents)

guild_id = None  # 1220321348828663808

@client.event
async def on_ready():
    print(f"✅ ログイン成功: {client.user}")
    try:
        synced = await client.tree.sync(guild=discord.Object(id=guild_id)) if guild_id else await client.tree.sync()
        print(f"Slash commands synced: {len(synced)}")
    except Exception as e:
        print(f"コマンド同期エラー: {e}")

# ------------------
# /embed コマンド定義
# ------------------

@client.tree.command(name="embed", description="Embedメッセージを送信します。")
@app_commands.describe(
    title="Embedのタイトル (任意)",
    description="Embedの本文",
    color="カラーコード (例: #00FF00 または 0x00FF00)"
)
async def embed(interaction: discord.Interaction, description: str, title: str = None, color: str = None):
    try:
        color_value = 0x0099ff  # デフォルト
        if color:
            if color.startswith('#'):
                color_value = int(color.replace('#', ''), 16)
            elif color.startswith('0x'):
                color_value = int(color, 16)

        embed = discord.Embed(
            title=title if title else discord.Embed.Empty,
            description=description,
            color=color_value
        )
        embed.set_footer(text=f"Requested by {interaction.user.display_name}")
        embed.timestamp = discord.utils.utcnow()

        await interaction.response.send_message(embed=embed)

    except Exception as e:
        await interaction.response.send_message(f"⚠️ エラーが発生しました: {e}", ephemeral=True)

# ------------------
# /text コマンド定義
# ------------------

@client.tree.command(name="text", description="通常メッセージを送信します。")
@app_commands.describe(
    message="送信するテキスト内容"
)
async def text(interaction: discord.Interaction, message: str):
    try:
        await interaction.response.send_message(message)
    except Exception as e:
        await interaction.response.send_message(f"⚠️ エラーが発生しました: {e}", ephemeral=True)

client.run(TOKEN)

import discord
from discord.ext import commands

# You need to replace this with your bot's token
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"

# Replace this with the ID of your welcome channel
WELCOME_CHANNEL_ID = 1398800090239471616

# Set up the bot with intents
intents = discord.Intents.default()
intents.members = True # You must enable this in the Discord Developer Portal as well

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    """This function runs when the bot is ready and connected."""
    print(f'Logged in as {bot.user.name} ({bot.user.id})')
    print('------')

@bot.event
async def on_member_join(member):
    """This function runs every time a new member joins the server."""
    # Get the welcome channel
    welcome_channel = bot.get_channel(WELCOME_CHANNEL_ID)

    if welcome_channel:
        # Send a welcome message to the channel
        await welcome_channel.send(f'Welcome to the server, {member.mention}! We are glad to have you here.')

# Run the bot with your token
bot.run(BOT_TOKEN)
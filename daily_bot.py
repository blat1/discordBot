import discord
from discord.ext import tasks
import asyncio
import datetime
import os

# Ustawienia
TOKEN = "MTQyNzMzNTYwMTI3OTIwOTUzNg.GbWIBW.mNddkwJL1gqtQ8-8dYzsJc6_Vxueha8BmNpZmo"
CHANNEL_ID = 1412136188084486295

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Zalogowano jako {client.user}")
    
    # pobranie aktualnej daty
    now = datetime.datetime.now()
    date_today = now.strftime("%d.%m.%Y")
    
    # przygotowanie wiadomości
    message = f" {date_today} - Oliwer dalej jest cwelem."
    
    # wysłanie wiadomości
    channel = client.get_channel(CHANNEL_ID)
    if channel:
        await channel.send(message)
    
    # zakończenie bota po wysłaniu wiadomości
    await client.close()

# uruchomienie bota
client.run(TOKEN)

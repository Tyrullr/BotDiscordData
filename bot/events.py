import discord
from discord.ext import commands
from datetime import datetime, timezone

import sys; sys.path.append('..')
from database import db_manager

class DataCollector(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        print(f"Bot connecte et operationnel en tant que {self.bot.user}")

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot:
            return

        user_id = message.author.id
        username = message.author.display_name
        channel_id = message.channel.id
        timestamp = message.created_at.isoformat() 

        db_manager.insert_message(user_id, username, channel_id, timestamp)
        print(f"Nouveau message enregistre - User: {username}")
        
        
    @commands.Cog.listener()
    async def on_voice_state_update(self, member, before, after):
        if member.bot:
            return

        timestamp = datetime.now(timezone.utc).isoformat()

        if before.channel is None and after.channel is not None:
            db_manager.record_voice_join(member.id, after.channel.id, timestamp)
            print(f"Connexion vocale - User: {member.id}")

        elif before.channel is not None and after.channel is None:
            db_manager.record_voice_leave(member.id, before.channel.id, timestamp)
            print(f"Deconnexion vocale - User: {member.id}")

        elif before.channel is not None and after.channel is not None and before.channel != after.channel:
            db_manager.record_voice_leave(member.id, before.channel.id, timestamp)
            db_manager.record_voice_join(member.id, after.channel.id, timestamp)
            pass

    @commands.Cog.listener()
    async def on_member_join(self, member):
        timestamp = datetime.now(timezone.utc).isoformat()
        db_manager.insert_new_member(member.id, timestamp)
        print(f"Nouveau membre sur le serveur : {member.id}")

    @commands.Cog.listener()
    async def on_member_remove(self, member):
        timestamp = datetime.now(timezone.utc).isoformat()
        db_manager.record_member_leave(member.id, timestamp)
        print(f"Depart d'un membre : {member.id}")

async def setup(bot):
    await bot.add_cog(DataCollector(bot))
import discord
from discord.ext import commands
import asyncio

permisos = discord.Intents.default()
permisos.message_content = True
permisos.members = True 

Light = commands.Bot(command_prefix="+", intents=permisos)

@Light.event
async def on_ready():
    print(f"El nuevo mundo está cerca. {Light.user.name} ha despertado.")

@Light.command()
async def hola(ctx):
    await ctx.send("Soy Light Yagami. Juntos eliminaremos la maldad y crearemos un mundo perfecto. ¿Estás listo para ayudarme?")

@Light.command()
async def kira(ctx):
    await ctx.send("https://tenor.com/view/death-note-kira-anime-light-laugh-gif-22099540")

@Light.command()
async def muerte(ctx):
    await ctx.send(f"El fin ha llegado para alguien...")
    await ctx.send("https://tenor.com/view/death-note-gif-25596232")
    await ctx.send("¿A quién quieres eliminar? (Escribe el nombre o menciónalo)")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        msg = await Light.wait_for("message", check=check, timeout=30.0)
        target_name = msg.content

        member = None
        
        if msg.mentions:
            member = msg.mentions[0]
        else:
            member = discord.utils.get(ctx.guild.members, name=target_name)

        if member:
            if member.id == ctx.guild.owner_id:
                await ctx.send("No puedo eliminar al dueño del servidor. Sería un error en mis cálculos.")
            else:
                try:
                    await member.kick(reason="Su nombre fue escrito en la Death Note.")
                    await ctx.send(f"**{member.name}** ha sido eliminado. El mundo es un poco más limpio ahora.")
                except discord.Forbidden:
                    await ctx.send("No tengo los permisos suficientes (Hechicero o Administrador) para eliminar a este individuo.")
        else:
            await ctx.send(f"No pude encontrar a '{target_name}' en mis registros. Se ha salvado... por ahora.")

    except asyncio.TimeoutError:
        await ctx.send("Te has tardado demasiado. La oportunidad ha pasado.")

Light.run("MTQ3NDgwNjI1Mjg3Mjc5NDI2Ng.GYeynf.I0u25e1JPRXuJOEub5HGYsu27b4eAOyh9rERNs")

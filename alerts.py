from enforcement import get_alert_channel


async def alert_mods(message):
    channel = message.guild.get_channel(get_alert_channel(message.guild.id))
    if channel is not None:
        await channel.send(f"🚩 {message.author.mention} got a firm warning: {message.jump_url}")

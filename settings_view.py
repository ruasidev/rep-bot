import discord

import enforcement


class CutoffForm(discord.ui.Modal, title="Enforcement setup"):
    cutoff = discord.ui.TextInput(label="Star cutoff (1 to 5)")

    def __init__(self, channel):
        super().__init__()
        self.channel = channel

    async def on_submit(self, interaction):
        enforcement.save_settings(interaction.guild_id, self.channel.id, float(self.cutoff.value))
        await interaction.response.send_message("Settings saved!", ephemeral=True)

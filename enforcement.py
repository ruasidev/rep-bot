import db


def get_level(guild_id, user_id):
    channel_id, cutoff = db.get_settings(guild_id)
    rating = db.get_user_stats(guild_id, user_id).rating
    if rating < cutoff:
        return "firm"
    else:
        return "nudge"


def get_alert_channel(guild_id):
    channel_id, cutoff = db.get_settings(guild_id)
    return channel_id


def save_settings(guild_id, channel_id, cutoff):
    # keep the cutoff between 1 and 5
    if cutoff < 1:
        cutoff = 1
    if cutoff > 5:
        cutoff = 5
    db.save_settings(guild_id, channel_id, cutoff)

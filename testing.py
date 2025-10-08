from discord_send_message import DiscordWebhook

d = DiscordWebhook('automation_general')

# test error message
d.discord_message('Process Success')
d.discord_message('Process Failure', True)

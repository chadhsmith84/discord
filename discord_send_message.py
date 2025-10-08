import sys
import getopt
import requests
from dotenv import dotenv_values


class DiscordWebhook:
    def discord_message(self,
                        message: str,
                        error: bool = False):
        """
        if the error flag is True, the message will be sent with the red x background and
        the username will be prepended with ERROR
        :param message:
        :param error:
        :return:
        """
        content = {"content": message,
                   "username": f"{self.user}{' ERROR' if error else ''}",
                   "avatar_url": "{}".format(self.error_avatar_url if error else self.avatar_url),
                   "tts": self.tts
                   }

        result = requests.post(self.private_url,
                               json=content)

        try:
            result.raise_for_status()
        except requests.exceptions.HTTPError as e:
            print(e)

    def __init__(self,
                 channel: str,
                 user_name: str = None,
                 avatar_url: str = None,
                 error_avatar_url: str = None,
                 tts: bool = False):
        try:
            if not channel:
                raise ValueError('channel name must be defined')

            # load .env files
            config: dict = dotenv_values('.env')

            if channel.lower() not in config:
                raise KeyError(f'channel name {channel} not defined in .env file')

            # get webhook url from .env file
            self.private_url: str = config.get(channel.lower())

            # defining the username
            if user_name is None:
                self.user = 'Beanie Bot'  # we nickname our lab beanie bop
            else:
                self.user = user_name

            # avatar profile image
            self.avatar_url: str = "https://i.ibb.co/xHKPyQ0/green-check.png"  # green check
            self.error_avatar_url: str = "https://i.ibb.co/fGcXLcg/red-x.png"  # x with a red background

            if avatar_url is not None:
                self.avatar_url = avatar_url
            if error_avatar_url is not None:
                self.error_avatar_url = error_avatar_url

            # text to speech
            self.tts = tts

        except:
            raise


if __name__ == '__main__':
    opts, args = getopt.getopt(sys.argv[1:], '', ['channel=', 'user_name=', 'type=', 'message=', 'avatar_url=', 'error_avatar_url=', 'tts='])

    optsDict = {}
    optsDict.update(dict(opts))

    if '--channel' in optsDict:
        channel = optsDict['--channel'].lower()
        print('--channel value: {}'.format(channel))
    else:
        raise ValueError('--channel not passed. --channel "some channel" needed')

    if '--user_name' in optsDict:
        user_name = optsDict['--user_name']
        print('--user_name: {}'.format(user_name))
    else:
        user_name = None
        print(f'--project not passed. Using default user name')

    if '--type' in optsDict:
        message_type = optsDict['--type']
    else:
        message_type = None

    if '--message' in optsDict:
        message = optsDict['--message']
    else:
        raise ValueError('--message not passed. --message "Some Message" needed')

    if '--avatar_url' in optsDict:
        avatar_url = optsDict['--avatar_url']
    else:
        avatar_url = None
        print('--avatar_url not passed (will default to green check)')

    if '--error_avatar_url' in optsDict:
        error_avatar_url = optsDict['--error_avatar_url']
    else:
        error_avatar_url = None
        print('--error_avatar_url not passed (will default to x with red background)')

    if '--tts' in optsDict:
        tts = optsDict['--error_avatar_url']
    else:
        tts = False
        print('--tts not passed (will default to False)')

    try:
        d = DiscordWebhook(channel=client, user_name=user_name)

        if message_type is not None:
            d.discord_error(message)
        else:
            d.discord_message(message)
    except:
        raise

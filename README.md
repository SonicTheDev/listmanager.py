# listmanager.py

This is a simple Python package for interacting with the [Bot List Manager](https://botlist.app) API.

## SETUP GUIDE

#### INSTALL PACKAGE

> [!IMPORTANT]
> This package requires Python 3.8 or newer (discord.py requires Python 3.8 or newer anyways)

Install from Gitlab source:

```shell
$ pip install git+https://gitlab.com/shadowbotlist/listmanager.py.git
```

Install from Codeberg source:

```shell
$ pip install git+https://codeberg.org/sonicthehedgehog/listmanager.py.git
```

#### USAGE

Quick Basic Example:

```python
from listmanager import LMSet

BOTLISTMANAGER_TOKEN = ""

blmclient = LMSet(lmclient=client, token=BOTLISTMANAGER_TOKEN)
await blmclient.post_stats('1')
```

To get a blm token, run /apikey on [Bot List Manager#4855](https://discord.com/oauth2/authorize?client_id=1069537985701351493) if you have a bot submitted on a botlist and you will get an API key for using with the Bot List Manager API.

## LINKS

[ShadowBotList](https://discord.gg/JMaXqM6RBu) | [Bot List Manager](https://botlist.app)
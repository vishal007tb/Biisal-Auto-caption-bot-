# (c) @biisal
from os import getenv
import re

id_pattern = re.compile(r"^.\d+$")


def is_enabled(value, default):
    if value.lower() in ["true", "yes", "1", "enable", "y"]:
        return True
    elif value.lower() in ["false", "no", "0", "disable", "n"]:
        return False
    else:
        return default


ADMIN = int(getenv("ADMIN", "7406982863"))
API_ID = int(getenv("API_ID", "26992030"))
API_HASH = str(getenv("API_HASH", "4da7d71c6bc4512a886e41aca83a5ee3"))
BOT_TOKEN = str(getenv("BOT_TOKEN", "7506123133:AAG9j2awsRII_Qkr_FQzFocjnVvUjl78dvY"))
MONGO_DB = str(
    getenv(
        "MONGO_DB",
        "mongodb+srv://vijayk55059:NCsjctTsbuCRNCzR@cluster0.ajicvrt.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0",
    )
)
DEF_CAP = str(
    getenv(
        "DEF_CAP",
        "<b><a href='https://t.me/Deendayal_Hindi_Movies'>{file_name} Telegram : @Noobflix_Filter_Bot\n\nForward the file before Downloading.</a></b>",
    )
)


#bot.py
#@author: Marc Companys Gasulla
#@version: 1.0

import asyncio
import feedparser
from telegram.ext import Application

TOKEN = "BotFather /start and /newBot" #bottoken
CHAT_ID = "IDBot /start and /getId"  #chat or groupID
RSS_URL = "https://rss.nytimes.com/services/xml/rss/nyt/Technology.xml"

async def check_rss(bot):
    feed = feedparser.parse(RSS_URL)
    for entry in feed.entries[:3]:
        await bot.send_message(chat_id=CHAT_ID, text=f"📰 {entry.title}\n{entry.link}")

async def rss_loop(bot):
    while True:
        await check_rss(bot)
        await asyncio.sleep(60)

def main():
    app = Application.builder().token(TOKEN).build()
    bot = app.bot

    asyncio.get_event_loop().create_task(rss_loop(bot))

    print("Starting Bot")
    app.run_polling()  

if __name__ == "__main__":
    main()
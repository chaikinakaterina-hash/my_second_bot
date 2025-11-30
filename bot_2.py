import json
import os
import ssl
from random import randrange
from urllib.request import Request, urlopen
import vk_api
from dotenv import load_dotenv
from vk_api.longpoll import VkEventType, VkLongPoll
from youtubesearchpython import VideosSearch
from pyexpat.errors import messages

load_dotenv()
TOKEN = os.getenv('toke')
vk_session = vk_api.VkApi(token=TOKEN)
longpoll = VkLongPoll(vk_session)
vk = vk_session.get_api()


def open_pokemon():
    req = Request('https://pokeapi.co/api/v2/pokemon?limit=1000', headers={'User-Agent': 'Mozilla/5.0'})
    response = urlopen(req)
    pokemons = json.loads(response.read())['results']
    return pokemons

def find_pokemon(name, pokemons):
    req = Request(pokemon['url'], headers={'User-Agent': 'Mozilla/5.0'})
    response = urlopen(req)
    desc = json.loads(response.read())
    message = f"Имя: {desc['name']}\nРост: {desc['height']}\nВес: {desc['weight']}"
    return message

def find_video(name):
    link = VideosSearch(event.text, limit=1).result()['result'][0]['link']
    return link

pokemons = open_pokemon()

for event in longpoll.listen():
    if event.type == VkEventType.MESSAGE_NEW and event.to_me and event.text:
        vk.messages.send(user_id=event.user_id, message='Привет, готов к работе!', random_id=randrange(1, 10000))
        vk.messages.send(user_id=event.user_id, message='Я разбираюсь в покемонах и умею искать видео в ютубе.', random_id=randrange(1, 10000))
        if event.from_user:
            command = event.text.split()[0].lower()
            event.text = event.text[len(command) + 1:]
            if command == 'покемон':
                for pokemon in pokemons:
                    if pokemon['name'] == event.text:
                        message = find_pokemon(event.text, pokemons)
                        vk.messages.send(user_id=event.user_id, message=message, random_id=randrange(1, 100000))
                        break
            elif command == 'ютуб':
                link = find_video(event.text)
                vk.messages.send(user_id=event.user_id, message=link, random_id=randrange(1, 100000))
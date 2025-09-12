from django.shortcuts import render
import requests
from bs4 import BeautifulSoup
import json

# Create your views here.


def index(request):
    guitar_list = []
    url = "https://www.91pu.com.tw/ajaxapi/gettones.php"
    for i in range(1, 2):
        form_data = {"number": "100", "page": f"{i}", "order": "hot", "sorttype": "4"}

        resp = requests.post(url, form_data)
        resp.encoding = "utf-8"
        soup = BeautifulSoup(resp.text, "lxml")

        text = soup.find("p").text
        guitar = json.loads(text)["list"]
        for i in guitar:
            song_name = i["name"]
            song_url = "https://www.91pu.com.tw/" + i["url"]
            singer = i["singer"]
            singer_url = "https://www.91pu.com.tw/" + i["singerurl"]
            singer_face = i["singerface"]
            guitar_list.append([song_name, song_url, singer, singer_url, singer_face])
    result = {"guitar_list": guitar_list}

    return render(request, "guitar/guitar.html", result)


def find_singer_song(request, singer_url):
    song_list = []

    song = singer_url
    url = f"https://www.91pu.com.tw/plus/search.php?keyword={song}&searchtype=&channeltype=0&orderby=&kwtype=0&pagesize=20&typeid=13&TotalResult=223&PageNo=1"

    resp = requests.get(url)
    soup = BeautifulSoup(resp.text, "lxml")
    page = int(soup.find("div", class_="page").find_all("a")[-2].text)

    for i in range(1, page + 1):
        url = f"https://www.91pu.com.tw/plus/search.php?keyword={song}&searchtype=&channeltype=0&orderby=&kwtype=0&pagesize=20&typeid=13&TotalResult=223&PageNo={i}"

        resp = requests.get(url)
        soup = BeautifulSoup(resp.text, "lxml")

        for i in soup.find(id="songlist").find_all("tr"):
            song_name = i.find("td").text
            singer = i.find_all("td")[1].text
            Lyrics = i.find_all("td")[2].text
            compose = i.find_all("td")[3].text
            view = i.find_all("td")[4].text
            song_list.append([song_name, singer, Lyrics, compose, view])
    result = {"song_list": song_list}
    return render(request, "guitar/singer.html", result)

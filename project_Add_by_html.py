import re
from pyfiglet import Figlet
import os
import yt_dlp
import ffmpeg
import eel

'''created by Md.Tonmoy Alam Taj :)'''

eel.init(".")

@eel.expose
def vidio_link_cheker(link):
    pattern_checker = re.search(
        pattern=r"^https?://(www\.)?(youtube\.com|youtu\.be)/.+$", string=link)
    if pattern_checker:
        runining = Figlet(font='standard')
        return (runining.renderText('Ok'), " :) Your Program is running. :) ", True)

    else:
        runining = Figlet(font='standard')
        return (runining.renderText('No'), " :( The link is invalid :( ", False)

puntuation_list = [',', '.', '/', '?', '!', '#',
                   '(', ')', '{', '}', ':', ";", '"', "'", '-', '<', ">",
                   '@', "/", '$', "%", '^', '&', '*', ']', '[', '|']

formate='bestvideo'

@eel.expose
def vq_1080p():
    global formate
    formate = 'bestvideo[height<=1080]'
    return ":) great the vidio quality is  1080p"
@eel.expose
def vq_720p():
    global formate
    formate = 'bestvideo[height<=720]'
    return ":) great the vidio quality is  720p"
@eel.expose
def vq_480p():
    global formate
    formate = 'bestvideo[height<=480]'
    return ":) great the vidio quality is  420p"
@eel.expose
def vq_worst():
    global formate
    formate = 'worstvideo'
    return ":) great the vidio quality is  less than 420p"
@eel.expose
def vq_best():
    global formate
    formate = 'bestvideo'
    return ":) great the vidio quality is  over 1080p"

file_formate = 'mp4'

@eel.expose
def ff_mp4():
    global file_formate
    file_formate = "mp4"
    return ":) Great choice your video will be <.mp4> formate. :)"

@eel.expose
def ff_mkv():
    global file_formate
    file_formate = "mkv"
    return ":)  Great choice your video will be <.mkv> formate. :)"

@eel.expose
def ff_webm():
    global file_formate
    file_formate = "webm"
    return ":)  Great choice your video will be <.webm> formate. :)"

@eel.expose
def ff_mov():
    global file_formate
    file_formate = "mov"
    return ":)  Great choice your video will be <.mov> formate. :)"

@eel.expose
def file_downloader(link, fileName):
    if not link or not link.strip():
        return ":( Sorry I don't find any link"
    templorary_vidio = 't.mp4'
    templorary_audio = 't.m4a'

    fileName = fileName.replace(' ', '_')
    for i in puntuation_list:
        fileName = fileName.replace(i, '')
    fileName = f"{fileName}.{file_formate}"

    # main command

    for_vidio_command = {
        'format': formate,
        'outtmpl':  templorary_vidio,
        'cookiefile': 'cookies.txt'
    }
    for_audio_command = {
        'format': 'bestaudio',
        'outtmpl': templorary_audio,
        'cookiefile': 'cookies.txt'
    }

    try:
        with yt_dlp.YoutubeDL(for_vidio_command) as vidio:
            vidio.download([link])
        with yt_dlp.YoutubeDL(for_audio_command) as Audio:
            Audio.download([link])

        vd = ffmpeg.input(templorary_vidio)
        ao = ffmpeg.input(templorary_audio)
        ffmpeg.output(
            vd,
            ao,
            fileName,
            vcodec='copy',
            acodec='aac'
        ).run(overwrite_output=True)

    except Exception as Error:
        pass

    finally:
        if os.path.exists(templorary_audio):
            os.remove(templorary_audio)

        if os.path.exists(templorary_vidio):
            os.remove(templorary_vidio)


eel.start("main.html",size=(1000,800))
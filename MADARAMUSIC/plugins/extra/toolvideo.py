# -----------------------------------------------
# 🔸 SHUBH MUSIC BOT
# 🔹 Developed & Owned by: MADARA
# 📅 Copyright © 2025 – All Rights Reserved
# -----------------------------------------------

import os
import speech_recognition as sr
from pydub import AudioSegment
from pyrogram import filters
from pyrogram.types import Message

# Import app from your package
from MADARAMUSIC import app


def convert_video_to_text(video_path):
    audio = AudioSegment.from_file(video_path)
    audio.export("audio.wav", format="wav")
    
    recognizer = sr.Recognizer()
    with sr.AudioFile("audio.wav") as source:
        audio_data = recognizer.record(source)
        
    text = recognizer.recognize_google(audio_data)
    
    # Cleanup temp audio file
    if os.path.exists("audio.wav"):
        os.remove("audio.wav")
        
    return text


@app.on_message(filters.command("vtxt") & filters.reply)
def convert_video_to_text_cmd(_, message: Message):
    if not message.reply_to_message or not (message.reply_to_message.video or message.reply_to_message.document):
        return message.reply_text("Please reply to a valid video file.")

    msg = message.reply_text("Processing video to text...")
    video_path = message.reply_to_message.download("video.mp4")

    try:
        text_result = convert_video_to_text(video_path)

        with open("file.txt", "w", encoding="utf-8") as file:
            file.write(text_result)
            
        message.reply_document("file.txt")
    except Exception as e:
        message.reply_text(f"Error converting video: {e}")
    finally:
        # Cleanup temporary files
        if os.path.exists(video_path):
            os.remove(video_path)
        if os.path.exists("file.txt"):
            os.remove("file.txt")
        msg.delete()


@app.on_message(filters.command("remove", prefixes="/") & filters.reply)
def remove_media(client, message: Message):
    replied_message = message.reply_to_message

    if replied_message.video:
        if len(message.command) > 1:
            command = message.command[1].lower()
            if command == "audio":
                file_path = app.download_media(replied_message.video)
                audio = AudioSegment.from_file(file_path)
                audio = audio.set_channels(1)
                audio.export("output.mp3", format="mp3")
                app.send_audio(message.chat.id, "output.mp3")
                
                if os.path.exists(file_path):
                    os.remove(file_path)
                if os.path.exists("output.mp3"):
                    os.remove("output.mp3")

            elif command == "video":
                file_path = app.download_media(replied_message.video)
                os.system(f"ffmpeg -i {file_path} -c copy -an output.mp4")
                app.send_video(message.chat.id, "output.mp4")
                
                if os.path.exists(file_path):
                    os.remove(file_path)
                if os.path.exists("output.mp4"):
                    os.remove("output.mp4")
            else:
                app.send_message(message.chat.id, "Invalid command. Please use either `/remove audio` or `/remove video`.")
        else:
            app.send_message(message.chat.id, "Please specify whether to remove audio or video using `/remove audio` or `/remove video`.")
    else:
        app.send_message(message.chat.id, "The replied message is not a video.")

from websocket.chat import router as chat_router
from websocket.music_room import router as room_router

import os
import shutil

from fastapi import FastAPI
from fastapi import Request
from fastapi import UploadFile
from fastapi import File
from fastapi import Form

from fastapi.responses import HTMLResponse
from fastapi.responses import RedirectResponse

from fastapi.staticfiles import StaticFiles

from fastapi.templating import Jinja2Templates

from starlette.middleware.sessions import SessionMiddleware

from database import Base
from database import engine
from database import SessionLocal

from models.song import Song
from models.user import User
from models.playlist import Playlist
from models.like import Like
from models.follow import Follow
from models.history import History
from models.notification import Notification

from core.security import hash_password
from core.security import verify_password


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(chat_router)

app.include_router(room_router)

app.add_middleware(
    SessionMiddleware,
    secret_key="SUPER_SECRET_KEY"
)

UPLOAD_FOLDER = "static/uploads"
COVER_FOLDER = "static/covers"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(COVER_FOLDER, exist_ok=True)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    db = SessionLocal()

    songs = db.query(Song).all()

    playlists = db.query(Playlist).all()

    username = request.session.get("user")

    likes = db.query(Like).filter(
        Like.username == username
    ).all()

    liked_ids = [x.song_id for x in likes]

    notifications = db.query(Notification).filter(
        Notification.username == username
    ).all()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "songs": songs,
            "username": username,
            "playlists": playlists,
            "liked_ids": liked_ids,
            "notifications": notifications
        }
    )


@app.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="register.html",
        context={}
    )


@app.post("/register")
async def register(
    request: Request,
    username: str = Form(...),
    password: str = Form(...)
):

    db = SessionLocal()

    existing = db.query(User).filter(
        User.username == username
    ).first()

    if existing:

        return {
            "error": "User already exists"
        }

    user = User(
        username=username,
        password=hash_password(password)
    )

    db.add(user)

    db.commit()

    request.session["user"] = username

    return RedirectResponse(
        url="/",
        status_code=303
    )


@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={}
    )


@app.post("/login")
async def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...)
):

    db = SessionLocal()

    user = db.query(User).filter(
        User.username == username
    ).first()

    if not user:

        return {
            "error": "User not found"
        }

    if not verify_password(password, user.password):

        return {
            "error": "Wrong password"
        }

    request.session["user"] = username

    return RedirectResponse(
        url="/",
        status_code=303
    )


@app.get("/logout")
async def logout(request: Request):

    request.session.clear()

    return RedirectResponse(
        url="/login",
        status_code=303
    )


@app.post("/upload")
async def upload_song(
    title: str = Form(...),
    artist: str = Form(...),
    duration: str = Form(...),
    file: UploadFile = File(...),
    cover: UploadFile = File(...)
):

    db = SessionLocal()

    audio_path = f"{UPLOAD_FOLDER}/{file.filename}"

    with open(audio_path, "wb") as buffer:

        shutil.copyfileobj(file.file, buffer)

    cover_path = f"{COVER_FOLDER}/{cover.filename}"

    with open(cover_path, "wb") as buffer:

        shutil.copyfileobj(cover.file, buffer)

    song = Song(
        title=title,
        artist=artist,
        filename=file.filename,
        cover=cover.filename,
        duration=duration
    )

    db.add(song)

    db.commit()

    return RedirectResponse(
        url="/",
        status_code=303
    )


@app.get("/like/{song_id}")
async def like_song(
    request: Request,
    song_id: int
):

    db = SessionLocal()

    username = request.session.get("user")

    existing = db.query(Like).filter(
        Like.username == username,
        Like.song_id == song_id
    ).first()

    if existing:

        db.delete(existing)

    else:

        like = Like(
            username=username,
            song_id=song_id
        )

        db.add(like)

    db.commit()

    return RedirectResponse(
        url="/",
        status_code=303
    )


@app.get("/liked", response_class=HTMLResponse)
async def liked_page(request: Request):

    db = SessionLocal()

    username = request.session.get("user")

    likes = db.query(Like).filter(
        Like.username == username
    ).all()

    liked_ids = [x.song_id for x in likes]

    songs = db.query(Song).filter(
        Song.id.in_(liked_ids)
    ).all()

    return templates.TemplateResponse(
        request=request,
        name="liked.html",
        context={
            "songs": songs,
            "username": username
        }
    )


@app.post("/create_playlist")
async def create_playlist(
    request: Request,
    name: str = Form(...)
):

    db = SessionLocal()

    username = request.session.get("user")

    playlist = Playlist(
        name=name,
        owner=username
    )

    db.add(playlist)

    db.commit()

    return RedirectResponse(
        url="/",
        status_code=303
    )


@app.get("/history", response_class=HTMLResponse)
async def history_page(request: Request):

    db = SessionLocal()

    username = request.session.get("user")

    history = db.query(History).filter(
        History.username == username
    ).all()

    return templates.TemplateResponse(
        request=request,
        name="history.html",
        context={
            "history": history,
            "username": username
        }
    )


@app.get("/profile", response_class=HTMLResponse)
async def profile_page(request: Request):

    username = request.session.get("user")

    return templates.TemplateResponse(
        request=request,
        name="profile.html",
        context={
            "user": {
                "username": username
            }
        }
    )

@app.get("/songs", response_class=HTMLResponse)
async def songs_page(request: Request):

    db = SessionLocal()

    songs = db.query(Song).all()

    return templates.TemplateResponse(
        request=request,
        name="songs.html",
        context={
            "songs": songs
        }
    )

@app.get("/upload", response_class=HTMLResponse)
async def upload_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="upload.html",
        context={}
    )


@app.post("/upload-song")
async def upload_song(

    title: str = Form(...),

    artist: str = Form(...),

    duration: str = Form(...),

    audio: UploadFile = File(...),

    cover: UploadFile = File(...)
):

    db = SessionLocal()

    audio_path = f"static/uploads/{audio.filename}"

    with open(audio_path, "wb") as buffer:

        shutil.copyfileobj(
            audio.file,
            buffer
        )

    cover_path = f"static/uploads/{cover.filename}"

    with open(cover_path, "wb") as buffer:

        shutil.copyfileobj(
            cover.file,
            buffer
        )

    song = Song(

        title=title,

        artist=artist,

        filename=audio.filename,

        cover=cover.filename,

        duration=duration
    )

    db.add(song)

    db.commit()

    return RedirectResponse(
        url="/songs",
        status_code=303
    )
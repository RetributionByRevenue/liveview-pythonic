from fastapi import APIRouter, WebSocket, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
import json
from .asyncqueue import AsyncQueue
from .auth import require_login, verify_credentials
from models.user_state import state_manager

router = APIRouter()
templates = Jinja2Templates(directory="views")
message_queue = AsyncQueue()


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    # If already logged in, redirect to home
    if request.session.get("username"):
        return RedirectResponse(url="/", status_code=303)
    return templates.TemplateResponse("login.html", {"request": request})

@router.post("/login")
async def login(request: Request, username: str = Form(...), password: str = Form(...)):
    if verify_credentials(username, password):
        request.session["username"] = username
        return RedirectResponse(url="/", status_code=303)
    else:
        return templates.TemplateResponse("login.html", {"request": request, "error": "Invalid username or password"})

@router.post("/logout")
async def logout(request: Request):
    request.session.clear()
    await message_queue.broadcast_js("window.location='login'")
    return None

@router.post("/submit")
async def submit_form(request: Request):
    # Check if user is logged in
    username = request.session.get("username")
    if not username:
        return RedirectResponse(url="/login", status_code=303)
    await message_queue.broadcast_js_to_user('''document.getElementById('replace').textContent = "got it!" ''', username)
    await message_queue.broadcast_js_to_user('''console.log("got it boi") ''', username)
    return RedirectResponse(url="/", status_code=303)


@router.websocket("/live/{username}")
async def websocket_endpoint(websocket: WebSocket, username: str):
    await websocket.accept()
    await message_queue.add_websocket(websocket, username)
    
    # Initialize user state
    user_state = state_manager.get_user_state(username)
    
    try:
        while True:
            data = await websocket.receive_text()
            payload = json.loads(data)
            event = payload.get("event")
            
            if event == "run-js":
                await message_queue.broadcast_js_to_user("console.log('server connection established')", username)
                
    except Exception as e:
        print(f"WebSocket error: {e}")
    finally:
        await message_queue.remove_websocket(websocket, username)


@router.get("/", response_class=HTMLResponse)
async def get_index(request: Request):
    # Check if user is logged in
    username = request.session.get("username")
    if not username:
        return RedirectResponse(url="/login", status_code=303)
    
    # Get user state from model
    user_state = state_manager.get_user_state(username)
    return templates.TemplateResponse("index.html", {
        "request": request, 
        "state": user_state.to_dict(),
        "username": username
    })


@router.get("/2", response_class=HTMLResponse)
async def get_page_2(request: Request):
    # Check if user is logged in
    username = request.session.get("username")
    if not username:
        return RedirectResponse(url="/login", status_code=303)
    
    # Get user state from model
    user_state = state_manager.get_user_state(username)
    return templates.TemplateResponse("2.html", {
        "request": request, 
        "state": user_state.to_dict(),
        "username": username
    })
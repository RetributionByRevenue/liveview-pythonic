# LiveView Pythonic 🌍

A real-time web application template, built with FastAPI and WebSockets. This project demonstrates how to create interactive web applications with maximum locality of behavior and excellent developer experience.

## 🚀 What is LiveView Pythonic?

LiveView Pythonic brings the power of server-side rendered, real-time applications to Python. Instead of building complex client-side JavaScript applications, you write your interactive logic on the server and push updates to the browser via WebSockets.

### Inspired By

- **[Phoenix LiveView](https://hexdocs.pm/phoenix_live_view/Phoenix.LiveView.html)**: LiveView enables rich, real-time user experiences with server-rendered HTML. It handles the complexity of bidirectional communication between client and server, allowing you to build interactive applications without writing JavaScript.

- **[Datastar](https://data-star.dev/)**: Datastar provides a way to build reactive web applications by preparing your backend infrastructure with message queues and state management, enabling seamless real-time updates.

## 🎯 Project Goals

### Maximum Locality of Behavior
- Keep related code together - templates, state management, and logic live close to each other
- Minimal context switching between files when developing features
- Clear, predictable flow from user interaction to server response to UI update

### Best Developer Experience (DX)
- **Simple Mental Model**: Write server-side code, get real-time UI updates
- **Minimal Boilerplate**: FastAPI + WebSockets + Jinja2 templates
- **Hot Reloading**: Changes reflect immediately during development
- **Type Safety**: Full Python type hints throughout
- **Easy Debugging**: Server-side debugging tools work normally

## 🏗️ Architecture

This project follows the **Model-View-Controller (MVC)** paradigm with real-time capabilities:

```
├── models/           # Data models and state management
│   └── user_state.py # User session state and state manager
├── views/            # HTML templates and static files
│   ├── index.html    # Main application page
│   ├── 2.html        # Secondary page
│   ├── login.html    # Authentication page
│   └── liveview.js   # Client-side WebSocket handler
├── controllers/      # Business logic and route handlers
│   ├── web_controllers.py # HTTP routes and WebSocket endpoints
│   ├── asyncqueue.py      # User-specific message broadcasting
│   └── auth.py            # Session-based authentication
└── main.py          # FastAPI application setup
```

### Key Components

#### 🔄 AsyncQueue System
Inspired by message queue architectures, our `AsyncQueue` class manages real-time communication:

- **User-Specific Broadcasting**: Messages are sent only to the intended user's WebSocket connections
- **Automatic Cleanup**: Dead connections are automatically removed
- **Multiple Connection Support**: Users can have multiple tabs/windows open simultaneously

#### 🏠 State Management
Each user has their own state managed server-side:

```python
@dataclass
class UserState:
    username: str
    message: str = "Ready"
    data: Dict[str, Any] = field(default_factory=dict)
```

#### 🔐 Session-Based Authentication
Simple but secure authentication system:
- Session middleware for stateful authentication
- Protected routes with automatic login redirects
- User-specific WebSocket connections

## 🛠️ Features

- **Real-time Updates**: Server-side changes instantly reflect in the browser
- **Session Management**: Secure login/logout with session persistence
- **WebSocket Communication**: Bidirectional real-time communication
- **Server-Side Rendering**: HTML generated on the server with Jinja2
- **Type Safety**: Full Python type hints for better IDE support

## 🚀 Quick Start

1. **Install Dependencies**:
   ```bash
   pip install fastapi uvicorn jinja2 python-multipart itsdangerous
   ```

2. **Run the Application**:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

3. **Open Browser**:
   - Navigate to `http://localhost:8000`
   - Login with credentials:
     - Username: `mark`, Password: `pass123`
     - Username: `luke`, Password: `pass456`

4. **Try Real-time Features**:
   - Click "Run JavaScript" to see server-triggered client-side code execution
   - Submit forms and see real-time updates
   - Open multiple tabs as the same user to see synchronized state


### LiveView Pythonic Solution
- **Simplified State**: Single source of truth on the server
- **Real-time by Default**: WebSocket-based updates eliminate polling
- **Locality of Behaviour**: All website logic lives in 1 place. easy to follow along.
- **Python Everywhere**: Use the same language and tools for frontend and backend logic

## 🔧 Customization

### Adding New Routes
```python
@router.get("/my-page", response_class=HTMLResponse)
async def my_page(request: Request):
    username = request.session.get("username")
    if not username:
        return RedirectResponse(url="/login", status_code=303)
    
    user_state = state_manager.get_user_state(username)
    return templates.TemplateResponse("my_page.html", {
        "request": request,
        "state": user_state.to_dict(),
        "username": username
    })
```

### Real-time Updates
```python
# Send JavaScript to specific user
await message_queue.broadcast_js_to_user(
    "document.getElementById('status').textContent = 'Updated!'",
    username
)

# Send HTML updates to specific user
await message_queue.broadcast_html_to_user(
    "<div>New content</div>",
    username
)
```

## 📚 Learn More

- **Phoenix LiveView**: [Official Documentation](https://hexdocs.pm/phoenix_live_view/Phoenix.LiveView.html)
- **Datastar**: [Official Website](https://data-star.dev/)
- **FastAPI**: [Official Documentation](https://fastapi.tiangolo.com/)
- **WebSockets**: [MDN WebSocket API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)
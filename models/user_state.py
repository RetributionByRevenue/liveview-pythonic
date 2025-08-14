from typing import Dict, Any
from dataclasses import dataclass, field


@dataclass
class UserState:
    username: str
    message: str = "Ready"
    data: Dict[str, Any] = field(default_factory=dict)
    
    def update_message(self, new_message: str):
        self.message = new_message
    
    def set_data(self, key: str, value: Any):
        self.data[key] = value
    
    def get_data(self, key: str, default: Any = None):
        return self.data.get(key, default)
    
    def to_dict(self):
        return {
            "username": self.username,
            "message": self.message,
            "data": self.data
        }


class UserStateManager:
    def __init__(self):
        self.user_states: Dict[str, UserState] = {}
    
    def get_user_state(self, username: str) -> UserState:
        if username not in self.user_states:
            self.user_states[username] = UserState(username=username)
        return self.user_states[username]
    
    def remove_user_state(self, username: str):
        if username in self.user_states:
            del self.user_states[username]
    
    def update_user_message(self, username: str, message: str):
        state = self.get_user_state(username)
        state.update_message(message)
        return state


# Global state manager instance
state_manager = UserStateManager()
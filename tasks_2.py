# Imports
from functools import wraps
import json

# Задание 1
def group_students_by_course(enrollments: list[tuple[str, str]]) -> dict[str, set[str]]:
    courses = {}
    for student, course in enrollments:
        courses.setdefault(course, set()).add(student)
    return courses

data = [("Kirill", "Python"), ("Bibis", "C++"), ("Kirill", "Python"), ("Gnarpy", "Python")]
print(group_students_by_course(data), "\n")

# Задание 5
class Track:
    def __init__(self, title: str, duration: int):
        self.title = title
        self.duration = duration

class Playlist:
    def __init__(self, name: str):
        self.name = name
        self.tracks: list[Track] = []

    def add_track(self, track: Track):
        if not isinstance(track, Track):
            raise TypeError("Можно добавлять только объекты класса Track")
        self.tracks.append(track)

    @property
    def total_duration(self) -> int:
        return sum(track.duration for track in self.tracks)

pl = Playlist("Для кода")
pl.add_track(Track("Kickback", 185))
pl.add_track(Track("Black catcher", 240))
print(f"Общая длительность: {pl.total_duration} сек.\n")

# Задание 6
class Vector2D:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f"({self.x}; {self.y})"

    def __repr__(self) -> str:
        return f"Vector2D(x={self.x}, y={self.y})"

    def __add__(self, other: "Vector2D") -> "Vector2D":
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector2D):
            return False
        return self.x == other.x and self.y == other.y

v1 = Vector2D(2, 3)
v2 = Vector2D(4, 1)
print(v1 + v2)
print(repr(v1))
print(v1 == Vector2D(2, 3), "\n")

# Задание 7
class ServerConfig:
    def __init__(self, host: str, port: int):
        if not self.is_valid_port(port):
            raise ValueError(f"Некорректный порт: {port}")
        self.host = host
        self.port = port

    @staticmethod
    def is_valid_port(port: int) -> bool:
        return isinstance(port, int) and not isinstance(port, bool) and 1 <= port <= 65535

    @classmethod
    def from_url(cls, url_string: str) -> "ServerConfig":
        host, port_str = url_string.split(":")
        return cls(host, int(port_str))

cfg = ServerConfig.from_url("192.168.0.1:8080")
print(f"host: {cfg.host} | port: {cfg.port}", '\n')

# Задание 8
def retry_on_none(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        res = func(*args, **kwargs)
        if res is None:
            res = func(*args, **kwargs)
        return res
    return wrapper

attempts = 0

@retry_on_none
def fetch_data(endpoint: str, retry_flag: bool = True):
    global attempts
    attempts += 1
    return None if attempts == 1 else f"Данные с {endpoint} (flag={retry_flag})"

print(fetch_data("/api/users", retry_flag=True))
print(fetch_data.__name__, '\n')

# Задание 9
class GamerProfile:
    def __init__(self, nickname: str, level: int, achievements: set[str]):
        self.nickname = nickname
        self.level = level
        self.achievements = set(achievements)

    def to_dict(self) -> dict:
        return {
            "nickname": self.nickname,
            "level": self.level,
            "achievements": list(self.achievements)
        }

    @classmethod
    def from_dict(cls, data: dict) -> "GamerProfile":
        return cls(
            nickname=data["nickname"],
            level=data["level"],
            achievements=set(data["achievements"])
        )

player = GamerProfile("ShadowHunter", 42, {"First Blood", "Spear Master", "Fish Lord"})

with open("gamer.json", "w", encoding="utf-8") as f:
    json.dump(player.to_dict(), f, indent=4, ensure_ascii=False)

with open("gamer.json", "r", encoding="utf-8") as f:
    loaded_player = GamerProfile.from_dict(json.load(f))

print(loaded_player.nickname, loaded_player.achievements)
from abc import ABC, abstractmethod

class Viewer(ABC):
    @abstractmethod
    def update(self, game):
        pass
class Streamer:
    def __init__(self, name):
        self.name = name
        self.viewers = []
        self.current_game = None

    def add_viewer(self, viewer):
        self.viewers.append(viewer)

    def notify_viewers(self):
        for viewer in self.viewers:
            viewer.update(self.current_game)

    def change_game(self, game):
        self.current_game = game
        print(f"\n{self.name} ahora está jugando: {game}")
        self.notify_viewers()

class TwitchViewer(Viewer):
    def __init__(self, username):
        self.username = username

    def update(self, game):
        print(f"{self.username} recibió notificación: nuevo juego -> {game}")


streamer = Streamer("GamerPro")
viewer1 = TwitchViewer("Alice")
viewer2 = TwitchViewer("Bob")

streamer.add_viewer(viewer1)
streamer.add_viewer(viewer2)

streamer.change_game("Minecraft")
streamer.change_game("Fortnite")

from abc import ABC, abstractmethod

class Button(ABC):
    @abstractmethod
    def render(self):
        pass

class Dialog(ABC):
    @abstractmethod
    def render(self):
        pass

class WindowsButton(Button):
    def render(self):
        print("Renderizando un botón de Windows")

class WindowsDialog(Dialog):
    def render(self):
        print("Renderizando un diálogo de Windows")

class MacOSButton(Button):
    def render(self):
        print("Renderizando un botón de MacOS")

class MacOSDialog(Dialog):
    def render(self):
        print("Renderizando un diálogo de MacOS")

class UIFactory(ABC):
    @abstractmethod
    def create_button(self) -> Button:
        pass

    @abstractmethod
    def create_dialog(self) -> Dialog:
        pass

class WindowsUIFactory(UIFactory):
    def create_button(self) -> Button:
        return WindowsButton()

    def create_dialog(self) -> Dialog:
        return WindowsDialog()

class MacOSUIFactory(UIFactory):
    def create_button(self) -> Button:
        return MacOSButton()

    def create_dialog(self) -> Dialog:
        return MacOSDialog()

os_type = "Windows"

if os_type == "Windows":
    factory = WindowsUIFactory()
elif os_type == "MacOS":
    factory = MacOSUIFactory()
else:
    raise ValueError("Sistema operativo no soportado")

button = factory.create_button()
dialog = factory.create_dialog()

button.render()
dialog.render()
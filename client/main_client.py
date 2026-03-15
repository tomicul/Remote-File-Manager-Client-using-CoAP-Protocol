from gui_client import App
from pydispatch import dispatcher

if __name__ == "__main__":
    app = App()
    dispatcher.connect(app.handle_response, signal="resource", sender=dispatcher.Any)
    app.mainloop()
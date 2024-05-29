
import pygetwindow as gw

def get_active_window_info():
    active_window = gw.getActiveWindow()
    print(active_window)
    if active_window:
        app_name = active_window.split(" ")[0]
        window_title = "".join(active_window.split(" ")[1:])
        return app_name, window_title
    else:
        return None, None
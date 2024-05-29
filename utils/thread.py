import threading

def run_in_thread(function, *args, start_message=""):
    print(start_message)
    thread = threading.Thread(target=function, args=args)
    thread.daemon = True
    thread.start()
    return thread
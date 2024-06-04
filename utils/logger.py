
def clear_log_file(log_file="transcript.txt"):
    with open(log_file, "w", encoding="utf-8") as f:
        f.write("\n")



def log_to_file(message, log_file="transcript.txt", overwrite=False):
    with open(log_file, "w" if overwrite else 'a' , encoding="utf-8") as f:
        f.write(message + "\n")


clear_log_file()
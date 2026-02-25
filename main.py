from ui import start_ui
from gestures import HandGestureController

def main():
    controller = HandGestureController()
    
    start_ui(controller)

if __name__ == "__main__":
    main()
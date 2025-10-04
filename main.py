import os
import videoConversion as vc
import fileConversion as fc
from tkinter import Tk, filedialog

# ==========================
# HELPERS
# ==========================

def select_file(title="Select a file", filetypes=(("All files", "*.*"),)):
    """
    Open a native file dialog (cross-platform: Windows, macOS, Linux).
    Returns the selected path or None if canceled.
    """
    root = Tk()
    root.withdraw()          # hide the main Tkinter window
    root.update()
    filename = filedialog.askopenfilename(title=title, filetypes=filetypes)
    root.destroy()
    return filename if filename else None


def clear():
    """Clear console screen in a cross-platform way."""
    os.system("cls" if os.name == "nt" else "clear")

# ==========================
# MAIN LOOP
# ==========================

if __name__ == "__main__":
    clear()
    while True:
        print("TubeStore - Convert your data to youtube-uploadable video format\n")
        print("1. Create video from data")
        print("2. Retrieve data from video")
        print("3. Exit Program\n")

        try:
            option = int(input("Select an option: ").strip())
        except ValueError:
            clear()
            continue

        clear()

        # ------------------ OPTION 1 ------------------
        if option == 1:
            print("\n👉 Drag & drop your file here or press [Enter] to browse:")
            path = input("> ").strip()

            # If user just pressed Enter, open file dialog
            if not path:
                path = select_file("Select a file to convert")

            if not path:
                clear()
                print("[ℹ️] No file selected. Returning to menu.\n")
                continue

            path = path.strip('"').strip("'")

            if not os.path.isfile(path):
                print(f"[❌] File not found: {path}")
                input("\nPress Enter to continue...")
                clear()
                continue

            print("\nProcessing...")
            [difference, ext] = vc.binaryToVideo(fc.fileToBinary(path), path)
            clear()
            print(f"[✅] Data-to-Video conversion successful!")
            print(f"→ File saved under ./output/videos/\n")
            input("Press Enter to return to menu...")
            clear()

        # ------------------ OPTION 2 ------------------
        elif option == 2:
            print("\n👉 Drag & drop your video here or press [Enter] to browse:")
            path = input("> ").strip()

            if not path:
                path = select_file("Select a video to decode", (("Video files", "*.avi *.mp4"), ("All files", "*.*")))

            if not path:
                clear()
                print("[ℹ️] No video selected. Returning to menu.\n")
                continue

            path = path.strip('"').strip("'")

            if not os.path.isfile(path):
                print(f"[❌] Video not found: {path}")
                input("\nPress Enter to continue...")
                clear()
                continue

            print("\nProcessing...")
            fc.binaryToFile(vc.videoToBinary(path))
            clear()
            print(f"[✅] Video-to-Data conversion successful!")
            print(f"→ File saved under ./output/recovered/\n")
            input("Press Enter to return to menu...")
            clear()

        # ------------------ EXIT ------------------
        elif option == 3:
            clear()
            print("Bye 👋")
            break

        else:
            clear()

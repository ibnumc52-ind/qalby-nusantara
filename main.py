from pathlib import Path
import sys
import webview

APP_DIR = Path(__file__).resolve().parent
HTML_FILE = APP_DIR / "Qalby_Nusantara.html"


def main():
    if not HTML_FILE.is_file():
        print("File Qalby_Nusantara.html tidak ditemukan.")
        print("Letakkan file HTML satu folder dengan main.py:")
        print(f"{APP_DIR}")
        input("Tekan Enter untuk keluar...")
        return

    webview.create_window(
        title="Qalby Nusantara",
        url=HTML_FILE.as_uri(),
        width=1280,
        height=800,
        min_size=(900, 600),
        resizable=True,
        fullscreen=False,
        text_select=True,
    )

    webview.start(debug=False)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Gagal menjalankan Qalby Nusantara: {exc}")
        input("Tekan Enter untuk keluar...")

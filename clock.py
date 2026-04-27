import FreeSimpleGUI as sg
from datetime import datetime


def main():
    layout = [
        [sg.Text("", key="-TIME-", font=("Helvetica", 60), justification="center")],
        [sg.Text("", key="-DATE-", font=("Helvetica", 20), justification="center")],
        [sg.Button("終了", size=(10, 1))],
    ]

    window = sg.Window(
        "時計",
        layout,
        element_justification="center",
        finalize=True,
        resizable=True,
    )

    while True:
        event, _ = window.read(timeout=1000)

        if event in (sg.WIN_CLOSED, "終了"):
            break

        now = datetime.now()
        window["-TIME-"].update(now.strftime("%H:%M:%S"))
        window["-DATE-"].update(now.strftime("%Y年%m月%d日 (%a)"))

    window.close()


if __name__ == "__main__":
    main()

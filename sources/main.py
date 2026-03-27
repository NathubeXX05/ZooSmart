import tkinter as tk

from ui.theme import BG_DEEP, ACCENT
from ui.components import apply_global_styles
from ui.dashboard_frame import DashboardFrame

APP_TITLE = "ZOOSMART_OS"
VERSION = "2.0.1"


class ZooSmartApp(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title(f"🐾 {APP_TITLE} // v{VERSION}")
        self.configure(bg=BG_DEEP)
        self.attributes("-alpha", 0.0)

        # centrage fenêtre
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        w, h = 1400, 900
        self.geometry(f"{w}x{h}+{(sw-w)//2}+{(sh-h)//2}")
        self.minsize(1200, 800)

        # fix dpi sur windows
        try:
            from ctypes import windll
            windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass

        apply_global_styles()
        self._build_main_view()
        self.after(100, self._fade_in)

    def _build_main_view(self):
        self.dashboard = DashboardFrame(self)
        self.dashboard.pack(fill=tk.BOTH, expand=True)

    def _fade_in(self):
        a = self.attributes("-alpha")
        if a < 1.0:
            self.attributes("-alpha", a + 0.1)
            self.after(20, self._fade_in)


if __name__ == "__main__":
    print(f"--- {APP_TITLE} démarrage ---")
    app = ZooSmartApp()
    app.mainloop()

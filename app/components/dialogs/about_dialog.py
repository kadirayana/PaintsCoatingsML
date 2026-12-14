"""
Paint Formulation ML - Hakkında penceresi
=========================================
Uygulama adı, sürüm, geliştirici ve telif bilgisini gösterir.
"""
import os
import tkinter as tk
import webbrowser
from tkinter import ttk

from src.core.i18n import t
from src.core.translation_keys import TK
from src.version import APP_NAME, VERSION, AUTHOR, COPYRIGHT, HOMEPAGE, LINKEDIN


class AboutDialog(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title(t(TK.ABOUT_TITLE))
        self.resizable(False, False)
        self.transient(parent)

        frame = ttk.Frame(self, padding=24)
        frame.pack(fill=tk.BOTH, expand=True)

        icon_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(
            os.path.abspath(__file__))))), 'assets', 'icons', 'app_icon.png')
        if os.path.exists(icon_path):
            # 256 px ikonu 1/2 ölçekle göster
            self._icon = tk.PhotoImage(file=icon_path).subsample(2, 2)
            ttk.Label(frame, image=self._icon).grid(row=0, column=0, rowspan=6, padx=(0, 20), sticky='n')

        ttk.Label(frame, text=APP_NAME, font=('Segoe UI', 16, 'bold')).grid(row=0, column=1, sticky='w')
        ttk.Label(frame, text=f"{t(TK.ABOUT_VERSION)} {VERSION}").grid(row=1, column=1, sticky='w')
        ttk.Label(frame, text=f"{t(TK.ABOUT_DEVELOPER)}: {AUTHOR}",
                  font=('Segoe UI', 11, 'bold')).grid(row=2, column=1, sticky='w', pady=(12, 0))
        ttk.Label(frame, text=COPYRIGHT).grid(row=3, column=1, sticky='w')

        links = ttk.Frame(frame)
        links.grid(row=4, column=1, sticky='w', pady=(12, 0))
        for text, url in (('GitHub', HOMEPAGE), ('LinkedIn', LINKEDIN)):
            link = ttk.Label(links, text=text, foreground='#4FC3F7', cursor='hand2')
            link.pack(side=tk.LEFT, padx=(0, 16))
            link.bind('<Button-1>', lambda e, u=url: webbrowser.open(u))

        ttk.Button(frame, text=t(TK.CLOSE), command=self.destroy).grid(row=5, column=1, sticky='e', pady=(20, 0))
        self.bind('<Escape>', lambda e: self.destroy())

        self.update_idletasks()
        x = parent.winfo_rootx() + (parent.winfo_width() - self.winfo_width()) // 2
        y = parent.winfo_rooty() + (parent.winfo_height() - self.winfo_height()) // 3
        self.geometry(f"+{max(x, 0)}+{max(y, 0)}")

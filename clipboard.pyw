import tkinter as tk
import pyperclip

MAX_ENTRIES = 5

class ClipboardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("クリップボード")
        self.root.geometry("350x300")
        self.root.configure(bg="#ffffff")
        self.root.wm_attributes('-alpha', 0.8)  # 半透明化
        self.root.wm_attributes('-topmost', True)  # 常に最前面に表示


        self.entries = []

        self.input_field = tk.Entry(root, font=("Meiryo", 5))
        self.input_field.pack(pady=10, padx=10, fill=tk.X)

        self.add_button = tk.Button(root, text="登録", font=("Meiryo", 8), command=self.add_entry)
        self.add_button.pack(pady=(0, 10))

        self.list_frame = tk.Frame(root, bg="#ffffff")
        self.list_frame.pack(fill=tk.BOTH, expand=True)

    def add_entry(self):
        text = self.input_field.get().strip()
        if not text:
            return

        if len(self.entries) >= MAX_ENTRIES:
            # 古いものから削除
            old_frame = self.entries.pop(0)
            old_frame.destroy()

        entry_frame = tk.Frame(self.list_frame, bg="#f5f5f5", bd=1, relief="solid")
        entry_frame.pack(pady=3, padx=10, fill=tk.X)

        label = tk.Label(entry_frame, text=text, anchor="w", font=("Meiryo", 5), bg="#f5f5f5")
        label.pack(side=tk.LEFT, padx=(5, 10), expand=True, fill=tk.X)

        copy_button = tk.Button(entry_frame, text="コピー", font=("Meiryo", 8),
                                command=lambda t=text: pyperclip.copy(t))
        copy_button.pack(side=tk.RIGHT, padx=5)

        self.entries.append(entry_frame)
        self.input_field.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = ClipboardApp(root)
    root.mainloop()

#!/usr/bin/env python3
"""
Markdown Editor and Viewer
A simple and elegant markdown editor with live preview
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, font
import markdown
from tkinter import scrolledtext
import os
import sys


class MarkdownEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Markdown Editor & Viewer")
        self.root.geometry("1200x700")

        self.current_file = None
        self.modified = False

        self.setup_ui()
        self.setup_menu()
        self.setup_bindings()
        self.update_preview()

    def setup_ui(self):
        """Setup the user interface"""
        # Create main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Create toolbar
        toolbar = ttk.Frame(main_frame)
        toolbar.pack(fill=tk.X, pady=(0, 5))

        ttk.Button(toolbar, text="새 파일", command=self.new_file).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="열기", command=self.open_file).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="저장", command=self.save_file).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="다른 이름으로 저장", command=self.save_as_file).pack(side=tk.LEFT, padx=2)

        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, padx=5, fill=tk.Y)

        ttk.Button(toolbar, text="굵게", command=lambda: self.insert_markdown("**", "**")).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="기울임", command=lambda: self.insert_markdown("*", "*")).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="제목", command=lambda: self.insert_markdown("# ", "")).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="링크", command=lambda: self.insert_markdown("[", "](url)")).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="코드", command=lambda: self.insert_markdown("`", "`")).pack(side=tk.LEFT, padx=2)

        # Create paned window for editor and preview
        paned = ttk.PanedWindow(main_frame, orient=tk.HORIZONTAL)
        paned.pack(fill=tk.BOTH, expand=True)

        # Editor frame
        editor_frame = ttk.LabelFrame(paned, text="편집기", padding=5)
        paned.add(editor_frame, weight=1)

        # Line numbers frame
        line_frame = tk.Frame(editor_frame, bg='lightgray', width=40)
        line_frame.pack(side=tk.LEFT, fill=tk.Y)

        self.line_numbers = tk.Text(line_frame, width=4, padx=3, takefocus=0, border=0,
                                    background='lightgray', state='disabled', wrap='none')
        self.line_numbers.pack(side=tk.LEFT, fill=tk.Y)

        # Text editor
        editor_font = font.Font(family="Consolas", size=11)
        self.editor = scrolledtext.ScrolledText(editor_frame, wrap=tk.WORD,
                                                undo=True, font=editor_font,
                                                relief=tk.FLAT, borderwidth=5)
        self.editor.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Preview frame
        preview_frame = ttk.LabelFrame(paned, text="미리보기", padding=5)
        paned.add(preview_frame, weight=1)

        # HTML preview using Text widget with custom rendering
        self.preview = tk.Text(preview_frame, wrap=tk.WORD, bg='white',
                              relief=tk.FLAT, borderwidth=5, state='disabled')
        preview_scrollbar = ttk.Scrollbar(preview_frame, command=self.preview.yview)
        self.preview.configure(yscrollcommand=preview_scrollbar.set)

        self.preview.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        preview_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Configure text tags for preview styling
        self.configure_preview_tags()

        # Status bar
        self.status_bar = ttk.Label(main_frame, text="준비", relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(fill=tk.X, pady=(5, 0))

    def configure_preview_tags(self):
        """Configure text tags for markdown preview styling"""
        # Headers
        self.preview.tag_configure("h1", font=("Arial", 20, "bold"), spacing3=10)
        self.preview.tag_configure("h2", font=("Arial", 17, "bold"), spacing3=8)
        self.preview.tag_configure("h3", font=("Arial", 14, "bold"), spacing3=6)
        self.preview.tag_configure("h4", font=("Arial", 12, "bold"), spacing3=5)

        # Text styles
        self.preview.tag_configure("bold", font=("Arial", 10, "bold"))
        self.preview.tag_configure("italic", font=("Arial", 10, "italic"))
        self.preview.tag_configure("code", font=("Courier", 9), background="#f4f4f4")
        self.preview.tag_configure("blockquote", foreground="#666", lmargin1=20, lmargin2=20)

        # Links
        self.preview.tag_configure("link", foreground="blue", underline=True)

        # Lists
        self.preview.tag_configure("list", lmargin1=20, lmargin2=20)

    def setup_menu(self):
        """Setup menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="파일", menu=file_menu)
        file_menu.add_command(label="새 파일", command=self.new_file, accelerator="Ctrl+N")
        file_menu.add_command(label="열기", command=self.open_file, accelerator="Ctrl+O")
        file_menu.add_command(label="저장", command=self.save_file, accelerator="Ctrl+S")
        file_menu.add_command(label="다른 이름으로 저장", command=self.save_as_file, accelerator="Ctrl+Shift+S")
        file_menu.add_separator()
        file_menu.add_command(label="종료", command=self.quit_app, accelerator="Ctrl+Q")

        # Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="편집", menu=edit_menu)
        edit_menu.add_command(label="실행 취소", command=self.editor.edit_undo, accelerator="Ctrl+Z")
        edit_menu.add_command(label="다시 실행", command=self.editor.edit_redo, accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label="잘라내기", command=lambda: self.editor.event_generate("<<Cut>>"), accelerator="Ctrl+X")
        edit_menu.add_command(label="복사", command=lambda: self.editor.event_generate("<<Copy>>"), accelerator="Ctrl+C")
        edit_menu.add_command(label="붙여넣기", command=lambda: self.editor.event_generate("<<Paste>>"), accelerator="Ctrl+V")

        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="도움말", menu=help_menu)
        help_menu.add_command(label="정보", command=self.show_about)

    def setup_bindings(self):
        """Setup keyboard bindings"""
        self.root.bind('<Control-n>', lambda e: self.new_file())
        self.root.bind('<Control-o>', lambda e: self.open_file())
        self.root.bind('<Control-s>', lambda e: self.save_file())
        self.root.bind('<Control-Shift-S>', lambda e: self.save_as_file())
        self.root.bind('<Control-q>', lambda e: self.quit_app())

        self.editor.bind('<KeyRelease>', self.on_text_change)
        self.editor.bind('<MouseWheel>', self.on_scroll)
        self.editor.bind('<Button-1>', lambda e: self.update_line_numbers())

        self.root.protocol("WM_DELETE_WINDOW", self.quit_app)

    def on_text_change(self, event=None):
        """Handle text change event"""
        self.modified = True
        self.update_title()
        self.update_preview()
        self.update_line_numbers()
        self.update_status()

    def on_scroll(self, event=None):
        """Sync line numbers with editor scroll"""
        self.update_line_numbers()

    def update_line_numbers(self):
        """Update line numbers display"""
        line_numbers_content = ""
        lines = int(self.editor.index('end-1c').split('.')[0])

        for i in range(1, lines):
            line_numbers_content += f"{i}\n"

        self.line_numbers.config(state='normal')
        self.line_numbers.delete('1.0', 'end')
        self.line_numbers.insert('1.0', line_numbers_content)
        self.line_numbers.config(state='disabled')

    def update_preview(self):
        """Update markdown preview"""
        content = self.editor.get('1.0', 'end-1c')

        try:
            html = markdown.markdown(content, extensions=['extra', 'codehilite', 'tables'])
            self.render_html_preview(html)
        except Exception as e:
            self.preview.config(state='normal')
            self.preview.delete('1.0', 'end')
            self.preview.insert('1.0', f"미리보기 오류: {str(e)}")
            self.preview.config(state='disabled')

    def render_html_preview(self, html):
        """Simple HTML to Text rendering for preview"""
        import re

        self.preview.config(state='normal')
        self.preview.delete('1.0', 'end')

        # Simple HTML tag removal and basic formatting
        # Remove HTML tags but preserve content
        text = re.sub(r'<h1>(.*?)</h1>', r'\1\n', html, flags=re.DOTALL)
        text = re.sub(r'<h2>(.*?)</h2>', r'\1\n', text, flags=re.DOTALL)
        text = re.sub(r'<h3>(.*?)</h3>', r'\1\n', text, flags=re.DOTALL)
        text = re.sub(r'<strong>(.*?)</strong>', r'\1', text, flags=re.DOTALL)
        text = re.sub(r'<em>(.*?)</em>', r'\1', text, flags=re.DOTALL)
        text = re.sub(r'<code>(.*?)</code>', r'\1', text, flags=re.DOTALL)
        text = re.sub(r'<a.*?>(.*?)</a>', r'\1', text, flags=re.DOTALL)
        text = re.sub(r'<li>(.*?)</li>', r'• \1\n', text, flags=re.DOTALL)
        text = re.sub(r'<[^>]+>', '', text)
        text = re.sub(r'&lt;', '<', text)
        text = re.sub(r'&gt;', '>', text)
        text = re.sub(r'&amp;', '&', text)

        self.preview.insert('1.0', text)
        self.preview.config(state='disabled')

    def update_title(self):
        """Update window title"""
        title = "Markdown Editor & Viewer"
        if self.current_file:
            title = f"{os.path.basename(self.current_file)} - {title}"
        if self.modified:
            title = f"*{title}"
        self.root.title(title)

    def update_status(self):
        """Update status bar"""
        cursor_pos = self.editor.index(tk.INSERT)
        line, col = cursor_pos.split('.')
        chars = len(self.editor.get('1.0', 'end-1c'))
        words = len(self.editor.get('1.0', 'end-1c').split())

        status = f"줄: {line} | 열: {col} | 문자: {chars} | 단어: {words}"
        if self.current_file:
            status = f"{os.path.basename(self.current_file)} | {status}"

        self.status_bar.config(text=status)

    def insert_markdown(self, before, after):
        """Insert markdown formatting"""
        try:
            selected_text = self.editor.get(tk.SEL_FIRST, tk.SEL_LAST)
            self.editor.delete(tk.SEL_FIRST, tk.SEL_LAST)
            self.editor.insert(tk.INSERT, f"{before}{selected_text}{after}")
        except tk.TclError:
            self.editor.insert(tk.INSERT, f"{before}{after}")

    def new_file(self):
        """Create new file"""
        if self.modified:
            response = messagebox.askyesnocancel("저장", "변경사항을 저장하시겠습니까?")
            if response:
                self.save_file()
            elif response is None:
                return

        self.editor.delete('1.0', tk.END)
        self.current_file = None
        self.modified = False
        self.update_title()
        self.update_preview()

    def open_file(self):
        """Open file"""
        if self.modified:
            response = messagebox.askyesnocancel("저장", "변경사항을 저장하시겠습니까?")
            if response:
                self.save_file()
            elif response is None:
                return

        filename = filedialog.askopenfilename(
            title="파일 열기",
            filetypes=[("Markdown files", "*.md *.markdown"), ("Text files", "*.txt"), ("All files", "*.*")]
        )

        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    content = f.read()

                self.editor.delete('1.0', tk.END)
                self.editor.insert('1.0', content)
                self.current_file = filename
                self.modified = False
                self.update_title()
                self.update_preview()
                self.update_line_numbers()
            except Exception as e:
                messagebox.showerror("오류", f"파일을 열 수 없습니다: {str(e)}")

    def save_file(self):
        """Save file"""
        if self.current_file:
            try:
                content = self.editor.get('1.0', 'end-1c')
                with open(self.current_file, 'w', encoding='utf-8') as f:
                    f.write(content)
                self.modified = False
                self.update_title()
                messagebox.showinfo("저장", "파일이 저장되었습니다.")
            except Exception as e:
                messagebox.showerror("오류", f"파일을 저장할 수 없습니다: {str(e)}")
        else:
            self.save_as_file()

    def save_as_file(self):
        """Save file as"""
        filename = filedialog.asksaveasfilename(
            title="다른 이름으로 저장",
            defaultextension=".md",
            filetypes=[("Markdown files", "*.md"), ("Text files", "*.txt"), ("All files", "*.*")]
        )

        if filename:
            try:
                content = self.editor.get('1.0', 'end-1c')
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                self.current_file = filename
                self.modified = False
                self.update_title()
                messagebox.showinfo("저장", "파일이 저장되었습니다.")
            except Exception as e:
                messagebox.showerror("오류", f"파일을 저장할 수 없습니다: {str(e)}")

    def quit_app(self):
        """Quit application"""
        if self.modified:
            response = messagebox.askyesnocancel("저장", "변경사항을 저장하시겠습니까?")
            if response:
                self.save_file()
            elif response is None:
                return

        self.root.quit()

    def show_about(self):
        """Show about dialog"""
        messagebox.showinfo(
            "정보",
            "Markdown Editor & Viewer v1.0\n\n"
            "간단하고 우아한 마크다운 편집기\n"
            "실시간 미리보기 기능 제공\n\n"
            "Python & Tkinter로 제작"
        )


def main():
    root = tk.Tk()
    app = MarkdownEditor(root)
    root.mainloop()


if __name__ == "__main__":
    main()

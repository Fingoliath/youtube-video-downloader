import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import yt_dlp
import threading
import os
import re

class VideoDownloaderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube High-Res Downloader")
        self.root.geometry("600x300")
        self.root.resizable(False, False)

        # URL Input
        self.url_label = ttk.Label(root, text="YouTube URL:")
        self.url_label.grid(row=0, column=0, padx=10, pady=15, sticky=tk.W)
        self.url_entry = ttk.Entry(root, width=50)
        self.url_entry.grid(row=0, column=1, padx=10, pady=15, columnspan=2)

        # Resolution Dropdown
        self.res_label = ttk.Label(root, text="Max Resolution:")
        self.res_label.grid(row=1, column=0, padx=10, pady=10, sticky=tk.W)
        
        self.resolution_var = tk.StringVar(value="1440")
        self.resolutions = [("4K (2160p)", "2160"), ("1440p", "1440"), ("1080p", "1080"), ("720p", "720")]
        self.res_combo = ttk.Combobox(root, textvariable=self.resolution_var, values=[r[0] for r in self.resolutions], state="readonly", width=15)
        self.res_combo.current(1)
        self.res_combo.grid(row=1, column=1, padx=10, pady=10, sticky=tk.W)

        # Download Directory
        self.dir_label = ttk.Label(root, text="Save To:")
        self.dir_label.grid(row=2, column=0, padx=10, pady=10, sticky=tk.W)
        self.dir_var = tk.StringVar(value=os.path.join(os.path.expanduser('~'), 'Downloads'))
        self.dir_entry = ttk.Entry(root, textvariable=self.dir_var, width=40, state='readonly')
        self.dir_entry.grid(row=2, column=1, padx=10, pady=10, sticky=tk.W)
        self.dir_btn = ttk.Button(root, text="Browse...", command=self.browse_dir)
        self.dir_btn.grid(row=2, column=2, padx=10, pady=10)

        # Progress
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(root, variable=self.progress_var, maximum=100, length=400)
        self.progress_bar.grid(row=3, column=0, columnspan=3, padx=10, pady=15)

        self.status_label = ttk.Label(root, text="Ready")
        self.status_label.grid(row=4, column=0, columnspan=3)

        # Download Button
        self.download_btn = ttk.Button(root, text="Download", command=self.start_download)
        self.download_btn.grid(row=5, column=0, columnspan=3, pady=10)

    def browse_dir(self):
        directory = filedialog.askdirectory(initialdir=self.dir_var.get())
        if directory:
            self.dir_var.set(directory)

    def progress_hook(self, d):
        if d['status'] == 'downloading':
            try:
                # Remove ANSI escape sequences that might be in the string
                percent_str = d.get('_percent_str', '0%').strip()
                percent_str = re.sub(r'\x1b\[[0-9;]*m', '', percent_str)
                percent = float(percent_str.replace('%', ''))
                self.progress_var.set(percent)
                
                speed = d.get('_speed_str', 'N/A').strip()
                speed = re.sub(r'\x1b\[[0-9;]*m', '', speed)
                
                eta = d.get('_eta_str', 'N/A').strip()
                eta = re.sub(r'\x1b\[[0-9;]*m', '', eta)
                
                self.root.after(0, lambda: self.status_label.config(text=f"Downloading... {percent:.1f}% | Speed: {speed} | ETA: {eta}"))
            except Exception:
                pass
        elif d['status'] == 'finished':
            self.progress_var.set(100)
            self.root.after(0, lambda: self.status_label.config(text="Download Finished! Merging audio and video..."))

    def start_download(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a valid YouTube URL.")
            return

        self.download_btn.config(state=tk.DISABLED)
        self.progress_var.set(0)
        self.status_label.config(text="Starting download...")

        # Get the selected max resolution
        res_text = self.res_combo.get()
        max_height = next(r[1] for r in self.resolutions if r[0] == res_text)

        download_thread = threading.Thread(target=self.download_video, args=(url, max_height))
        download_thread.daemon = True
        download_thread.start()

    def download_video(self, url, max_height):
        save_path = self.dir_var.get()
        
        ydl_opts = {
            'format': f'bestvideo[height<={max_height}]+bestaudio/best[height<={max_height}]/best',
            'format_sort': [
                'res',       # 1. Highest resolution
                'fps',       # 2. Highest framerate (60fps)
                'hdr:hashdr',# 3. HDR over SDR
                'br',        # 4. Highest video bitrate (targets Premium streams)
                'size',      # 5. Largest overall file size (least compressed)
            ],
            'outtmpl': os.path.join(save_path, '%(title)s.%(ext)s'),
            'merge_output_format': 'mp4',  # Set output format to mp4
            'progress_hooks': [self.progress_hook],
            'quiet': True,
            'no_warnings': True
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            self.root.after(0, lambda: self.status_label.config(text="Completed successfully!"))
            self.root.after(0, lambda: messagebox.showinfo("Success", "Video downloaded successfully!"))
        except Exception as e:
            self.root.after(0, lambda: self.status_label.config(text="Error occurred."))
            self.root.after(0, lambda: messagebox.showerror("Error", f"An error occurred:\n{str(e)}\n\nNote: If merging fails, make sure 'ffmpeg' is installed on your system!"))
        finally:
            self.root.after(0, lambda: self.download_btn.config(state=tk.NORMAL))

if __name__ == "__main__":
    root = tk.Tk()
    app = VideoDownloaderApp(root)
    root.mainloop()

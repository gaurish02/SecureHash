import customtkinter as ctk
from tkinter import filedialog
import hashlib
import os

# ---------------- APP SETTINGS ---------------- #

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.geometry("1100x700")
app.title("SecureHash")

selected_file = ""
original_hash = ""

# ---------------- FUNCTIONS ---------------- #

def choose_file():

    global selected_file

    selected_file = filedialog.askopenfilename()

    if selected_file:

        file_entry.configure(state="normal")

        file_entry.delete(0, "end")

        file_entry.insert(0, selected_file)

        file_entry.configure(state="disabled")

        status_box.configure(
            text="File Selected Successfully 📁"
        )

def calculate_hash(file_path):

    sha256 = hashlib.sha256()

    file_size = os.path.getsize(file_path)

    read_size = 0

    progress_bar.set(0)

    with open(file_path, "rb") as file:

        while chunk := file.read(4096):

            sha256.update(chunk)

            read_size += len(chunk)

            progress = read_size / file_size

            progress_bar.set(progress)

            percentage.configure(
                text=f"{int(progress * 100)}%"
            )

            app.update_idletasks()

    return sha256.hexdigest()

# ---------------- GENERATE HASH ---------------- #

def generate_hash():

    global original_hash

    if selected_file == "":

        status_box.configure(
            text="Please Select A File First ❌"
        )

        return

    hash_box.configure(
        text="Generating Hash..."
    )

    app.update()

    original_hash = calculate_hash(selected_file)

    hash_box.configure(
        text=original_hash
    )

    status_box.configure(
        text="Original Hash Saved ✅",
        text_color="#22c55e"
    )

# ---------------- VERIFY FILE ---------------- #

def verify_file():

    if selected_file == "":

        status_box.configure(
            text="No File Selected ❌",
            text_color="#ef4444"
        )

        return

    if original_hash == "":

        status_box.configure(
            text="Generate Original Hash First ⚠️",
            text_color="#f59e0b"
        )

        return

    new_hash = calculate_hash(selected_file)

    if new_hash == original_hash:

        status_box.configure(
            text="SAFE ✅ File Not Modified",
            text_color="#22c55e"
        )

    else:

        status_box.configure(
            text="MODIFIED ⚠️ File Changed",
            text_color="#ef4444"
        )

# ---------------- COPY HASH ---------------- #

def copy_hash():

    app.clipboard_clear()

    app.clipboard_append(hash_box.cget("text"))

    status_box.configure(
        text="Hash Copied Successfully 📋",
        text_color="white"
    )

# ---------------- MAIN FRAME ---------------- #

main_frame = ctk.CTkFrame(
    app,
    corner_radius=20,
    fg_color="#0B1120"
)

main_frame.pack(
    padx=20,
    pady=20,
    fill="both",
    expand=True
)

# ---------------- TITLE ---------------- #

title = ctk.CTkLabel(
    main_frame,
    text="SecureHash",
    font=("Arial", 42, "bold"),
    text_color="#3B82F6"
)

title.pack(pady=(20, 20))

# ---------------- FILE SECTION ---------------- #

section1 = ctk.CTkLabel(
    main_frame,
    text="1. Choose File",
    font=("Arial", 20, "bold")
)

section1.pack(anchor="w", padx=30)

file_frame = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
)

file_frame.pack(fill="x", padx=30, pady=15)

file_entry = ctk.CTkEntry(
    file_frame,
    width=650,
    height=45,
    font=("Arial", 15),
    placeholder_text="No file selected",
    corner_radius=12
)

file_entry.pack(side="left", padx=(0, 15))

file_entry.configure(state="disabled")

browse_btn = ctk.CTkButton(
    file_frame,
    text="📂 Browse File",
    command=choose_file,
    width=180,
    height=45,
    font=("Arial", 16, "bold"),
    corner_radius=12
)

browse_btn.pack(side="left")

# ---------------- BUTTON SECTION ---------------- #

button_frame = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
)

button_frame.pack(fill="x", padx=30, pady=15)

generate_btn = ctk.CTkButton(
    button_frame,
    text="🛡 Generate Hash",
    command=generate_hash,
    width=350,
    height=50,
    font=("Arial", 16, "bold"),
    corner_radius=12
)

generate_btn.pack(side="left", padx=(0, 20))

verify_btn = ctk.CTkButton(
    button_frame,
    text="🔍 Verify Integrity",
    command=verify_file,
    width=350,
    height=50,
    font=("Arial", 16, "bold"),
    fg_color="#F97316",
    hover_color="#EA580C",
    corner_radius=12
)

verify_btn.pack(side="left")

# ---------------- PROGRESS ---------------- #

progress_title = ctk.CTkLabel(
    main_frame,
    text="Progress",
    font=("Arial", 20, "bold")
)

progress_title.pack(anchor="w", padx=30, pady=(10, 5))

progress_frame = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
)

progress_frame.pack(fill="x", padx=30)

progress_bar = ctk.CTkProgressBar(
    progress_frame,
    width=850,
    height=18,
    corner_radius=20
)

progress_bar.set(0)

progress_bar.pack(side="left", padx=(0, 15))

percentage = ctk.CTkLabel(
    progress_frame,
    text="0%",
    font=("Arial", 16, "bold")
)

percentage.pack(side="left")

# ---------------- HASH SECTION ---------------- #

hash_title = ctk.CTkLabel(
    main_frame,
    text="Hash (SHA-256)",
    font=("Arial", 20, "bold")
)

hash_title.pack(anchor="w", padx=30, pady=(20, 5))

hash_frame = ctk.CTkFrame(
    main_frame,
    corner_radius=15,
    height=90
)

hash_frame.pack(fill="x", padx=30)

hash_box = ctk.CTkLabel(
    hash_frame,
    text="Hash will appear here...",
    font=("Consolas", 13),
    wraplength=700,
    justify="left"
)

hash_box.pack(side="left", padx=20, pady=25)

copy_btn = ctk.CTkButton(
    hash_frame,
    text="📋 Copy",
    command=copy_hash,
    width=100,
    height=40,
    corner_radius=10
)

copy_btn.pack(side="right", padx=20)

# ---------------- STATUS ---------------- #

status_title = ctk.CTkLabel(
    main_frame,
    text="Status",
    font=("Arial", 20, "bold")
)

status_title.pack(anchor="w", padx=30, pady=(20, 5))

status_box = ctk.CTkLabel(
    main_frame,
    text="Waiting for action...",
    height=60,
    font=("Arial", 18),
    corner_radius=15
)

status_box.pack(fill="x", padx=30, pady=(0, 20))

# ---------------- RUN APP ---------------- #

app.mainloop()
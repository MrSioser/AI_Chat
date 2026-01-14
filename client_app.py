import customtkinter as ctk
import requests
import threading

API_URL = "http://127.0.0.1:8000"
ctk.set_appearance_mode("System")

class SimpleChat(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("400x500")
        self.title("AI Chat")
        self.session_id = None

        self.chat_log = ctk.CTkTextbox(self, state="disabled", font=("Consolas", 14))
        self.chat_log.pack(pady=10, padx=10, fill="both", expand=True)

        input_frame = ctk.CTkFrame(self, fg_color="transparent")
        input_frame.pack(fill="x", padx=10, pady=10)

        self.entry = ctk.CTkEntry(input_frame, placeholder_text="Напиши щось...")
        self.entry.pack(side="left", fill="x", expand=True)
        self.entry.bind("<Return>", lambda e: self.send_thread())

        self.btn = ctk.CTkButton(input_frame, text="Send", width=60, command=self.send_thread)
        self.btn.pack(side="left", padx=(10, 0))

        threading.Thread(target=self.connect_to_server).start()

    def log(self, text):
        self.chat_log.configure(state="normal")
        self.chat_log.insert("end", text + "\n\n")
        self.chat_log.configure(state="disabled") 
        self.chat_log.see("end")

    def connect_to_server(self):
        try:
            res = requests.post(f"{API_URL}/chat/start", timeout=5)

            if res.status_code != 201:
                self.after(0, self.log, f"System: Server error {res.status_code}")
                return

            try:
                data = res.json()
            except ValueError:
                self.after(0, self.log, "System: Server returned invalid JSON")
                return

            if "_id" not in data:
                self.after(0, self.log, f"System: Invalid response {data}")
                return

            self.session_id = data["_id"]
            self.after(0, self.log, "System: Готово! Сесія створена.")

        except Exception as e:
            self.after(0, self.log, f"System error: {e}")



    def send_thread(self):
        threading.Thread(target=self.send_message).start()

    def send_message(self):
        text = self.entry.get()
        if not text or not self.session_id: return

        self.entry.delete(0, "end") 
        self.log(f"YOU: {text}")

        try:
            res = requests.post(f"{API_URL}/chat/{self.session_id}", json={"content": text})
            data = res.json()

            if res.status_code != 200:
                self.log(f"System error: {data}")
                return

            if "content" not in data:
                self.log("System: Помилка відповіді AI")
                return

            self.log(f"AI ({data['cost']:.4f}$): {data['content']}")

        except Exception as e:
            self.log(f"Error: {e}")

if __name__ == "__main__":
    app = SimpleChat()
    app.mainloop()
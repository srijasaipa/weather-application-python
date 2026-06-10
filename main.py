import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import weather_service
from datetime import datetime

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather App")
        self.root.state('zoomed')  # Fullscreen window
        
        # Load assets
        self.load_assets()
        
        # Setup UI
        self.setup_ui()

    def load_assets(self):
        try:
            screen_width = self.root.winfo_screenwidth()
            screen_height = self.root.winfo_screenheight()
            
            # Load and resize background
            self.bg_image = Image.open("assets/background.png")
            self.bg_image = self.bg_image.resize((screen_width, screen_height), Image.LANCZOS)
            self.bg_photo = ImageTk.PhotoImage(self.bg_image)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load assets: {e}")
            self.bg_photo = None

    def setup_ui(self):
        # Background
        if self.bg_photo:
            bg_label = tk.Label(self.root, image=self.bg_photo)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Date Display (Top Left with rounded corners effect)
        date_container = tk.Frame(self.root, bg="#ffffff", bd=2, relief="ridge")
        date_container.place(x=40, y=40)
        
        # Get current date
        current_date = datetime.now()
        date_text = current_date.strftime("%A, %B %d, %Y")
        
        self.date_label = tk.Label(
            date_container, 
            text=date_text,
            font=("Segoe UI", 18, "bold"),
            bg="#ffffff",
            fg="#1f2937",
            padx=25,
            pady=15
        )
        self.date_label.pack()
        
        # Update date every day (check every hour)
        self.update_date()

        # Main Container with rounded corners
        self.container = tk.Frame(self.root, bg="#ffffff", bd=3, relief="ridge")
        self.container.place(relx=0.5, rely=0.15, anchor="n", width=650)

        # Title
        title_label = tk.Label(
            self.container, 
            text="🌤️ Weather Forecast", 
            font=("Segoe UI", 28, "bold"), 
            bg="#ffffff", 
            fg="#1e3a8a"
        )
        title_label.pack(pady=25)

        # Search Frame
        search_frame = tk.Frame(self.container, bg="#ffffff")
        search_frame.pack(pady=15, padx=30, fill="x")

        self.city_entry = tk.Entry(
            search_frame, 
            font=("Segoe UI", 15), 
            bd=2, 
            relief="solid",
            fg="#1f2937",
            insertbackground="#1e3a8a"
        )
        self.city_entry.pack(side="left", fill="x", expand=True, padx=(0, 15), ipady=8)
        self.city_entry.bind("<Return>", lambda event: self.get_weather())

        search_btn = tk.Button(
            search_frame, 
            text="🔍 Search", 
            font=("Segoe UI", 13, "bold"), 
            bg="#1e3a8a", 
            fg="white", 
            relief="flat", 
            padx=25,
            pady=10,
            cursor="hand2",
            command=self.get_weather
        )
        search_btn.pack(side="right")
        
        # Hover effect for button
        search_btn.bind("<Enter>", lambda e: search_btn.config(bg="#2563eb"))
        search_btn.bind("<Leave>", lambda e: search_btn.config(bg="#1e3a8a"))

        # Current Weather Display with rounded corners
        self.result_frame = tk.Frame(self.root, bg="#ffffff", bd=3, relief="ridge")
        self.result_frame.place(relx=0.5, rely=0.38, anchor="n", width=650, height=220)
        self.result_frame.place_forget() # Hide initially

        # Forecast Display with rounded corners
        self.forecast_frame = tk.Frame(self.root, bg="#f8fafc", bd=3, relief="ridge")
        self.forecast_frame.place(relx=0.5, rely=0.65, anchor="n", width=950, height=260)
        self.forecast_frame.place_forget() # Hide initially

    def update_date(self):
        """Update the date label and schedule next update"""
        current_date = datetime.now()
        date_text = current_date.strftime("%A, %B %d, %Y")
        self.date_label.config(text=date_text)
        # Update every hour (3600000 ms)
        self.root.after(3600000, self.update_date)
    
    def get_weather(self):
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showwarning("Input Error", "Please enter a city name.")
            return

        # Fetch Data
        weather_data = weather_service.get_current_weather(city)
        forecast_data = weather_service.get_forecast(city)

        if "error" in weather_data:
            messagebox.showerror("Error", weather_data["error"])
            return

        self.display_current_weather(weather_data)
        
        if isinstance(forecast_data, list):
            self.display_forecast(forecast_data)
        else:
            # If forecast failed but current weather worked, just show warning or ignore
            print(f"Forecast error: {forecast_data.get('error')}")

    def display_current_weather(self, data):
        self.result_frame.place(relx=0.5, rely=0.38, anchor="n", width=650, height=220)
        
        # Clear previous
        for widget in self.result_frame.winfo_children():
            widget.destroy()

        # City Name
        tk.Label(
            self.result_frame, 
            text=f"📍 {data['city']}, {data['country']}", 
            font=("Segoe UI", 22, "bold"), 
            bg="#ffffff",
            fg="#1e3a8a"
        ).pack(pady=(15, 5))
        
        # Temp and Condition
        tk.Label(
            self.result_frame, 
            text=f"{data['temp']}°C", 
            font=("Segoe UI", 48, "bold"), 
            bg="#ffffff", 
            fg="#ff5722"
        ).pack(pady=5)
        
        tk.Label(
            self.result_frame, 
            text=data['description'].title(), 
            font=("Segoe UI", 18), 
            bg="#ffffff", 
            fg="#64748b"
        ).pack()
        
        # Details
        tk.Label(
            self.result_frame, 
            text=f"💧 Humidity: {data['humidity']}%", 
            font=("Segoe UI", 14), 
            bg="#ffffff", 
            fg="#475569"
        ).pack(pady=12)

    def display_forecast(self, forecast_list):
        self.forecast_frame.place(relx=0.5, rely=0.65, anchor="n", width=950, height=260)
        
        # Clear previous
        for widget in self.forecast_frame.winfo_children():
            widget.destroy()
            
        tk.Label(
            self.forecast_frame, 
            text="📅 5-Day Forecast", 
            font=("Segoe UI", 20, "bold"), 
            bg="#f8fafc",
            fg="#1e3a8a"
        ).pack(pady=15)
        
        cards_frame = tk.Frame(self.forecast_frame, bg="#f8fafc")
        cards_frame.pack(fill="both", expand=True, padx=15, pady=(0, 10))

        for day in forecast_list:
            card = tk.Frame(cards_frame, bg="#ffffff", bd=2, relief="ridge", padx=10, pady=10)
            card.pack(side="left", fill="both", expand=True, padx=6)
            
            tk.Label(
                card, 
                text=day['date'], 
                font=("Segoe UI", 11, "bold"), 
                bg="#ffffff",
                fg="#1e3a8a"
            ).pack(pady=(8, 5))
            
            tk.Label(
                card, 
                text=f"{day['temp']}°C", 
                font=("Segoe UI", 20, "bold"), 
                bg="#ffffff", 
                fg="#ff5722"
            ).pack(pady=8)
            
            tk.Label(
                card, 
                text=day['description'].title(), 
                font=("Segoe UI", 10), 
                bg="#ffffff",
                fg="#64748b",
                wraplength=120
            ).pack(pady=(5, 8))

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()

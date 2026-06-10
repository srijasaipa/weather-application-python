# Weather App 🌤️

A beautiful, modern weather application built with Python and Tkinter featuring a stunning gradient UI, real-time weather data, and dynamic date display.

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

### 🎨 Modern UI Design
- **Beautiful gradient background** - Sunset sky transitioning from deep blue → purple → pink → orange
- **Rounded corners** on all UI elements using ridge relief styling
- **Glassmorphism effects** with semi-transparent white cards
- **Clean, professional interface** with modern typography
- **Responsive layout** that adapts to fullscreen

### 📅 Dynamic Date Display
- **Auto-updating date** displayed in top-left corner
- **Smart refresh** - Updates every hour automatically
- **Clean format** - Shows full day and date (e.g., "Friday, January 10, 2026")
- **Rounded card design** with professional styling

### 🌤️ Weather Information
- **Current weather conditions** with temperature, humidity, and description
- **Large temperature display** (48pt) for easy reading
- **Location information** with city and country
- **5-day weather forecast** with individual cards for each day
- **Real-time data** from OpenWeatherMap API
- **City search functionality** with Enter key support

### 🎯 Interactive Elements
- **Hover effects** on search button (color changes on mouse over)
- **Emoji indicators** for better visual communication (📍, 💧, 🔍, 📅)
- **Smooth transitions** and professional animations
- **Keyboard shortcuts** - Press Enter to search

## 📸 Screenshots

The app features a clean, modern interface with:
- Gradient sunset background (no text overlay)
- Rounded corner cards for all UI elements
- Professional Segoe UI typography
- Vibrant color scheme (deep blue #1e3a8a, orange #ff5722)
- Intuitive search and display layout

## 🚀 Installation

### Prerequisites
- Python 3.x installed on your system
- Internet connection for weather data

### Steps

1. **Clone the repository:**
```bash
git clone https://github.com/YOUR_USERNAME/weather-antigravity.git
cd weather-antigravity
```

2. **Install required dependencies:**
```bash
pip install -r requirements.txt
```

3. **Set up OpenWeatherMap API Key:**
   - Sign up for a free API key at [OpenWeatherMap](https://openweathermap.org/api)
   - Open `weather_service.py`
   - Replace the API_KEY value on line 4 with your own key:
   ```python
   API_KEY = "your_api_key_here"
   ```

4. **Run the application:**
```bash
python main.py
```

## 📦 Requirements

The project uses the following Python packages (see `requirements.txt`):

- **requests** - For making HTTP requests to the weather API
- **pillow** - For image processing and background handling
- **tkinter** - GUI framework (usually comes pre-installed with Python)

Install all dependencies with:
```bash
pip install -r requirements.txt
```

## 🎮 Usage

1. **Launch the application** by running `python main.py`
2. **Enter a city name** in the search box (e.g., "London", "New York", "Tokyo")
3. **Click the 🔍 Search button** or press **Enter**
4. **View results:**
   - Current weather with temperature and humidity
   - 5-day forecast with daily temperatures and conditions
5. **Search for different cities** as needed

## 📁 Project Structure

```
weather-antigravity/
├── main.py                 # Main application with UI and logic
├── weather_service.py      # Weather API integration (OpenWeatherMap)
├── rounded_frame.py        # Helper module for rounded corners (optional)
├── create_bg.py            # Script to create placeholder background
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore rules
├── README.md              # This file
├── assets/
│   └── background.png     # Gradient sunset background image
└── __pycache__/           # Python cache (auto-generated)
```

## 🛠️ Technologies Used

- **Python 3.x** - Core programming language
- **Tkinter** - Native Python GUI framework
- **Pillow (PIL)** - Image processing library
- **OpenWeatherMap API** - Real-time weather data source
- **Requests** - HTTP library for API calls

## 🎨 Design Details

### Color Palette
- **Primary**: Deep Blue (#1e3a8a)
- **Accent**: Vibrant Orange (#ff5722)
- **Background**: Gradient (blue → purple → pink → orange)
- **Text**: Dark Gray (#1f2937) and Slate (#64748b, #475569)
- **Cards**: White (#ffffff) with light backgrounds (#f8fafc)

### Typography
- **Font Family**: Segoe UI (modern, clean system font)
- **Title**: 28pt bold
- **Temperature**: 48pt bold (current), 20pt bold (forecast)
- **Date**: 18pt bold
- **Body Text**: 10-15pt regular

### UI Components
- **Date Container**: Rounded card with bd=2, ridge relief
- **Main Container**: Rounded card with bd=3, ridge relief
- **Weather Card**: Rounded display with bd=3, ridge relief
- **Forecast Container**: Rounded frame with bd=3, ridge relief
- **Forecast Day Cards**: Individual rounded cards with bd=2, ridge relief

## 🔧 Configuration

### Weather API
The app uses OpenWeatherMap API. To use your own API key:

1. Get a free API key from [OpenWeatherMap](https://openweathermap.org/api)
2. Edit `weather_service.py` line 4:
```python
API_KEY = "your_api_key_here"
```

### Background Image
To change the background:
- Replace `assets/background.png` with your own image (recommended: 1920x1080)
- Or run `create_bg.py` to generate a simple placeholder

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Fork this repository
- Create a feature branch (`git checkout -b feature/AmazingFeature`)
- Commit your changes (`git commit -m 'Add some AmazingFeature'`)
- Push to the branch (`git push origin feature/AmazingFeature`)
- Open a Pull Request

## 📝 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Created with ❤️ using Python and Tkinter

## 🙏 Acknowledgments

- Weather data provided by [OpenWeatherMap](https://openweathermap.org/)
- UI inspiration from modern weather applications
- Gradient background designed for professional aesthetic

---

**⚠️ Note**: Make sure to configure your OpenWeatherMap API key in `weather_service.py` before running the application. The current key in the file may have usage limits or expire.

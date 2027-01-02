# 🌦️ SkySense AI

### ✨ AI-Powered Smart Weather Forecasting & Analytics Platform

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge\&logo=python\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge\&logo=streamlit\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Database-SQLite-blue?style=for-the-badge&logo=sqlite&logoColor=white](https://img.shields.io/badge/Database-SQLite-blue?style=for-the-badge\&logo=sqlite\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Status-Live-success?style=for-the-badge](https://img.shields.io/badge/Status-Live-success?style=for-the-badge)" /> \</p>

\<p align="center">   🌍 Explore Weather | 🤖 Discover Insights | 📊 Make Smarter Decisions \</p>

\<p align="center">
&#x20; \<a href="[https://skysense-ai-v1zr.onrender.com](https://skysense-ai-v1zr.onrender.com)">
&#x20;   🚀 \<b>EXPLORE LIVE APPLICATION\</b>
&#x20; \</a>
\</p>

---

## 🌟 About The Project

**SkySense AI** is an intelligent weather monitoring and forecasting platform designed to provide real-time weather information, AI-powered weather insights, interactive visualizations, and detailed weather analytics.

The platform combines weather data and intelligent recommendations through a modern, user-friendly interface with a beautiful **Lavender & White** theme.

## 🚀 Key Features

| Feature                     | Description                                      |
| --------------------------- | ------------------------------------------------ |
| 🌤️ Live Weather            | Real-time weather updates for different cities   |
| 🤖 AI Forecast              | AI-assisted weather insights and recommendations |
| 🚨 Weather Alerts           | Important weather alerts and notifications       |
| 🏙️ City Comparison         | Compare weather conditions between cities        |
| 📊 Analytics Dashboard      | Interactive weather charts and analytics         |
| 🗺️ Interactive Weather Map | Geographical weather visualization               |
| 📄 Weather Reports          | Generate and download weather reports            |
| 🌍 Multi-Language Support   | Weather information in multiple languages        |
| 📈 Historical Weather       | Explore previously saved weather records         |
| 📥 Data Export              | Download supported weather data and reports      |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend]
    B --> C[Backend Services]

    C --> D[Weather API]
    C --> E[AI Engine]
    C --> F[Data Processor]
    C --> G[Alert Service]
    C --> H[Database]

    D --> I[OpenWeather API]
    E --> J[Weather Insights]
    F --> K[Analytics and Charts]
    G --> L[Weather Notifications]
    H --> M[SQLite Database]

    J --> B
    K --> B
    L --> B
    M --> B
```

## 🔄 Application Workflow

```mermaid
flowchart TD
    A([Start Application]) --> B[Open SkySense AI]
    B --> C[Select Application Feature]
    C --> D[Enter City Name]
    D --> E[Fetch Weather Data]
    E --> F[Process Weather Information]
    F --> G[Generate AI Insights]
    G --> H[Display Weather Results]
    H --> I{User Action}
    I --> J[View Analytics]
    I --> K[Compare Cities]
    I --> L[Generate Reports]
    I --> M[Save Weather History]
    J --> N([End])
    K --> N
    L --> N
    M --> N
```

## 🗄️ Database ER Diagram

SkySense AI uses SQLite to store historical weather information.

```mermaid
erDiagram
    WEATHER_HISTORY {
        INTEGER id PK
        TEXT city
        REAL temperature
        REAL humidity
        REAL wind_speed
        TIMESTAMP recorded_at
    }
```

### Database Details

| Column      | Data Type | Description          |
| ----------- | --------- | -------------------- |
| id          | INTEGER   | Primary key          |
| city        | TEXT      | City name            |
| temperature | REAL      | Temperature          |
| humidity    | REAL      | Humidity percentage  |
| wind_speed  | REAL      | Wind speed           |
| recorded_at | TIMESTAMP | Record creation time |

## 📸 Screenshots

<p align="center">
  <img src="assets/images/home_dashboard.png" width="900" alt="SkySense AI Home Dashboard">
</p>
<p align="center">
  <img src="assets/images/live_weather.png" width="900" alt="SkySense AI Live Weather">
</p>
<!-- AI Forecast -->
<p align="center">
  <img src="assets/images/ai_forecast.png" width="900" alt="AI Forecast">
</p>

<!-- Alerts -->
<p align="center">
  <img src="assets/images/alerts.png" width="900" alt="Weather Alerts">
</p>

<!-- Analytics -->
<p align="center">
  <img src="assets/images/analytics.png" width="900" alt="Weather Analytics">
</p>

<!-- City Comparison -->
<p align="center">
  <img src="assets/images/city_comparison.png" width="900" alt="City Comparison">
</p>

<!-- Reports -->
<p align="center">
  <img src="assets/images/reports.png" width="900" alt="Weather Reports">
</p>

<!-- Settings -->
<p align="center">
  <img src="assets/images/settings.png" width="900" alt="Settings">
</p>

<!-- Weather Map -->
<p align="center">
  <img src="assets/images/weather_map.png" width="900" alt="Weather Map">
</p>


## 🛠️ Technologies Used

### 💻 Programming Language

- Python

### 🎨 Frontend & UI

- Streamlit
- HTML
- CSS

### 📊 Data Analysis & Visualization

- Pandas
- NumPy
- Plotly

### 🤖 AI & Weather Intelligence

- Scikit-learn
- Python-based AI recommendation logic

### 🗺️ Mapping

- Folium
- Streamlit-Folium

### 🗄️ Database

- SQLite

### 🌐 API Integration

- OpenWeather API

## 📂 Project Structure

```text
SkySense-AI/
│
├── .devcontainer/
│
├── assets/
│   ├── fonts/
│   ├── icons/
│   ├── images/
│   │   ├── home_dashboard.png
│   │   ├── live_weather.png
│   │   ├── ai_forecast.png
│   │   ├── alerts.png
│   │   ├── analytics.png
│   │   ├── city_comparison.png
│   │   ├── reports.png
│   │   ├── settings.png
│   │   └── weather_map.png
│   └── logo/
│
├── backend/
│   ├── ai_engine.py
│   ├── alert_service.py
│   ├── data_processor.py
│   ├── database.py
│   └── weather_api.py
│
├── data/
├── frontend/
│   ├── view/
│   └── app.py
│
├── styles/
├── .gitignore
├── config.py
├── requirements.txt
├── test_weather.py
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/NESHIKA-A/SkySense-AI.git
```

### 2. Navigate to Project Folder

```bash
cd SkySense-AI
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure OpenWeather API

Create a `.env` file inside the `frontend` folder.

Add your API key:

```text
OPENWEATHER_API_KEY=your_api_key_here
```

Keep your API key private. Never upload secret keys to GitHub.

### 7. Run Application

```bash
streamlit run frontend/app.py
```

## 🎨 UI Theme

- 💜 Primary Theme: Lavender
- 🤍 Secondary Theme: White
- ✨ Modern and clean interface
- 📱 Responsive dashboard layout
- 📊 Interactive visualizations

## 🌐 Live Application

🚀 **Try SkySense AI Online**

[Open SkySense AI](https://skysense-ai-v1zr.onrender.com)

## 🔮 Future Enhancements

- 🌧️ Advanced rainfall prediction
- 🧠 Enhanced machine learning-based forecasting
- 📍 Location-based weather intelligence
- 📱 Mobile-friendly application experience
- 📊 Advanced climate trend analysis

## 👩‍💻 Developer

**Neshika A**

🎓 B.Tech – Artificial Intelligence and Data Science

💻 Passionate about Python, AI and Data Science.

---

\<p align="center">
&#x20; ⭐ If you find SkySense AI interesting, consider giving this repository a star!
\</p>

\<p align="center">
&#x20; 💜 Built with passion, Python and AI.
\</p>


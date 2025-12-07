# 🚀 Running the Streamlit Version

## Quick Start

### 1. Install Dependencies
```bash
pip install -r streamlit_requirements.txt
```

### 2. Run the App
```bash
streamlit run streamlit_app.py
```

### 3. Access the App
The app will automatically open in your browser at:
```
http://localhost:8501
```

## Features in Streamlit Version

### ✨ Web Interface
- Modern, responsive design
- Real-time video feed
- Interactive controls
- Live metrics dashboard

### 📊 Live Statistics
- Total blinks counter
- Blink rate per minute
- Current emotion display
- Gaze direction
- Session duration
- Focus time tracking

### 📈 Analytics
- Emotion distribution chart
- Gaze pattern chart
- Real-time updates
- Historical data

### 🎮 Controls
- **Start/Stop Monitoring**: Toggle webcam
- **Reset Statistics**: Clear all data
- **Save Session**: Export to JSON
- **Adjustable Threshold**: Customize blink rate alert

### 🔔 Health Alerts
- Visual alerts when blink rate < threshold
- Color-coded status indicators
- Real-time health monitoring

## Advantages of Streamlit Version

1. **Web-Based**: Access from any browser
2. **No Installation**: Just run and open browser
3. **Better UI**: Modern, professional interface
4. **Easy Sharing**: Share URL with others
5. **Interactive**: Sliders, buttons, charts
6. **Responsive**: Works on different screen sizes

## Troubleshooting

### Webcam Not Working
- Allow browser webcam permissions
- Check if other apps are using webcam
- Try different browser (Chrome recommended)

### Slow Performance
- Close other browser tabs
- Reduce video quality in code
- Use local deployment

### Port Already in Use
```bash
streamlit run streamlit_app.py --server.port 8502
```

## Customization

Edit `streamlit_app.py` to customize:
- Blink rate threshold
- Video resolution
- Update frequency
- UI colors and layout

## Deployment Options

### Local Network
```bash
streamlit run streamlit_app.py --server.address 0.0.0.0
```
Access from other devices: `http://YOUR_IP:8501`

### Cloud Deployment
- **Streamlit Cloud**: Free hosting
- **Heroku**: Easy deployment
- **AWS/Azure**: Production ready

## Tips for Best Experience

1. **Good Lighting**: Ensure face is well-lit
2. **Camera Position**: Eye level, 2-3 feet away
3. **Stable Connection**: Use wired internet if possible
4. **Modern Browser**: Chrome or Firefox recommended
5. **Close Other Apps**: Free up system resources

## Comparison: OpenCV vs Streamlit

| Feature | OpenCV Version | Streamlit Version |
|---------|---------------|-------------------|
| Interface | Desktop window | Web browser |
| Setup | Direct run | Browser access |
| UI | Basic overlay | Modern dashboard |
| Sharing | Screen share | URL share |
| Analytics | Basic | Interactive charts |
| Deployment | Local only | Cloud ready |

## Which Version to Use?

**Use OpenCV Version (`ultimate_monitor.py`) if:**
- Need maximum performance
- Running locally only
- Want desktop application
- Prefer traditional GUI

**Use Streamlit Version (`streamlit_app.py`) if:**
- Want web interface
- Need to share with others
- Prefer modern UI
- Want interactive analytics
- Planning cloud deployment

---

**Enjoy your AI-powered health monitoring! 🎯**

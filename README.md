# Calculator Application

A full-stack calculator application that uses AI (Google Gemini) to analyze hand-drawn mathematical expressions and solve them. The application consists of a React TypeScript frontend and a FastAPI Python backend.

## Features

- **Hand-drawn Math Recognition**: Draw mathematical expressions on a canvas
- **AI-Powered Analysis**: Uses Google Gemini AI to interpret and solve expressions
- **Variable Assignment**: Support for variable assignments and reuse
- **Real-time Results**: Get instant results with LaTeX rendering
- **Interactive Canvas**: Color selection and drawing tools
- **Draggable Results**: Move result displays around the canvas

## Project Structure

```
calc-fe-main/
├── frontend/          # React TypeScript frontend
│   ├── src/
│   │   ├── components/
│   │   ├── screens/
│   │   └── ...
│   ├── package.json
│   └── .env
├── backend/           # FastAPI Python backend
│   ├── apps/
│   │   └── calculator/
│   ├── venv/
│   ├── main.py
│   ├── requirements.txt
│   └── .env
├── start-frontend.bat
├── start-backend.bat
├── start-both.ps1
└── README.md
```

## Prerequisites

- **Python 3.8+** (for backend)
- **Node.js 16+** (for frontend)
- **Google Gemini API Key** ([Get it here](https://makersuite.google.com/app/apikey))

## Setup Instructions

### 1. Clone and Navigate
```bash
cd calc-fe-main
```

### 2. Backend Setup

1. Navigate to backend directory:
   ```bash
   cd backend
   ```

2. Create and activate virtual environment:
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python -m venv venv
   source venv/bin/activate
   ```

3. Install Python dependencies:
   ```bash
   pip install fastapi uvicorn python-dotenv Pillow google-generativeai
   ```

4. Configure environment variables:
   - Open `backend/.env`
   - Replace `your_gemini_api_key_here` with your actual Gemini API key:
   ```
   GEMINI_API_KEY=your_actual_api_key_here
   ```

### 3. Frontend Setup

1. Navigate to frontend directory:
   ```bash
   cd ../frontend
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

3. Environment variables are already configured in `frontend/.env`

## Running the Application

### Option 1: Using PowerShell Script (Recommended for Windows)
```powershell
.\start-both.ps1
```

### Option 2: Using Batch Files (Windows)

**Terminal 1 - Backend:**
```bash
.\start-backend.bat
```

**Terminal 2 - Frontend:**
```bash
.\start-frontend.bat
```

### Option 3: Manual Start

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\activate    # Windows
# source venv/bin/activate  # macOS/Linux
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```
```

## Usage

1. **Access the Application**:
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8900

2. **Using the Calculator**:
   - Draw mathematical expressions on the black canvas
   - Use color swatches to change drawing color
   - Click "Run" to analyze your drawing
   - Results will appear as draggable LaTeX expressions
   - Click "Reset" to clear the canvas

3. **Supported Operations**:
   - Basic arithmetic: `2 + 3`, `5 * 4`, `10 / 2`
   - Variable assignments: `x = 5`, `y = 10`
   - Equations: `x^2 + 2x + 1 = 0`
   - Complex expressions using assigned variables

## API Endpoints

- `GET /`: Health check
- `POST /calculate`: Analyze mathematical expression image
  - Request body: `{"image": "base64_image_data", "dict_of_vars": {}}`
  - Response: `{"message": "Image processed", "data": [...], "status": "success"}`

## Troubleshooting

### Backend Issues
- **Port 8900 already in use**: Change `PORT` in `backend/.env`
- **Gemini API errors**: Verify your API key in `backend/.env`
- **Import errors**: Ensure all dependencies are installed in the virtual environment

### Frontend Issues
- **Port 5173 already in use**: Vite will automatically use the next available port
- **Build errors**: Run `npm run build` to check for TypeScript issues
- **API connection issues**: Verify backend is running and `VITE_API_URL` in `frontend/.env` is correct

## Development

### Building for Production

**Frontend:**
```bash
cd frontend
npm run build
npm run preview  # To preview production build
```

**Backend:**
The FastAPI server is production-ready. For deployment, consider using:
- Gunicorn with Uvicorn workers
- Docker containers
- Cloud platforms (AWS, GCP, Azure)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

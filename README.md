# Recipe Finder

A simple recipe finder application with React frontend and Flask backend.

## Prerequisites

- Python 3.x
- Node.js and npm

## Getting Started

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install Python dependencies:
   ```bash
   pip install -r ../requirements.txt
   ```

3. Start the Flask server:
   ```bash
   python main.py
   ```

   The backend will run on `http://localhost:5000`

### Frontend Setup

1. Open a new terminal and navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```

   The frontend will run on `http://localhost:5173` (or the port shown in terminal)

## Usage

1. Open your browser and go to `http://localhost:5173`
2. Use the search filters to find recipes
3. Click "Click here" in any row to view recipe details

## Project Structure

```
securin/
├── backend/          # Flask API server
├── frontend/         # React frontend application
└── requirements.txt  # Python dependencies
```

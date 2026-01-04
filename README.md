# Flask Dictionary App

This project is a simple Flask web application that allows users to enter a word and retrieve its meaning using web scraping techniques. The application features a user-friendly interface styled with Tailwind CSS.

## Project Structure

```
flask-dictionary-app
├── app.py                  # Main entry point of the Flask application
├── requirements.txt        # Python dependencies for the project
├── package.json            # Front-end dependencies management
├── tailwind.config.js      # Tailwind CSS configuration
├── postcss.config.js       # PostCSS configuration
├── src
│   └── styles
│       └── input.css       # Tailwind CSS and custom styles
├── templates
│   ├── base.html           # Base HTML template
│   └── index.html          # Main template with input and output
├── static
│   ├── css                 # Compiled CSS files
│   └── js
│       └── main.js         # Custom JavaScript for the application
├── .gitignore              # Files and directories to ignore by Git
└── README.md               # Project documentation
```

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd flask-dictionary-app
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install front-end dependencies:**
   ```bash
   npm install
   ```

5. **Build the CSS:**
   ```bash
   npm run build
   ```

6. **Run the Flask application:**
   ```bash
   python app.py
   ```

7. **Open your browser and go to:**
   ```
   http://127.0.0.1:5000
   ```

## Usage

- Enter a word in the input box and click the submit button to retrieve its meaning.
- The meaning will be displayed below the input box.

## Contributing

Feel free to submit issues or pull requests for any improvements or bug fixes.
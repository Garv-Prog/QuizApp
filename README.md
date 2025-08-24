# QuizApp

A Python-based quiz application that fetches questions from QuizAPI.io and displays them in an interactive console interface.

## Description

QuizApp is a command-line quiz application built with Python that allows users to fetch and display quiz questions from the QuizAPI.io service. Users can customize their quiz experience by selecting the number of questions, category, and difficulty level.

## Features

- ✅ Interactive console-based interface
- ✅ Customizable quiz parameters (number of questions, category, difficulty)
- ✅ Integration with QuizAPI.io for diverse question categories
- ✅ Environment variable configuration for API credentials
- ✅ Clean question display with multiple choice answers
- ✅ Error handling for API requests

## Project Structure

```
QuizApp/
├── Src/
│   └── main.py          # Main application logic and QuizClient class
├── config.py            # Configuration management with environment variables
├── .env                 # Environment variables (API_KEY, URL)
├── README.md           # Project documentation
├── .gitignore          # Git ignore file
└── LICENSE             # MIT License
```

## Requirements

- Python 3.6+
- `requests` library for API calls
- `python-dotenv` for environment variable management
- Active internet connection
- Valid QuizAPI.io API key

## Installation

1. **Get an API key from QuizAPI.io:**
   - Visit [https://quizapi.io/](https://quizapi.io/)
   - Sign up and obtain your API key

2. **Clone the repository:**
   ```bash
   git clone https://github.com/Garv-Prog/QuizApp.git
   cd QuizApp
   ```

3. **Install dependencies:**
   ```bash
   pip install requests python-dotenv
   ```

4. **Configure environment variables:**
   - Edit the `.env` file in the project root
   - Replace `'API_KEY'` with your actual QuizAPI.io API key
   - Replace `"YOUR_URL"` with the QuizAPI.io endpoint URL
   
   Example `.env` file:
   ```
   API_KEY=your_actual_api_key_here
   URL=https://quizapi.io/api/v1/questions
   ```

## Usage

1. **Run the application:**
   ```bash
   python Src/main.py
   ```
   
   Or use the module format:
   ```bash
   python -m Src.main
   ```

2. **Follow the interactive prompts:**
   - Enter the number of questions (default: 5)
   - Specify a category (e.g., Linux, DevOps, Python)
   - Choose difficulty level (Easy, Medium, Hard)

3. **View the quiz questions:**
   - Questions will be displayed with multiple choice answers
   - Each question is numbered for easy reference

## Example Usage

```
$ python Src/main.py
Number of questions (default 5):
10
Category (e.g., Linux, DevOps):
Python
Difficulty (Easy, Medium, Hard):
Medium

Fetching quiz questions...

Q1: What is the output of print(type([]))

- <class 'list'>
- <class 'array'>
- <class 'tuple'>
- <class 'dict'>

...
```

## Configuration

The application uses environment variables for configuration:

- `API_KEY`: Your QuizAPI.io API key
- `URL`: The QuizAPI.io endpoint URL

These are loaded from the `.env` file using the `python-dotenv` library and managed through the `Config` class in `config.py`.

## Error Handling

The application includes error handling for:
- Invalid API responses
- Network connectivity issues
- Missing or invalid API credentials
- Malformed quiz data

## Contributing

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Author

- **Garv** - Initial work

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [QuizAPI.io](https://quizapi.io/) for providing the quiz questions API
- Python community for the excellent libraries used in this project

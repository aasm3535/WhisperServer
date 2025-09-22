# Whisper Server

A simple Python-based server utilizing OpenAI's Whisper for speech-to-text transcription.

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

For MacOS and Linux, ensure bash is available (default on most systems).

## Installation

1. Clone or download the project files.
2. Navigate to the project directory.
3. Install the required dependencies:

   ```
   pip install -r requirements.txt
   ```

## Running the Server

The server can be launched using platform-specific scripts or directly via Python.

### Windows

Use the provided `launch_windows.bat` (if available) or run:

```
python whisper_server.py
```

### MacOS

Make the script executable and run:

```
chmod +x launch_macos.sh
./launch_macos.sh
```

This will install dependencies and start the server.

### Linux

Make the script executable and run:

```
chmod +x launch_linux.sh
./launch_linux.sh
```

This will install dependencies and start the server.

### Direct Launch (All Platforms)

After installing dependencies manually:

```
python whisper_server.py
```

The server will start on the default port (typically 8000). Access it via `http://localhost:8000` in your browser or API client.

## Usage

- Send audio files via POST requests to the `/transcribe` endpoint.
- Refer to `whisper_server.py` for API details and endpoints.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
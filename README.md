# Flask Echo Service - Codility Exercise

A Flask web application with two HTTP endpoints: an echo service and an authenticated banner management system.

## Features

- **GET /echo**: Echoes back a message with optional banner header
- **POST /set_banner**: Admin-authenticated endpoint to set a banner for future echo responses

## Quick Start with Docker

### Prerequisites

- Docker
- Docker Compose

### Running the Application

1. Build and start the container:
```bash
docker-compose up --build
```

The application will be available at `http://127.0.0.1:8080`

2. To run in detached mode:
```bash
docker-compose up -d
```

3. To stop the application:
```bash
docker-compose down
```

## Running Without Docker

### Prerequisites

- Python 3.11+
- pip

### Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

## Testing

### Automated Tests with Docker

The easiest way to run tests is using Docker:

1. Start the application:
```bash
docker-compose up -d
```

2. Run the test suite:
```bash
./run_tests.sh
```

Or manually:
```bash
docker build -f Dockerfile.test -t flask-app-tests . && docker run --network host flask-app-tests
```

### Automated Tests (Without Docker)

If running locally without Docker:

1. Install test dependencies:
```bash
pip install requests
```

2. Start the application in another terminal:
```bash
python app.py
```

3. Run the tests:
```bash
python test_app.py
```

### Manual Testing

**Test /echo endpoint:**
```bash
curl -v "http://127.0.0.1:8080/echo?message=Test"
```

**Test /set_banner:**
```bash
curl -v -H "admin-auth: 1234" -d "banner=Hello" http://127.0.0.1:8080/set_banner
```

**Test /echo with banner:**
```bash
curl -v "http://127.0.0.1:8080/echo?message=Test"
# Response includes: banner: Hello
```

**Test 406 errors:**
```bash
# No message parameter
curl -v "http://127.0.0.1:8080/echo"

# Extra parameters
curl -v "http://127.0.0.1:8080/echo?message=Test&extra=param"
```

**Test 405 error:**
```bash
curl -v -X POST "http://127.0.0.1:8080/echo"
```

**Test 403 error:**
```bash
curl -v -H "admin-auth: wrong" -d "banner=Hello" http://127.0.0.1:8080/set_banner
```

## API Documentation

### GET /echo

Echoes back the message parameter.

**Parameters:**
- `message` (required): The message to echo back

**Response:**
- `200 OK`: Returns the message in response body
- `406 NOT ACCEPTABLE`: Missing message parameter or extra parameters present
- `405 METHOD NOT ALLOWED`: Wrong HTTP method

**Headers:**
- `banner`: Included if a banner has been set via `/set_banner`

**Examples:**
```bash
# Success
curl "http://127.0.0.1:8080/echo?message=hello"
# Response: hello

# Missing parameter
curl "http://127.0.0.1:8080/echo"
# Response: 406 NOT ACCEPTABLE

# Extra parameters
curl "http://127.0.0.1:8080/echo?message=hello&extra=param"
# Response: 406 NOT ACCEPTABLE
```

### POST /set_banner

Sets a banner that will be included in future `/echo` responses.

**Authentication:**
- Header: `admin-auth: 1234`

**Body (form-urlencoded):**
- `banner`: The banner text to set

**Response:**
- `200 OK`: Banner set successfully
- `403 FORBIDDEN`: Authentication failed
- `405 METHOD NOT ALLOWED`: Wrong HTTP method

**Examples:**
```bash
# Success
curl -X POST http://127.0.0.1:8080/set_banner \
  -H "admin-auth: 1234" \
  -d "banner=MyBanner"

# Missing authentication
curl -X POST http://127.0.0.1:8080/set_banner \
  -d "banner=MyBanner"
# Response: 403 FORBIDDEN
```

## Project Structure

```
.
├── app.py                 # Main Flask application
├── test_app.py           # Automated test suite
├── requirements.txt      # Python dependencies
├── Dockerfile            # Docker image definition
├── docker-compose.yml    # Docker Compose configuration
└── README.md             # This file
```

## Notes

- The application runs on `127.0.0.1:8080` (fixed port)
- Banner state is stored in memory and resets on application restart
- Authentication PIN is hardcoded as `1234`

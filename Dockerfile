FROM python:3.11-slim

# Set the working directory
WORKDIR /app

# Copy requirement files and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all the rest of the source code
COPY . .

# Expose the port the server listens on
EXPOSE 8080

# Command to run the application using gunicorn
# Runs the server.py file via the 'server:app' command
CMD ["python", "-m", "gunicorn", "--bind", "0.0.0.0:8080", "server:app"]
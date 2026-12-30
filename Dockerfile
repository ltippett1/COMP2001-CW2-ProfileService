FROM python:3.11-slim-bookworm

# Add Microsoft SQL SErver requirements 
ENV ACCEPT_EULA=Y

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    ca-certificates \
    gcc \
    g++ \
    gnupg \
    unixodbc \
    unixodbc-dev \
    libgssapi-krb5-2 \
    && rm -rf /var/lib/apt/lists/*

# Add Microsofts package repository
RUN curl -fsSLo /tmp/packages-microsoft-prod.deb \
    https://packages.microsoft.com/config/debian/12/packages-microsoft-prod.deb \
    && dpkg -i /tmp/packages-microsoft-prod.deb \
    && rm /tmp/packages-microsoft-prod.deb

# Install Microsoft ODBC Driver 17
RUN apt-get update \
    && ACCEPT_EULA=Y apt-get install -y --no-install-recommends msodbcsql17 \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy application files into the container
COPY . .

# Upgrade pip and install Python dependencies
RUN python -m pip install --upgrade pip

RUN python -m pip install --no-cache-dir -r requirements.txt

# Clean up package files
RUN apt-get clean

# Expose the Flask application port
EXPOSE 8000

# Start the Flask application
CMD ["python", "app.py"]
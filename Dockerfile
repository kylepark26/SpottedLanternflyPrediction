# included docker notes for review

# Start with Python 3.13 pre-installed
FROM python:3.13-slim

# Create and move into /app folder inside container (cd /app)
WORKDIR /app

# Copy requirements first
COPY requirements.txt .

# Install all Python packages
RUN pip install --no-cache-dir -r requirements.txt

# Copy everything else
COPY . .

# Container uses port 8888
EXPOSE 8888

# Run Jupyter Notebook when container starts
CMD ["jupyter", "notebook", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root"]

# docker build, builds an image
# -t slf-prediction, "name it 'slf-prediction"
# ., use the dockerfile in current directory
# docker build -t slf-prediction .
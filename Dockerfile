# Sử dụng Python 3.11 slim image để giảm kích thước
FROM python:3.11-slim

# Thiết lập working directory
WORKDIR /app

# Copy requirements và install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy toàn bộ source code
COPY src/ ./src/
COPY Docs/ ./Docs/

# Tạo thư mục cho Streamlit config
RUN mkdir -p /root/.streamlit

# Tạo file config cho Streamlit
RUN echo '\
[server]\n\
headless = true\n\
port = 8501\n\
enableCORS = false\n\
address = 0.0.0.0\n\
\n\
[browser]\n\
gatherUsageStats = false\n\
' > /root/.streamlit/config.toml

# Expose port
EXPOSE 8501

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8501/_stcore/health || exit 1

# Command để chạy app
CMD ["streamlit", "run", "src/app.py"]

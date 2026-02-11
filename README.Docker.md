# Hướng dẫn chạy Jija Tool với Docker

## Yêu cầu
- Docker Desktop đã cài đặt
- File `.env` với các biến môi trường cần thiết

## Cách 1: Sử dụng Docker Compose (Khuyến nghị)

### 1. Tạo file .env
```bash
cp .env.example .env
# Sau đó chỉnh sửa .env với thông tin thực tế
```

### 2. Build và chạy
```bash
docker-compose up -d
```

### 3. Xem logs
```bash
docker-compose logs -f
```

### 4. Dừng service
```bash
docker-compose down
```

### 5. Rebuild sau khi thay đổi code
```bash
docker-compose up -d --build
```

## Cách 2: Chạy trực tiếp với Docker

### 1. Build image
```bash
docker build -t jija-tool .
```

### 2. Chạy container
```bash
docker run -d \
  --name jija-tool \
  -p 8501:8501 \
  --env-file .env \
  jija-tool
```

### 3. Xem logs
```bash
docker logs -f jija-tool
```

### 4. Dừng và xóa container
```bash
docker stop jija-tool
docker rm jija-tool
```

## Truy cập ứng dụng
Sau khi container chạy, truy cập: **http://localhost:8501**

## Troubleshooting

### Port đã được sử dụng
Nếu port 8501 đã được sử dụng, thay đổi port mapping:
```bash
# Docker Compose: Sửa trong docker-compose.yml
ports:
  - "8502:8501"

# Docker: 
docker run -d -p 8502:8501 --env-file .env jija-tool
```

### Container không start
```bash
# Kiểm tra logs
docker logs jija-tool

# Kiểm tra container status
docker ps -a
```

### Rebuild image sau khi thay đổi requirements
```bash
docker-compose build --no-cache
docker-compose up -d
```

## Quản lý Resources

### Xem resource usage
```bash
docker stats jija-tool
```

### Dọn dẹp unused images/containers
```bash
docker system prune -a
```

## Notes
- File `.env` không được commit lên git (đã có trong .gitignore)
- Sử dụng `.env.example` làm template
- Container sẽ tự động restart khi có lỗi (restart: unless-stopped)

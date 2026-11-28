# 1. Get Python image from Docker Hub
FROM python:3.13-slim

# 2. Create application directory
WORKDIR /app

# 3. Copy project files into container
COPY . .

# 4. Execute Employee Management application
CMD ["python", "basic_class_02.py"]
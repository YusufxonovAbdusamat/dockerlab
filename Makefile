.PHONY: help build up down logs shell clean restart test

help:
	@echo "Docker Vulnerability Lab - Available Commands:"
	@echo ""
	@echo "  make build        - Build Docker image"
	@echo "  make up           - Start containers"
	@echo "  make down         - Stop containers"
	@echo "  make logs         - Show container logs"
	@echo "  make shell        - Enter container shell (as hacker user)"
	@echo "  make shell-root   - Enter container shell (as root user)"
	@echo "  make clean        - Remove containers and images"
	@echo "  make restart      - Restart containers"
	@echo "  make test         - Test web server and SSH"

build:
	docker-compose build

up:
	docker-compose up -d
	@echo "✅ Containers started!"
	@echo "🌐 Web: http://localhost:5000"
	@echo "🔐 SSH: ssh -p 2222 hacker@localhost"

down:
	docker-compose down
	@echo "✅ Containers stopped!"

logs:
	docker-compose logs -f

shell:
	docker exec -it dockerlab-challenge bash

shell-root:
	docker exec -it -u root dockerlab-challenge bash

restart: down up

clean:
	docker-compose down -v
	docker rmi dockerlab-vulnerability-lab:latest 2>/dev/null || true
	@echo "✅ Cleanup complete!"

test:
	@echo "🧪 Testing web server..."
	curl -s http://localhost:5000/info | head -20
	@echo ""
	@echo "🔐 Testing SSH connection..."
	ssh -p 2222 -o StrictHostKeyChecking=no hacker@localhost "whoami" 2>/dev/null || echo "SSH not ready yet"

status:
	docker-compose ps

rebuild: clean build up
	@echo "✅ Rebuild complete!"

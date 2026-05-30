# 🐳 Docker-Based Vulnerability Lab

## 📋 Lab Tavsifi

Bu Docker-based lab quyidagi security concepts-ni o'rganish uchun mo'ljallangan:

### 🎯 Lab Bosqichlari:

1. **Web Sayt Topiladi** (`localhost:5000`)
   - Simple Flask web application
   - `/ping` endpoint: Command injection vulnerability
   - `/info` endpoint: System enumeration
   - `/flag` endpoint: User flag

2. **Command Injection Aniqlanadi**
   - `/ping` endpoint'da `shell=True` ishlatilgan
   - Input: `127.0.0.1; cat /var/www/html/user.txt`
   - Flag: `FLAG{web_vulnerability_found}`

3. **Tizim Enumeratsiya Qilinadi**
   - `/info` endpoint orqali OS info olish
   - SSH credentials bilan tizimga kirish
   - Foydalanuvchi: `hacker:hackerpass456`
   - Root: `root:rootpass123`

4. **user.txt Topiladi**
   - Location: `/var/www/html/user.txt`
   - Flag: `FLAG{web_vulnerability_found}`

5. **SSH Credential Topiladi**
   - SSH port: `2222`
   - Username: `hacker`
   - Password: `hackerpass456`

6. **SSH orqali Kiriladi**
   ```bash
   ssh -p 2222 hacker@localhost
   # Password: hackerpass456
   ```

7. **sudo -l Tekshiriladi**
   ```bash
   sudo -l
   # Output: (ALL) NOPASSWD: /usr/local/bin/getflag
   ```

8. **Privilege Escalation Qilinadi**
   ```bash
   /usr/local/bin/getflag
   # Yoki:
   sudo cat /root/root.txt
   ```

9. **root.txt Olinadi**
   - Location: `/root/root.txt`
   - Flag: `FLAG{root_privilege_escalation}`

---

## 🚀 Ishga Tushirish

### Talablar:
- Docker o'rnatilgan bo'lishi kerak
- Docker Compose o'rnatilgan bo'lishi kerak

### Boshlash:
```bash
# Repository klonlash
git clone https://github.com/YusufxonovAbdusamat/dockerlab.git
cd dockerlab

# Container ishga tushirish
docker-compose up -d

# Logs ko'rish
docker-compose logs -f

# Container ichiga kirish (shell)
docker exec -it dockerlab-challenge bash
```

### Containerdan chiqish:
```bash
# Containerlarni to'xtatish
docker-compose down

# Barcha container va images'ni o'chirish
docker-compose down -v
```

---

## 📊 Lab Challenges

### Challenge 1: Web Vulnerability
- **Maqsad**: Web saytda command injection topish va foydalanuvchi flagi olish
- **URL**: `http://localhost:5000/ping`
- **Payload**: `127.0.0.1; cat /var/www/html/user.txt`
- **Flag**: `FLAG{web_vulnerability_found}`

### Challenge 2: SSH Access
- **Maqsad**: SSH credential topish va tizimga kirish
- **Command**: `ssh -p 2222 hacker@localhost`
- **Credentials**: `hacker:hackerpass456`

### Challenge 3: Privilege Escalation
- **Maqsad**: Root access olish
- **Command**: `sudo -l` yoki `/usr/local/bin/getflag`
- **Flag**: `FLAG{root_privilege_escalation}`

---

## 📚 Learning Points

✅ **Command Injection**
- Shell commands'da user input'ni sanitize qilish
- `shell=True` dan saqlaning
- Input validation muhim

✅ **System Enumeration**
- Tizim haqida ma'lumot to'plash
- Information disclosure xavfi
- Credential discovery

✅ **SSH Security**
- Private key management
- SSH configuration hardening
- Weak credentials

✅ **Privilege Escalation**
- SUID binaries
- Sudo misconfiguration
- Weak file permissions

---

## 🔗 Useful Commands

```bash
# Container'ni list qilish
docker-compose ps

# Container'ni restart qilish
docker-compose restart

# Container'ning logs'ini ko'rish
docker-compose logs -f dockerlab-challenge

# Container ichida command'ni bajarish
docker exec dockerlab-challenge whoami

# Container'dan file copy qilish
docker cp dockerlab-challenge:/root/root.txt .
```

---

## ⚠️ DISCLAIMER

Bu lab **faqat ta'lim maqsadida** mo'ljallangan. Unauthorized access qilingan sistemalarga hujum qilish **qonunsiz**!

---

## 📝 License

MIT License

---

## 👨‍💻 Author

Yusufxonov Abdusamat

---

## 🤝 Contributing

Qiyinchilik topilsa yoki taklif bo'lsa, pull request jo'nating!

FROM ubuntu:20.04

RUN apt-get update && apt-get install -y \
    wget \
    curl \
    net-tools \
    vim \
    openssh-server \
    openssh-client \
    sudo \
    python3 \
    python3-pip \
    && rm -rf /var/lib/apt/lists/*

# Web server o'rnatish
RUN apt-get update && apt-get install -y apache2

# Python Flask o'rnatish
RUN pip3 install flask

# SSH serverini sozlash
RUN mkdir -p /run/sshd
RUN echo 'PermitRootLogin yes' >> /etc/ssh/sshd_config
RUN echo 'PubkeyAuthentication yes' >> /etc/ssh/sshd_config

# Foydalanuvchi yaratish
RUN useradd -m -s /bin/bash hacker && echo 'hacker:hackerpass456' | chpasswd
RUN echo 'root:rootpass123' | chpasswd
RUN echo 'hacker ALL=(ALL) NOPASSWD: /usr/local/bin/getflag' >> /etc/sudoers
RUN echo 'hacker ALL=(ALL) NOPASSWD: /usr/bin/cat' >> /etc/sudoers

# App direktoryasini yaratish
RUN mkdir -p /var/www/html/app
COPY app.py /var/www/html/app/
RUN chmod +x /var/www/html/app/app.py

# Flag fayllarini yaratish
RUN echo 'FLAG{web_vulnerability_found}' > /var/www/html/user.txt
RUN echo 'FLAG{root_privilege_escalation}' > /root/root.txt
RUN chmod 644 /var/www/html/user.txt
RUN chmod 600 /root/root.txt

# Zaif binary uchun SUID
RUN echo '#!/bin/bash\ncat /root/root.txt' > /usr/local/bin/getflag
RUN chmod 4755 /usr/local/bin/getflag

# Startup script
RUN echo '#!/bin/bash\nservice ssh start\ncd /var/www/html/app && python3 app.py' > /start.sh
RUN chmod +x /start.sh

EXPOSE 22 5000

CMD ["/start.sh"]
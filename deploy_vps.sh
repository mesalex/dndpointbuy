#!/usr/bin/env bash
set -euo pipefail

# Usage: ./deploy_vps.sh root@YOUR_VPS_IP /var/www/dndpointbuy.com
TARGET_HOST="${1:-}"
REMOTE_DIR="${2:-/var/www/dndpointbuy.com}"
LOCAL_SITE="/home/zayn/agentzone/hermachy/dndpointbuy/site/"

if [[ -z "$TARGET_HOST" ]]; then
  echo "Usage: $0 <user@vps_ip> [remote_dir]"
  exit 1
fi

echo "[1/3] Syncing static site to $TARGET_HOST:$REMOTE_DIR ..."
ssh "$TARGET_HOST" "mkdir -p $REMOTE_DIR"
rsync -avz --delete "$LOCAL_SITE" "$TARGET_HOST:$REMOTE_DIR/"

echo "[2/3] Installing Nginx virtual host for dndpointbuy.com ..."
ssh "$TARGET_HOST" "cat > /etc/nginx/sites-available/dndpointbuy.com <<'EOF'
server {
    listen 80;
    listen [::]:80;
    server_name dndpointbuy.com www.dndpointbuy.com;

    root $REMOTE_DIR;
    index index.html;

    gzip on;
    gzip_types text/plain text/css application/javascript application/xml text/xml;

    location /assets/ {
        expires 30d;
        add_header Cache-Control \"public, immutable\";
    }

    location / {
        try_files \$uri \$uri/ =404;
    }
}
EOF
ln -sf /etc/nginx/sites-available/dndpointbuy.com /etc/nginx/sites-enabled/dndpointbuy.com
nginx -t && systemctl reload nginx"

echo "[3/3] Done! Now point Cloudflare DNS A records for dndpointbuy.com & www to your VPS IP."

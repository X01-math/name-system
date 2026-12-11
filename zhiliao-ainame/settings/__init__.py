import os
from datetime import timedelta

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass


DB_URI = os.environ.get(
    "DB_URI",
    "mysql+aiomysql://root:root@127.0.0.1:3306/zhiliao_ainame?charset=utf8mb4",
)


# 邮箱相关配置（授权码等敏感信息通过环境变量或 .env 文件注入）
MAIL_USERNAME = os.environ.get("MAIL_USERNAME", "3622739389@qq.com")
MAIL_PASSWORD = os.environ.get("MAIL_PASSWORD", "")
MAIL_FROM = os.environ.get("MAIL_FROM", MAIL_USERNAME)
MAIL_PORT = int(os.environ.get("MAIL_PORT", "587"))
MAIL_SERVER = os.environ.get("MAIL_SERVER", "smtp.qq.com")
MAIL_FROM_NAME = os.environ.get("MAIL_FROM_NAME", "知了课堂")
MAIL_STARTTLS = os.environ.get("MAIL_STARTTLS", "True") == "True"
MAIL_SSL_TLS = os.environ.get("MAIL_SSL_TLS", "False") == "True"


JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "please-change-me")
JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=15)
JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=30)

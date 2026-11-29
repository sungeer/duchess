from dotenv import load_dotenv

env_file = '/srv/envs/duchess.env'
load_dotenv(env_file)

bind = '0.0.0.0:8848'
chdir = '/srv/duchess'
pidfile = '/srv/run/duchess.pid'

preload_app = False  # 严禁修改

workers = 2
worker_class = 'gthread'  # 启用多线程
threads = 4

worker_connections = 128

max_requests = 100000  # 10 万
max_requests_jitter = 10000  # 10% 抖动

errorlog = '/srv/logs/gunicorn.log'

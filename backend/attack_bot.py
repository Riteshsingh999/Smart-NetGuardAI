import socket
import time

print("💀 Auto-Attack Bot Started...")
try:

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(('localhost', 22))
    
    
    prompt = s.recv(1024).decode('utf-8', errors='ignore')
    print(f"📡 Honeypot asked: {prompt}")
    

    time.sleep(1)
    s.sendall(b"Prajakta123\n")
    print("🔓 Fake Password 'Prajakta123' sent!")
    

    reaction = s.recv(1024).decode('utf-8', errors='ignore')
    print(f"🛑 Honeypot reaction: {reaction}")
    
    s.close()
    print("✅ Connection successfully cut by Honeypot. Check Telegram!")
except Exception as e:
    print(f"❌ Error: {e}")

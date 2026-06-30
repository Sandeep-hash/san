import socket
server= socket.gethostbyname("google.com")
for port in range(1,1001):
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.settimeout(0.1 )
    conect= s.connect_ex((server,port))
    
    if conect==0:
     print(f"connected to port: {port}")
    else: 
       print(f"not connected to port {port}")
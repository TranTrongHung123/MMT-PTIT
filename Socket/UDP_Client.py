from socket import *
serverName = 'localhost'
# serverName = '192.168.1.2'
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_DGRAM)
message = input('Nhập chuỗi in thường: ')
clientSocket.sendto(message.encode(), (serverName, serverPort))
modifiedMessage, serverAddress = clientSocket.recvfrom(2048)
print(modifiedMessage.decode())
clientSocket.close()
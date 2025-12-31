from socket import *
serverName = 'localhost'
# serverName = '192.168.1.2'
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName,serverPort))
sentence = input('Nhập chuỗi in thường: ')
clientSocket.send(sentence.encode())
modifiedSentence = clientSocket.recv(1024)
print('Phản hồi từ server: ', modifiedSentence.decode())
clientSocket.close()
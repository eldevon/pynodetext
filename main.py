import subprocess

# message to send
message = input("Type a message to send to Node.js: ")

# start the Node.js script and send input
process = subprocess.Popen(["node", "hello.js"], stdin=subprocess.PIPE)
process.communicate(input=message.encode())


#subprocess.run(["node", "hello.js"])
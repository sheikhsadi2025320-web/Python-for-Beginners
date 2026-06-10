#Domain to IP
import socket
import pyfiglet
from termcolor import colored

banner = colored(pyfiglet.figlet_format("Domain To IP"), color="yellow")
print(banner)
Domain_name = input("Enter the domain name: ")

ip = socket.gethostbyname(Domain_name)
print("The IP address of", Domain_name, "is", ip)
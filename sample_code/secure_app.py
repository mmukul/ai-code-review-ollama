import subprocess

user_input = input("Enter username: ")

subprocess.run(["echo", user_input], check=True)

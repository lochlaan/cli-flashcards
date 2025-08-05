import random
import os
from time import sleep

# ----FLASHCARD-DICTIONARY----
# KEY="PROTOCOL ABBREVIATION" : [[INTs], "DESC. OF PROTOCOL"]
question_bank = {
    "SSH":[[22], "Secure Shell, A crytographic network protocol for operating network services securely over an unsecured network."],
    "DNS":[[53], "Domain Name System, Translates human-readable domain names into machine-readable IP addresses."],
    "SFTP":[[22], "Secure File Transfer Protocol, Provides secure file access, file transfer, and management over a reliable data stream usually using SSH."],
    "FTP":[[20,21], "File Transfer Protocol, Transfers files between a client and a server on a computer network. Lacks built-in security features."],
    "TFTP":[[69], "Trivial File Transfer Protocol, lightweight protocol built on top of UDP for basic file transfers."],
    "TELNET":[[23], "Telnet, is a client/server application protocol that allows remote access to virtual terminals via local area networks or the internet."],
    "DHCP" : [[67,68], "Dynamic Host Configuration Protocol, a network management protocol that automatically assigns IP addresses and other network configuration parameters."],
    "HTTP" : [[80], "Hyper-text Transfer Protocol, A client/server application layer protocol that enables the exchange of information between web browsers and web servers"],
    "HTTPS" : [[443], "Hyper-text Transfer Protocol Secure, A secure version of HTTP, the protocol used for web browsers and web servers."],
    "HTTPS(TLS)" : [[443], "Hyper-text Transfer Protocol Secure using TLS, transport level security to encrypt data between a web browser and web server."],
    "SNMP" : [[161,162], "Simple Network Management Protocol, A widely used application layer protocol for managing and monitoring network devices."],
    "RDP" : [[3389],"Remote Desktop Protocol, Developed by Microsoft that allows users to remotely access and control a computer or server over a network connection."],
    "NTP" : [[123],"Network Time Protocol, Used to synchronize the clocks of computer systems over a network."],
    "SIP" : [[5060,5061],"Session Iniitial Protocol, Used for establishing, managing, and terminating multimedia communications sessions, such as Voice or video calls over IP."],
    "SMB" : [[445],"Server Message Block, File Sharing protocol that allows computers to share files, printers, and other resources."],
    "SMTP" : [[25],"Simple Mail Transfer Protocol, a standard communication protocol used for sending email over the internet."],
    "SMTP(TLS)" : [[587],"Simple Mail Transfer Protocol w/ TLS, enables encrypted email communication between servers."],
    "POP/POP3" : [[110], "Post Office Protocol v. 3, an older email protocol that downloads emails from a server to a client and removes them from the server."],
    "POP3(TLS)" : [[995], "Post Office Protocol v. 3 w/ TLS, enhanced version of POP3 with security by encrypting communication between the email client and server using TLS or SSL."],
    "IMAP" : [[143],"Internet Message Access Protocol, standard protocol used by email clients to retrieve email messages from the server over TCP/IP connection."],
    "IMAP(SSL)" : [[993], "Also called IMAPS, is a combination of Internet Message Access Protocol and SSL/TLS."],
    "LDAP" : [[389], "Lightweight Directory Access Protocol, used to access and maintain directory information services over an IP network."],
    "LDAPS" : [[636], "LDAP over SSL, a secure way to use LDAP, encrypts information between the client/server."],
    "Syslog" : [[514], "Syslog, used for logging system events and messages from various devices and applications, but primarily on Unix systems."],
    "SQL Server" : [[1433], "Default communication port between a SQL server and its applications."],
    "SQLnet" : [[1521], "SQLnet or Net8, Oracle's networking software that enables communication between client and Oracle databases. Relies on Oracle's TNS."],
    "MySQL" : [[3306], "Default port for MySQL used by the MySQL client"]
        }

# Formatting Constants
BOLD = "\033[1m"
RESET = "\033[0m"

# ---CLEAR-TERMINAL---
def clear():
    os.system("clear")
    return None

# ---DRAW-FINAL-SCORE---
def draw_scoreboard(score_list, total_questions):
    print(f"| {BOLD}SCORE:{RESET} {score_list[0]/total_questions * 100}%")
    print(f"| Total Missed Questions: {score_list[1]}")

# ---PRINT-FLASHCARD---
def draw_card(text, key, deck_length, score):
    max_width = len(text)
    border = "=" * (max_width + 2)
    print(f"|{border}|")
    print(f"| {BOLD}Score:{RESET} {score[0]}/{deck_length} {" " * (max_width - 11)}|")
    print(f"|{" " * (max_width + 2)}|")
    print(f"| Enter the port number used by: {BOLD}{key.ljust(max_width-31)}{RESET} |")
    print(f"| {text.ljust(max_width)} |")
    print(f"|{border}|")

# ---CHECK-ANSWER---
def check_answer(key, user_response):
    try:
        correct_ports = set(question_bank[key][0])
        user_ports = set(int(p.strip()) for p in user_response.split(","))
        return user_ports.issubset(correct_ports)
    except ValueError:
        return False

# ----MAIN----
def main():
    # Clear Terminal Func
    clear()
    score = [0,0]

    # --Question->List->Shuffle--
    keys = list(question_bank.keys())
    random.shuffle(keys)

    deck_length = len(keys)

    # ---Gameplay-Loop---
    for key in keys:
        # --Print-Flashcard--
        draw_card(question_bank[key][1], key, deck_length, score)

        # --Get-Input-Clear--
        user_input = input(f"[q to exit] {BOLD}Enter Port #(s):{RESET} ").upper()
        clear()

        if (user_input == "Q"):
            break;
        if (check_answer(key, user_input)):
            score[0] += 1
        else:
            print(f"X-Incorrect {question_bank[key][0]} was the correct answer")
            score[1] += 1
            sleep(1)
            clear()
    draw_scoreboard(score, deck_length) 

if (__name__=="__main__"):
    main()

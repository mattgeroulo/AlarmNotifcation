import smtplib

def main():
    with open("./password.txt","r",encoding="utf-8") as f:
        password = f.read().strip()
    
    from_addr = "mattgeroulo@gmail.com"
    to_addrs = "mattgeroulo@yahoo.com"#input("To: ").strip().split()
    print("Enter message, end with ^Z on Windows: ")
    lines= [f"From: {from_addr}" , f"To: {','.join(to_addrs)}",""]
    while True:
        try:
            line=input()
        except EOFError:
            break
        else:
            lines.append(line)
    msg = "\r\n".join(lines)
    print("Message length is ",len(msg))
    server=smtplib.SMTP_SSL("smtp.gmail.com",465)
    server.set_debuglevel(1)
    server.login("mattgeroulo@gmail.com",password)
    
    server.sendmail(from_addr,to_addrs,msg)
    server.quit()

if __name__ == "__main__":
    main()
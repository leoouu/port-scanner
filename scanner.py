import socket 
import sys    

print("-" * 50)
print("             Port Scanner          ")
print("-" * 50)

# 1. Pedir o endereço IP
try:
    target_ip = input("Digite o IP ou hostname para escanear(ex: 127.0.0.1 ou google.com): ")
except KeyboardInterrupt:
    print("\nScan cancelado pelo usuário.")
    sys.exit() 

#2. Range de portas 
try:
    start_port_str = input("Digite a porta inicial (ex: 1): ")
    end_port_str = input("Digite a porta final (ex: 100): ")
    
    start_port = int(start_port_str)
    end_port = int(end_port_str)

    if start_port <= 0 or end_port <= 0 or start_port > end_port:
        print("Erro: O range de portas deve ser positivo e a porta inicial deve ser menor ou igual à final.")
        sys.exit()

except ValueError:
    print("Erro: Por favor, digite números válidos para as portas.")
    sys.exit()
except KeyboardInterrupt:
    print("\nScan cancelado pelo usuário.")
    sys.exit()

print(f"\nEscaneando o alvo: {target_ip} no range de portas de {start_port} a {end_port}...")

# 3. Lógica do Scanner 
for port in range(start_port, end_port + 1): 
    try:

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5) 

        result = s.connect_ex((target_ip, port))
        
        if result == 0:
            print(f"Porta {port} está aberta!")

        s.close() 

    except socket.gaierror: 
        print(f"Hostname '{target_ip}' não pôde ser resolvido. Verifique o endereço e tente novamente.")
        sys.exit()
    except socket.error: 
        print(f"Não foi possível conectar ao IP/hostname '{target_ip}'.")
        sys.exit()
    except KeyboardInterrupt: 
        print("\nScan cancelado pelo usuário.")
        sys.exit()

print("\nScan concluído!")
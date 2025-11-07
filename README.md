# 🔍 Port Scanner

Um scanner de portas simples desenvolvido em Python para identificar portas abertas em um determinado host.

## 📋 Descrição

Este é um scanner de portas TCP que permite verificar quais portas estão abertas em um endereço IP ou hostname específico. A ferramenta é útil para administradores de rede, profissionais de segurança e entusiastas que desejam realizar testes básicos de conectividade.

## ✨ Funcionalidades

- 🎯 Escanear portas TCP em qualquer IP ou hostname
- 📊 Definir range personalizado de portas (início e fim)
- ⚡ Timeout configurável para otimizar o tempo de varredura
- 🛡️ Tratamento de erros robusto
- 🚫 Suporte para cancelamento via `Ctrl+C`
- 📝 Interface amigável com feedback em tempo real

## 🔧 Requisitos

- Python 3.x
- Biblioteca `socket` (já incluída no Python padrão)
- Biblioteca `sys` (já incluída no Python padrão)

## 🚀 Como Usar

### Execução Básica

Execute o script usando Python:

```bash
python scanner.py
```

### Fluxo de Uso

1. **Digite o IP ou hostname**: 
   - Exemplo: `127.0.0.1` ou `google.com`

2. **Defina a porta inicial**:
   - Exemplo: `1`

3. **Defina a porta final**:
   - Exemplo: `1000`

4. O scanner começará a verificar todas as portas no range especificado.

### Exemplo de Uso

```
--------------------------------------------------
             Port Scanner          
--------------------------------------------------
Digite o IP ou hostname para escanear(ex: 127.0.0.1 ou google.com): 192.168.1.1
Digite a porta inicial (ex: 1): 1
Digite a porta final (ex: 100): 100

Escaneando o alvo: 192.168.1.1 no range de portas de 1 a 100...
Porta 22 está aberta!
Porta 80 está aberta!
Porta 443 está aberta!

Scan concluído!
```

## ⚙️ Configurações

O scanner possui as seguintes configurações padrão:

- **Timeout de conexão**: 0.5 segundos (ajustável no código, linha `s.settimeout(0.5)`)
- **Tipo de socket**: TCP (AF_INET, SOCK_STREAM)

Para alterar o timeout e tornar o scan mais rápido ou mais preciso, modifique o valor em:
```python
s.settimeout(0.5)  # Altere o valor conforme necessário
```
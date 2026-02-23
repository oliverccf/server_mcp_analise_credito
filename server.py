from fastmcp import FastMCP

# 1. Instanciamos o servidor MCP (Pode ser integrado ao Google ADK futuramente)
mcp = FastMCP("BancoAutonomo")

# Ferramenta para consulta de Saldo
@mcp.tool()
def get_balance(account_id: str) -> str:
    """Retorna o saldo atual do cliente de forma segura."""
    # Simulação de integração com Legado
    db = {"1010": 1500.0, "2020": 45000.0}
    balance = db.get(account_id, 0.0)
    return f"O saldo da conta {account_id} é R$ {balance:,.2f}"

# Ferramenta para Analisar Crédito (Simulando uma regra de negócio)
@mcp.tool()
def analyze_credit(account_id: str, requested_amount: float) -> str:
    """Analisa se o cliente pode receber um empréstimo baseado no saldo."""
    # Lógica de negócio que o Backoffice poderia definir dinamicamente
    db = {"1010": 1500.0, "2020": 45000.0}
    current_balance = db.get(account_id, 0.0)
    
    if requested_amount <= current_balance * 2:
        return "Crédito PRÉ-APROVADO. Prossiga para assinatura do Mandato AP2."
    else:
        return "Crédito REPROVADO. Valor solicitado excede o limite de risco."

if __name__ == "__main__":
    # Para rodar em servidores separados, usamos transporte SSE (HTTP)
    # O Agente se conectará em http://localhost:8000/sse
    print("Servidor MCP da Agência Bancária iniciado na porta 8000...")
    mcp.run(transport="sse", host="0.0.0.0", port=8000)

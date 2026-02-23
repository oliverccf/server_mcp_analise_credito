# Exemplo de como o Google ADK (Agent Development Kit) 
# orquestraria o servidor MCP que acabamos de criar.

"""
O Google ADK facilita a criação de 'Agent-to-Agent' (A2A).
Neste exemplo, o ADK define o agente 'Gerente' que 'enxerga' as ferramentas do MCP.
"""

import os
import asyncio
from dotenv import load_dotenv
from mcp import ClientSession
from mcp.client.sse import sse_client

# Carrega as configurações do arquivo .env
load_dotenv()
MCP_URL = os.getenv("MCP_SERVER_URL", "http://localhost:8000/sse")

async def run_agent_call():
    """
    Simula um Agente (como o Google ADK faria internamente) 
    conectando-se ao servidor MCP distribuído e executando uma tarefa.
    """
    print(f"--- Orquestrador Bancário (Client) ---")
    print(f"Conectando ao gateway: {MCP_URL}")

    try:
        # 1. Estabelece a conexão com o transporte SSE (HTTP)
        async with sse_client(MCP_URL) as streams:
            async with ClientSession(streams[0], streams[1]) as session:
                # 2. Inicializa o protocolo
                await session.initialize()
                
                print("\n[Passo 1] Identificando intenção do cliente...")
                print("Intenção: 'Quero saber quanto tenho na conta 2020'")
                
                # 3. Chama a ferramenta de saldo através do protocolo MCP
                print("[Passo 2] Consultando sistema legado via MCP...")
                result = await session.call_tool("get_balance", arguments={"account_id": "2020"})
                
                # 4. Processa e exibe o resultado vindo do servidor
                for content in result.content:
                    print(f"\nRESPOSTA FINAL DO AGENTE: {content.text}")

    except Exception as e:
        print(f"Erro ao conectar ou chamar ferramenta: {e}")
        print("Certifique-se de que o server.py está rodando em outro terminal.")

if __name__ == "__main__":
    asyncio.run(run_agent_call())

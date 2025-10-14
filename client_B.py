# client_B.py
import requests
from vector_clock import VectorClock

# --- Client State ---
CLIENT_NODE_ID = "ClientB"
# Set to local testing URL initially. CHANGE THIS TO RAILWAY URL LATER!
API_URL = "http://127.0.0.1:8080" 
client_vc = VectorClock(CLIENT_NODE_ID)
# ... [rest of the call_endpoint function is the same as client_A.py] ...

def call_endpoint(endpoint, x, y):
    """Handles RPC call with Vector Clock propagation."""
    global client_vc
    
    # 1. Before sending: Increment local clock component and attach it
    client_vc.increment()
    print(f"\n[{CLIENT_NODE_ID}] VC BEFORE sending {endpoint}({x}, {y}): {client_vc}")

    url = f"{API_URL}/{endpoint}"
    payload = {
        "x": x,
        "y": y,
        "vector_clock": client_vc.clock # Attach the current clock
    }

    try:
        response = requests.post(url, json=payload, timeout=10) 
        
        if response.status_code == 200:
            response_data = response.json()
            server_vc_dict = response_data.get('vector_clock')
            
            # 2. After receiving: Merge client's clock with server's clock
            client_vc.update(server_vc_dict)
            
            print(f"[{CLIENT_NODE_ID}] Response: {endpoint}({x},{y}) = {response_data.get('result')}")
            print(f"[{CLIENT_NODE_ID}] VC AFTER receiving response: {client_vc}")
            
            return client_vc.clock
            
        else:
            print(f"[{CLIENT_NODE_ID}] Error calling {endpoint}: Status {response.status_code}")
    
    except requests.exceptions.RequestException as e:
        print(f"[{CLIENT_NODE_ID}] Request failed (Server not running or connection error): {e}")
    
    return client_vc.clock

if __name__ == "__main__":
    print("-" * 50)
    print(f"Starting Client {CLIENT_NODE_ID}...")
    
    # Run two events sequentially for demonstration
    call_endpoint('add', 20, 10) 
    call_endpoint('multiply', 5, 5)
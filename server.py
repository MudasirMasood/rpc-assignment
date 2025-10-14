# server.py
from flask import Flask, request, jsonify
from vector_clock import VectorClock

# --- Server State ---
app = Flask(__name__)
SERVER_NODE_ID = "S"
server_vc = VectorClock(SERVER_NODE_ID)

@app.route('/add', methods=['POST'])
@app.route('/multiply', methods=['POST'])
def handle_rpc_call():
    global server_vc
    data = request.json
    
    x = data.get('x')
    y = data.get('y')
    client_vc_dict = data.get('vector_clock')
    endpoint = request.path[1:]

    # 1. Before executing the event: Merge server's clock with client's clock
    print(f"\n[SERVER] VC BEFORE processing {endpoint}: {server_vc}")
    server_vc.update(client_vc_dict)
    
    # 2. Server Event: Increment server's local clock component
    server_vc.increment() 

    # Execute the RPC logic
    if endpoint == 'add':
        result = x + y
    elif endpoint == 'multiply':
        result = x * y
    else:
        result = f"Error: Unknown endpoint {endpoint}"

    print(f"[SERVER] Executed {endpoint}({x}, {y}). Result: {result}")
    print(f"[SERVER] VC AFTER processing: {server_vc}")
    
    # Return the result along with the updated server clock
    return jsonify({
        "result": result,
        "vector_clock": server_vc.clock
    })
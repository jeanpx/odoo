import requests

ODOO_URL = "http://localhost:8069"
DB = "mi_db"
USER = "admin@local.test"  # tu email admin
PASSWORD = "o.peracion"

def jsonrpc(url, method, params):
    payload = {"jsonrpc": "2.0", "method": "call", "params": params, "id": 1}
    r = requests.post(url, json=payload, timeout=30)
    r.raise_for_status()
    resp = r.json()
    if "error" in resp:
        raise Exception(resp["error"])
    return resp["result"]

# 1) Autenticar: obtener uid
uid = jsonrpc(
    f"{ODOO_URL}/jsonrpc",
    "call",
    {
        "service": "common",
        "method": "authenticate",
        "args": [DB, USER, PASSWORD, {}],
    },
)
print("uid:", uid)

# 2) Llamar a un método del modelo (leer 5 partners)
partners = jsonrpc(
    f"{ODOO_URL}/jsonrpc",
    "call",
    {
        "service": "object",
        "method": "execute_kw",
        "args": [
            DB, uid, PASSWORD,
            "res.partner", "search_read",
            [[["is_company", "=", True]]],  # domain
            {"fields": ["name", "email"], "limit": 5},
        ],
    },
)
print("partners:", partners)

# 3) Crear un registro en tu modelo mi.modulo.item
new_id = jsonrpc(
    f"{ODOO_URL}/jsonrpc",
    "call",
    {
        "service": "object",
        "method": "execute_kw",
        "args": [
            DB, uid, PASSWORD,
            "mi.modulo.item", "create",
            [{"name": "API Item", "description": "Creado vía JSON-RPC"}],
        ],
    },
)
print("created id:", new_id)
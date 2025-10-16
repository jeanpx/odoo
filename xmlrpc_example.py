import xmlrpc.client

ODOO_URL = "http://localhost:8069"
DB = "mi_db"
USER = "admin@local.test"  # tu email admin
PASSWORD = "o.peracion"

common = xmlrpc.client.ServerProxy(f"{ODOO_URL}/xmlrpc/2/common")
uid = common.authenticate(DB, USER, PASSWORD, {})
print("uid:", uid)

models = xmlrpc.client.ServerProxy(f"{ODOO_URL}/xmlrpc/2/object")

partners = models.execute_kw(
    DB, uid, PASSWORD,
    "res.partner", "search_read",
    [[["is_company", "=", True]]],
    {"fields": ["name", "email"], "limit": 5},
)
print("partners:", partners)

new_id = models.execute_kw(
    DB, uid, PASSWORD,
    "mi.modulo.item", "create",
    [{"name": "XMLRPC Item", "description": "Creado vía XML-RPC"}],
)
print("created id:", new_id)
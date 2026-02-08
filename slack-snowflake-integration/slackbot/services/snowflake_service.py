import snowflake.connector
from core.settings import SNOWFLAKE_CONFIG
def get_connection():
    cfg = SNOWFLAKE_CONFIG
    return snowflake.connector.connect(
        user=cfg["user"],
        password=cfg["password"],
        account=cfg["account"],
        warehouse=cfg["warehouse"],
        role=cfg["role"],
    )

def onboard_user(username, role, password):
    conn = get_connection()
    cur = conn.cursor()
    try:
        print(username, password, role )
        cur.execute(
            f'CREATE USER IF NOT EXISTS "{username.upper()}" '
            f"PASSWORD = '{password}' MUST_CHANGE_PASSWORD = TRUE"
        )
        cur.execute(
            f'GRANT ROLE "{role.upper()}" TO USER "{username.upper()}"'
        )
    finally:
        cur.close()
        conn.close()

def delete_user(username):
    conn = get_connection()
    cur = conn.cursor()
    try:
        print(username)
        cur.execute(
            f'DROP USER "{username.upper()}" '
            # f"PASSWORD = '{password}' MUST_CHANGE_PASSWORD = TRUE"
        )
        # cur.execute(
        #     f'GRANT ROLE "{role.upper()}" TO USER "{username.upper()}"'
        # )
    finally:
        cur.close()
        conn.close()

def reset_password(username, password):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            f'ALTER USER "{username.upper()}" '
            f"SET PASSWORD = '{password}' MUST_CHANGE_PASSWORD = TRUE"
        )
    finally:
        cur.close()
        conn.close()

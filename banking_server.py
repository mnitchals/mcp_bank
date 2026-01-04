from fastmcp import FastMCP
import psycopg2

mcp = FastMCP("BankService")
DB_PARAMS = "dbname=bank_service user=postgres password=password123 host=localhost"

@mcp.tool()
def get_balance(name: str) -> str:
    """Checks the current balance for a user."""
    with psycopg2.connect(DB_PARAMS) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT balance FROM accounts WHERE owner_name = %s", (name,))
            res = cur.fetchone()
            return f"{name}'s balance is ${res[0]:,.2f}" if res else "Account not found."

@mcp.tool()
def mortgage_calculator(principal: float, rate: float, years: int) -> str:
    """Calculates monthly mortgage using $M = P \frac{r(1+r)^n}{(1+r)^n-1}$."""
    r = (rate / 100) / 12
    n = years * 12
    m = (principal * r * (1 + r)**n) / ((1 + r)**n - 1)
    return f"Monthly payment: ${m:,.2f}"

@mcp.tool()
def adjust_funds(name: str, amount: float) -> str:
    """Withdraws (negative amount) or deposits (positive amount) funds."""
    with psycopg2.connect(DB_PARAMS) as conn:
        with conn.cursor() as cur:
            cur.execute("UPDATE accounts SET balance = balance + %s WHERE owner_name = %s RETURNING balance", (amount, name))
            new_bal = cur.fetchone()
            return f"Transaction successful. New balance: ${new_bal[0]:,.2f}"

@mcp.tool()
def apply_for_credit(name: str, amount: float) -> str:
    """Submits a credit card or loan application."""
    with psycopg2.connect(DB_PARAMS) as conn:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO credit_applications (owner_name, requested_amount) VALUES (%s, %s)", (name, amount))
    return f"Credit application for ${amount:,.2f} submitted for {name}."

if __name__ == "__main__":
    mcp.run()
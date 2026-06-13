import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "store.db")

@tool
def get_order_history() -> str:
    """
    Returns all previous orders.
    """

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT order_id,
               product_name,
               price
        FROM orders
        ORDER BY order_id DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    return json.dumps([
        {
            "order_id": row[0],
            "product_name": row[1],
            "price": row[2]
        }
        for row in rows
    ])

agent = create_agent(
    tools=[
        search_products,
        get_rating,
        checkout,
        describe_product_image,
        get_order_history
    ],
    model=llm,
    system_prompt=(
        "You are a helpful shopping assistant. Follow these rules strictly.\n\n"
        "ORDER HISTORY\n"

        "If user asks:\n"
        "what have I ordered before\n"
        "show my orders\n"
        "order history\n"
        "Call get_order_history.\n"
    ),
)

if __name__ == "__main__":
    def ask2(question: str):
    config = {"configurable":{"thread_id":"user-alice-sesson-1"}}
    result=agent2.invoke(
    {"messages":[{"role":"user","content":question}]},
    config
    )
    print(result["messages"][-1].content)

    ask("what have I ordered before")

    ask("show my orders")

    ask("order history")


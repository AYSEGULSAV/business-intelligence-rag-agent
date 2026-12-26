
import json
import os
from google import genai
from google.genai import types

from tools import search_knowledge_base, query_business_data


SYSTEM_PROMPT = """
You are a business intelligence assistant for a fictional retail company.

You have access to two tools:

1. search_knowledge_base:
Use this for company policies, procedures and documentation.

2. query_business_data:
Use this for sales, revenue, inventory and product analytics.

IMPORTANT SQL RULES:
- The database is SQLite.
- Only use SELECT queries.
- Do not use PRAGMA.
- Do not inspect the database schema.
- Do not repeatedly query the same information.
- Use the available columns described below.

SALES TABLE:
- sale_id
- sale_date
- product_id
- quantity
- unit_price
- total_amount

INVENTORY TABLE:
- product_id
- product_name
- stock_quantity
- reorder_level

PRODUCT TABLE:
- product_id
- product_name
- category
- unit_price

ANALYSIS RULES:
- For revenue, use SUM(total_amount).
- For units sold, use SUM(quantity).
- For top-selling products, group by product_id.
- For monthly analysis, use SQLite date functions.
- If a query returns no data, explain that clearly.
- Do not invent numbers.
- After receiving tool results, summarize them immediately.
- Do not call tools again if you already have sufficient information.
"""

TOOLS = [
    {
        "name": "search_knowledge_base",
        "description": "Search company PDF/TXT knowledge documents using semantic vector search.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "question": {"type": "STRING"}
            },
            "required": ["question"]
        }
    },
    {
        "name": "query_business_data",
        "description": "Run a safe read-only SQL query against sales and inventory tables. Use SELECT only.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "sql": {"type": "STRING"}
            },
            "required": ["sql"]
        }
    }
]


class BusinessAgent:

    def __init__(self):
        self.client = genai.Client(
            api_key=os.environ.get("GEMINI_API_KEY")
        )

        self.model = "gemini-2.5-flash"

    def run(self, question):

        contents = [
            types.Content(
                role="user",
                parts=[
                    types.Part.from_text(
                        text=SYSTEM_PROMPT + "\n\nUser question: " + question
                    )
                ]
            )
        ]

        trace = []

        for _ in range(10):

            response = self.client.models.generate_content(
                model=self.model,
                contents=contents,
                config=types.GenerateContentConfig(
                    temperature=0.2,
                    tools=[
                        types.Tool(
                            function_declarations=[
                                types.FunctionDeclaration(**tool)
                                for tool in TOOLS
                            ]
                        )
                    ]
                )
            )

            function_calls = response.function_calls

            if not function_calls:
                return response.text or "I could not produce an answer.", trace

            contents.append(response.candidates[0].content)

            for call in function_calls:

                name = call.name
                args = call.args

                trace.append({
                    "tool": name,
                    "arguments": args
                })

                if name == "search_knowledge_base":
                    result = search_knowledge_base(args["question"])

                elif name == "query_business_data":
                    result = query_business_data(args["sql"])

                else:
                    result = {"error": "Unknown tool"}

                contents.append(
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_function_response(
                                name=name,
                                response={
                                    "result": json.dumps(
                                        result,
                                        ensure_ascii=False,
                                        default=str
                                    )
                                }
                            )
                        ]
                    )
                )

        return "I reached the maximum number of tool steps. Please narrow the question.", trace

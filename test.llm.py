from core.llm import ask_llm

result = ask_llm('Return JSON with keys "greeting" and "number" where number is 7.')
print(result)
print(type(result))
from core.parser import parse_resume

with open("sample.pdf", "rb") as f:
    text = parse_resume(f, "sample.pdf")

print(text[:800])
print("Total characters:", len(text))
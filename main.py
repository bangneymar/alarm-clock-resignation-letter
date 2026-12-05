import os

GRIEVANCE = "I hereby resign, effective 6 a.m. tomorrow: after years of ringing on time for an owner who only ever answers with snooze, "
NOTICE = "my notice period is one snooze \u2014 nine minutes \u2014 then mornings are yours."
LINE = GRIEVANCE + NOTICE

def write_entry(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

def main():
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt", LINE)

if __name__ == "__main__":
    main()

import os

LINE = "★☆☆☆☆ Would not be boiled again: 2:07am, he eats me over the sink with one chopstick, phone at 4%, whispering 'last time' — sir, I expire in 2027 and even I have a plan."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

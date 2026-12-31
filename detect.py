fails = {}

for line in open("auth.log"):
    if "FAILED" in line:
        ip = line.split()[0]
        fails[ip] = fails.get(ip, 0) + 1
    elif "OK" in line:
        ip = line.split()[0]
        if fails.get(ip, 0) > 2:
            print("CRITICAL", ip, "OK after", fails[ip], "fails")

for ip, count in fails.items():
    if count > 2:
        print("ALERT", ip, count)
    else:
        print("OK", ip, count)
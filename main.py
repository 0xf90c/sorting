#!/usr/bin/env python3
import json
import argparse
from collections import defaultdict

def read_json_records(path):
    with open(path, "r", encoding="utf-8") as f:
        first = f.read(1)
        f.seek(0)
        if first == '[':
            return json.load(f)
        else:
            return [json.loads(line) for line in f if line.strip()]

def main():
    parser = argparse.ArgumentParser(description="Вывести уязвимости и их IP в текстовом виде")
    parser.add_argument("input", help="входной JSON файл (array или JSON Lines)")
    parser.add_argument("output", help="выходной txt файл")
    args = parser.parse_args()

    data = read_json_records(args.input)

    vulns = defaultdict(set)
    for item in data:
        vuln = str(item.get("vulnerability", "")).strip()
        ip = str(item.get("ip", "")).strip()
        if vuln and ip:
            vulns[vuln].add(ip)

    with open(args.output, "w", encoding="utf-8") as out:
        for vuln, ips in vulns.items():
            out.write(vuln + "\n")
            for ip in sorted(ips):
                out.write(ip + "\n")
            out.write("####\n")

if __name__ == "__main__":
    main()

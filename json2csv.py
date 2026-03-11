#!/usr/bin/env python3
"""json2csv - Convert JSON array to CSV. Zero deps."""
import sys,csv,json
def main():
    data=json.load(open(sys.argv[1]) if len(sys.argv)>1 else sys.stdin)
    if not data:sys.exit(0)
    w=csv.DictWriter(sys.stdout,fieldnames=list(data[0].keys()))
    w.writeheader();w.writerows(data)
if __name__=="__main__":main()

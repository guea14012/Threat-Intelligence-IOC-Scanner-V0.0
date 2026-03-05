#!/usr/bin/env python3

import argparse
import os
from core.file_scanner import scan_directory
from core.ioc_extractor import extract_iocs
from core.hash_checker import check_hash
from core.risk_engine import calculate_risk
from colorama import Fore, init
from core import scan_directory, extract_iocs, check_hash, calculate_risk
init(autoreset=True)

def main():
    parser = argparse.ArgumentParser(description="ARGUS - IOC Scanner")
    parser.add_argument("-p", "--path", required=True, help="Target directory")
    args = parser.parse_args()

    if not os.path.exists(args.path):
        print(Fore.RED + "Path not found!")
        return

    print("\n=== ARGUS IOC SCAN STARTED ===\n")

    files = scan_directory(args.path)

    for file in files:
        print(Fore.CYAN + f"\n[+] Scanning: {file}")

        iocs = extract_iocs(file)
        hash_flag = check_hash(file)
        risk = calculate_risk(iocs, hash_flag)

        print(" IOC:", iocs)
        print(" Hash Blacklisted:", hash_flag)
        print(Fore.YELLOW + f" Risk Score: {risk}/100")
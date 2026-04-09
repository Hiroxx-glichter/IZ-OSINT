#!/usr/bin/env python3
import os
import requests
import phonenumbers
from phonenumbers import geocoder, carrier, timezone

# --- UI COLORS ---
R, G, Y, B, W, C = '\033[1;31m', '\033[1;32m', '\033[1;33m', '\033[1;34m', '\033[1;37m', '\033[1;36m'

def banner():
    os.system('clear')
    print(f"""
{R}    ██╗███████╗     ██████╗ ███████╗██╗███╗   ██╗████████╗
    ██║╚══███╔╝    ██╔═══██╗██╔════╝██║████╗  ██║╚══██╔══╝
    ██║  ███╔╝     ██║   ██║███████╗██║██╔██╗ ██║   ██║   
    ██║ ███╔╝      ██║   ██║╚════██║██║██║╚██╗██║   ██║   
    ██║███████╗    ╚██████╔╝███████║██║██║ ╚████║   ██║   
    ╚═╝╚══════╝     ╚═════╝ ╚══════╝╚═╝╚═╝  ╚═══╝   ╚═╝   
                                                          
{W}    [ {G}DEEP INTELLIGENCE SUITE {W}]-------[ {R}BY: IZ4CXZ_BY {W}]
    """)

# --- OPTION 1: IP TRACKER ---
def ip_tracker():
    banner()
    print(f"{C}[ IP TRACKING MODE ]{W}\n")
    target = input(f"{Y}[?]{W} Enter Target IP: ")
    print(f"{G}[*]{W} Extracting deep network data...")
    try:
        # Usamos una query extendida para sacar TODO
        res = requests.get(f"http://ip-api.com/json/{target}?fields=66846719").json()
        if res['status'] == 'success':
            print(f"\n{B}--- GEOLOCATION ---{W}")
            print(f"📍 COUNTRY:  {res.get('country')} ({res.get('countryCode')})")
            print(f"📍 REGION:   {res.get('regionName')}")
            print(f"📍 CITY:     {res.get('city')} (ZIP: {res.get('zip')})")
            print(f"📍 COORDS:   Lat: {res.get('lat')} | Lon: {res.get('lon')}")
            print(f"📍 TIMEZONE: {res.get('timezone')}")
            
            print(f"\n{B}--- NETWORK INFRASTRUCTURE ---{W}")
            print(f"🌐 ISP:      {res.get('isp')}")
            print(f"🌐 ORG:      {res.get('org')}")
            print(f"🌐 AS:       {res.get('as')}")
            print(f"🛡️ REVERSE:  {res.get('reverse') if res.get('reverse') else 'N/A'}")
            
            print(f"\n{B}--- SECURITY CHECK ---{W}")
            print(f"📱 MOBILE:   {'Yes' if res.get('mobile') else 'No'}")
            print(f"🛡️ PROXY/VPN: {'Yes' if res.get('proxy') else 'No'}")
            print(f"☁️ HOSTING:  {'Yes' if res.get('hosting') else 'No'}")
        else: print(f"{R}[!] Error: {res.get('message')}")
    except: print(f"{R}[!] Connection failed.")

# --- OPTION 2: SHOW MY IP ---
def show_my_ip():
    banner()
    print(f"{C}[ LOCAL & PUBLIC IP INFO ]{W}\n")
    try:
        public = requests.get('https://api.ipify.org').text
        print(f"{G}[+]{W} Your Public IP: {B}{public}{W}")
        print(f"{G}[+]{W} Local Info: Use 'ifconfig' in terminal for LAN details.")
    except: print(f"{R}[!] Could not fetch public IP.")

# --- OPTION 3: PHONE LOOKUP ---
def phone_tracker():
    banner()
    print(f"{C}[ PHONE INTELLIGENCE MODE ]{W}\n")
    num = input(f"{Y}[?]{W} Enter Phone (+CountryCode): ")
    try:
        parsed = phonenumbers.parse(num)
        if phonenumbers.is_valid_number(parsed):
            # Extraemos data técnica
            region = geocoder.description_for_number(parsed, "en")
            carrier_name = carrier.name_for_number(parsed, "en")
            tz = timezone.time_zones_for_number(parsed)
            
            print(f"\n{B}--- PHONE DETAILS ---{W}")
            print(f"🌍 LOCATION: {region if region else 'Unknown'}")
            print(f"📶 CARRIER:  {carrier_name if carrier_name else 'No specific owner/Prepaid'}")
            print(f"⏰ TIMEZONE: {tz}")
            print(f"🔢 FORMAT:   {phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL)}")
            print(f"✅ STATUS:   Active/Valid")
        else: print(f"{R}[!] Number not registered or invalid.")
    except: print(f"{R}[!] Format error. Remember + sign.")

# --- OPTION 4: DNS LOOKUP ---
def dns_lookup():
    banner()
    print(f"{C}[ DNS & DOMAIN RECON ]{W}\n")
    domain = input(f"{Y}[?]{W} Enter Domain (e.g. google.com): ")
    try:
        # Usamos Cloudflare DNS API para info rápida
        res = requests.get(f"https://dns.google/resolve?name={domain}").json()
        print(f"\n{B}--- DNS RECORDS ---{W}")
        if 'Answer' in res:
            for record in res['Answer']:
                print(f"{G}[TYPE {record['type']}]{W} Data: {record['data']}")
        else: print(f"{R}[!] No records found for this domain.")
    except: print(f"{R}[!] DNS Query failed.")

# --- OPTION 5: USERNAME SCANNER ---
def username_tracker():
    banner()
    print(f"{C}[ GLOBAL USERNAME SCANNER ]{W}\n")
    user = input(f"{Y}[?]{W} Enter Target Username: ")
    sites = {
        "Instagram": "https://www.instagram.com/{}",
        "GitHub": "https://github.com/{}",
        "Twitter": "https://twitter.com/{}",
        "TikTok": "https://www.tiktok.com/@{}",
        "Reddit": "https://www.reddit.com/user/{}",
        "YouTube": "https://www.youtube.com/@{}",
        "Steam": "https://steamcommunity.com/id/{}",
        "Pinterest": "https://www.pinterest.com/{}"
    }
    print(f"\n{G}[*]{W} Searching in top platforms...")
    for site, url in sites.items():
        try:
            r = requests.get(url.format(user), timeout=5, headers={'User-Agent': 'Mozilla/5.0'})
            if r.status_code == 200: print(f"{G}[FOUND]{W} {site}: {url.format(user)}")
            else: print(f"{R}[-]{W} {site}")
        except: pass

# --- MAIN ENGINE ---
def main():
    while True:
        banner()
        print(f"{B}[1]{W} IP Tracker (Deep Scan)")
        print(f"{B}[2]{W} Show My IP")
        print(f"{B}[3]{W} Phone Lookup (Carrier/Region)")
        print(f"{B}[4]{W} DNS Lookup")
        print(f"{B}[5]{W} Username Scanner")
        print(f"{B}[0]{W} Exit")
        
        choice = input(f"\n{G}IZ-OSINT > {W}")
        if choice == '1': ip_tracker()
        elif choice == '2': show_my_ip()
        elif choice == '3': phone_tracker()
        elif choice == '4': dns_lookup()
        elif choice == '5': username_tracker()
        elif choice == '0': break
        input(f"\n{Y}Press Enter to return to main menu...{W}")

if __name__ == "__main__":
    main()

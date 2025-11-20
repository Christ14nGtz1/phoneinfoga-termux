import phonenumbers
import requests
from phonenumbers import geocoder, carrier
from rich import print

print("[bold cyan]=== PhoneInfoga Termux Edition ===[/bold cyan]")

number = input("[yellow]Número a analizar (con +52): [/yellow] ")

try:
    parsed = phonenumbers.parse(number)
except:
    print("[red]Número inválido[/red]")
    exit()

print("\n[green]✓ Formato internacional:[/green]", phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL))

region = geocoder.description_for_number(parsed, "es")
print("[green]✓ Región:[/green]", region)

car = carrier.name_for_number(parsed, "es")
print("[green]✓ Compañía:[/green]", car)

valid = phonenumbers.is_valid_number(parsed)
print("[green]✓ Número válido:[/green]", valid)

print("\n[bold cyan]Buscando datos públicos...[/bold cyan]")

query = number.replace("+", "")

try:
    url = f"https://api.apilayer.com/number_verification/validate?number={query}"
    headers = {"apikey": "sin_apikey"}  # Usuario debe añadir una API válida
    r = requests.get(url, headers=headers)
    print("[green]✓ API pública consultada[/green]")
except:
    print("[yellow]No se pudo consultar API pública[/yellow]")

print("\n[bold cyan]Búsquedas OSINT:[/bold cyan]")

print(f"[white]- Google Search:[/white] https://www.google.com/search?q={query}")
print(f"[white]- WhatsApp Link:[/white] https://wa.me/{query}")
print(f"[white]- Truecaller Search:[/white] https://www.truecaller.com/search/mx/{query}")
print(f"[white]- Facebook Search:[/white] https://www.facebook.com/search/top?q={query}")

print("\n[bold green]Análisis completado.[/bold green]")0


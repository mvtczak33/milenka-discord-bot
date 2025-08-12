import discord
from discord import app_commands
from discord.ext import commands
from datetime import timedelta
import os

# === KONFIGURACJA ===
OWNER_TAG = "@krejzimilenka"
OWNER_ID = 501818852301209611  # WSTAW TUTAJ SWOJE USER ID
ALLOWED_ROLE_IDS = [1397992427066884227]  # ID roli full permissions
ADMIN_ROLE_ID = 1397992427066884227  # ID roli administratora dla ticketów
KLIENT_ROLE_ID = 1404840798457040928  # ID roli klienta
OPINIE_CHANNEL_ID = 1403587871847354419  # ID kanału opinii

# ID kanałów cennika - ZAKTUALIZOWANE
CENNIK_CHANNELS = {
    "ogolny": 1403588078807027813,      # Cennik ogólny
    "vip": 1403588111417737216,         # VIP
    "vip_premium": 1403588145903046766, # VIP PREMIUM
    "bielizna": 1403588180942258187,    # Moja Bielizna
    "influencerki": 1403588265956868198 # Influencerki
}

# Cennik usług - KOMPLETNA LISTA
SERVICES = {
    "intymny_pakiet": "Intymny pakiet (10 zdjęć) - 59,99 zł",
    "cipka_zblizenie": "Cipka w zbliżeniu (25 zdjęć) - 99,99 zł",
    "mega_kolekcja": "Mega kolekcja (50 zdjęć) - 199,99 zł",
    "extreme_pakiet": "Extreme pakiet (100 zdjęć) - 349,99 zł",
    "masturbacja_5min": "Krótka masturbacja (5 min) - 89,99 zł",
    "sesja_zabawki_15min": "Sesja z zabawkami (15 min) - 149,99 zł",
    "dlugi_orgazm_30min": "Długi orgazm (30 min) - 249,99 zł",
    "premium_film_60min": "Premium film (60 min) - 399,99 zł",
    "combo_20foto_5min": "20 zdjęć + krótki film - 159,99 zł",
    "combo_30foto_dlugifilm": "30 zdjęć + długi film - 299,99 zł",
    "combo_50foto_2filmy": "50 zdjęć + 2 filmy - 449,99 zł",
    "mega_bundle": "MEGA BUNDLE (100 zdjęć + 5 filmów) - 799,99 zł",
    "zdjecia_z_imieniem": "Zdjęcia z Twoim imieniem - 119,99 zł",
    "pozycja_stroj": "Konkretna pozycja/strój - 199,99 zł",
    "fantazja_zdjecia": "Twoja fantazja w zdjęciach - 299,99 zł",
    "sesja_wg_ciebie": "Kompletna sesja według Twojego pomysłu - 499,99 zł",
    "extreme_custom_sesja": "Extreme custom sesja - 699,99 zł",
    "call_chat_15min": "Prywatny chat 15 min - 199,99 zł",
    "call_intymny_30min": "Intymna rozmowa 30 min - 349,99 zł",
    "call_60min": "Długa sesja 60 min - 599,99 zł",
    "call_show": "Prywatny show tylko dla Ciebie - 999,99 zł",
    "call_exclusive_2h": "Exclusive call 2h - 1499,99 zł",
    "film_dedykacja": "Film z dedykacją - 249,99 zł",
    "dirty_talk_audio_10min": "Dirty talk audio (10 min) - 149,99 zł",
    "personalizowane_video": "Personalizowane video - 399,99 zł",
    "voice_message_pakiet": "Voice message pakiet - 199,99 zł",
    "cos_specjalnego": "Coś specjalnego? - Cena do uzgodnienia",
    "pakiet_lingerie": "Pakiet lingerie - 179,99 zł",
    "pakiet_shower": "Pakiet shower - 159,99 zł",
    "pakiet_bedroom": "Pakiet bedroom - 199,99 zł",
    "pakiet_outdoor": "Pakiet outdoor - 249,99 zł",
    "closeup_cipka": "Close-up cipka - 149,99 zł",
    "pakiet_anal": "Pakiet anal - 199,99 zł",
    "extreme_close": "Extreme close - 249,99 zł",
    "fetish_pakiet": "Fetish pakiet - 299,99 zł",
    "mystery_box_foto": "Mystery box (20 random) - 99,99 zł",
    "best_of_me": "Best of me (30 top) - 149,99 zł",
    "collector_edition": "Collector edition (50 rare) - 299,99 zł",
    "ultimate_surprise": "Ultimate surprise - 499,99 zł",
    "vip_exclusive": "VIP EXCLUSIVE - 159,99 zł/miesiąc",
    "ultimate_vip_premium": "ULTIMATE VIP PREMIUM - 319,99 zł/miesiąc",
    "majtki_standard": "Standardowe majtki (24h noszenia) - 149,99 zł",
    "majtki_extra": "Extra worn (48h noszenia) - 199,99 zł",
    "majtki_po_treningu": "Majtki po treningu/masturbacji - 249,99 zł",
    "majtki_extreme_tydzien": "Extreme (tydzień noszenia) - 349,99 zł",
    "majtki_specialty": "Specialty (okres/special request) - 449,99 zł",
    "stanik_zwykly": "Zwykły staniczek (24h) - 119,99 zł",
    "stanik_po_treningu": "Po treningu (48h) - 169,99 zł",
    "stanik_koronkowy": "Seksowny koronkowy - 199,99 zł",
    "stanik_pushup": "Push-up premium - 249,99 zł",
    "set_stanik_majtki": "Set (staniczek + majteczki) - 299,99 zł",
    "skarpetki": "Skarpetki (24h) - 79,99 zł",
    "podkolanowki": "Podkolanówki - 99,99 zł",
    "rajstopy": "Rajstopy - 129,99 zł",
    "stringi": "Stringi - 179,99 zł",
    "body_kombinezon": "Body/kombinezon - 399,99 zł",
    "mystery_box_majtki": "Mystery box (3 losowe majteczki) - 399,99 zł",
    "weekly_collection": "Weekly collection (7 różnych par) - 899,99 zł",
    "complete_set": "Complete set (stanik + 2 majteczki + skarpetki) - 499,99 zł",
    "collectors_special": "Collector's special (10 par + zdjęcia w każdych) - 1299,99 zł",
    "post_workout_set": "Post-workout set - 349,99 zł",
    "after_party_underwear": "After party underwear - 299,99 zł",
    "sleeping_set": "Sleeping set (piżama używana) - 449,99 zł",
    "custom_worn": "Custom worn (noszone jak chcesz) - 599,99 zł",
    "all_influencers_access": "Ekskluzywny dostęp do wszystkich influencerek - 100,00 zł"
}

# Instrukcje płatności - ZAKTUALIZOWANE
PAYMENT_METHODS = {
    "blik": f"Oznacz {OWNER_TAG}, jak odpowiem to podaj kod BLIK. Po zaksięgowaniu środków usługa zostanie zrealizowana.",
    "paypal": f"Wyślij pieniądze na https://paypal.me/krejzimilencia a następnie oznacz {OWNER_TAG}. Prowizja 2.9%. Po zaksięgowaniu środków usługa zostanie zrealizowana.",
    "paysafecard": f"Podaj kod PSC od razu w wiadomości i oznacz {OWNER_TAG}. Usługa realizowana natychmiast po weryfikacji.",
    "btc": f"Podaj jaką kryptowalutę chcesz użyć, oznacz {OWNER_TAG} i czekaj na adres portfela. Po potwierdzeniu transakcji w sieci usługa zostanie zrealizowana."
}

# Choices dla metod płatności
payment_choices = [
    app_commands.Choice(name="BLIK", value="blik"),
    app_commands.Choice(name="PayPal", value="paypal"),
    app_commands.Choice(name="Paysafecard", value="paysafecard"),
    app_commands.Choice(name="Crypto (BTC)", value="btc"),
]

# === BOT ===
intents = discord.Intents.default()
intents.guilds = True
intents.members = True  # Potrzebne dla powiadomień o nowych użytkownikach
intents.message_content = True  # Potrzebne dla moderacji kanału opinii
bot = commands.Bot(command_prefix="!", intents=intents)

# === FUNKCJE POMOCNICZE ===
async def send_owner_notification(title, description, color=discord.Color.blue()):
    """Wysyła powiadomienie DM do właściciela"""
    try:
        owner = bot.get_user(OWNER_ID)
        if owner:
            embed = discord.Embed(title=title, description=description, color=color)
            await owner.send(embed=embed)
    except Exception as e:
        print(f"Nie udało się wysłać DM do właściciela: {e}")

# === SYSTEM TICKETÓW ===
class TicketView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    
    @discord.ui.button(label="Utwórz ticket", style=discord.ButtonStyle.secondary, emoji="🎫", custom_id="create_ticket_persistent")
    async def create_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):
        guild = interaction.guild
        user = interaction.user
        
        # Sprawdź czy użytkownik już ma ticket
        existing_ticket = discord.utils.get(guild.channels, name=f"ticket-{user.name.lower()}")
        if existing_ticket:
            await interaction.response.send_message("❌ Masz już utworzony ticket!", ephemeral=True)
            return
        
        # Pobierz rolę administratora
        admin_role = guild.get_role(ADMIN_ROLE_ID)
        if not admin_role:
            await interaction.response.send_message("❌ Nie znaleziono roli administratora!", ephemeral=True)
            return
        
        # Utwórz kategorię dla ticketów jeśli nie istnieje
        category = discord.utils.get(guild.categories, name="🎫 TICKETS")
        if not category:
            category = await guild.create_category("🎫 TICKETS")
        
        # Ustawienia uprawnień dla kanału ticket
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            user: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            admin_role: discord.PermissionOverwrite(read_messages=True, send_messages=True, manage_messages=True)
        }
        
        # Utwórz kanał ticket
        ticket_channel = await guild.create_text_channel(
            f"ticket-{user.name.lower()}",
            category=category,
            overwrites=overwrites
        )
        
        # Embed z instrukcją zamówienia w tickecie
        order_embed = discord.Embed(
            title="🛒 Złóż zamówienie",
            description=f"Cześć {user.mention}! 💗\n\n**Napisz w tym tickecie:**\n• Jaką usługę chcesz zamówić (np. z cennika)\n• Szczegóły zamówienia\n• Metodę płatności którą wybierasz\n\n**💳 Dostępne metody płatności:**\n• BLIK\n• PAYPAL\n• PSC (Paysafecard)\n• CRYPTO\n\n**Po napisaniu szczegółów oznacz {OWNER_TAG} aby przyspieszyć obsługę!** ❤️",
            color=0xE91E63
        )
        order_embed.set_footer(text="Wszystkie płatności są bezpieczne i dyskretne • 18+")
        
        # Przyciski zarządzania ticketem
        ticket_buttons = TicketControlView(user.id)
        
        # ZMIANA: Pinguj użytkownika zamiast administratorów
        await ticket_channel.send(f"{user.mention}", embed=order_embed)
        await ticket_channel.send(view=ticket_buttons)
        await interaction.response.send_message(f"✅ Utworzono ticket: {ticket_channel.mention}", ephemeral=True)
        
        # Powiadomienie DM do właściciela o nowym tickecie
        await send_owner_notification(
            "🎫 Nowy Ticket!",
            f"**Użytkownik:** {user.mention} ({user.name}#{user.discriminator})\n**Kanał:** {ticket_channel.mention}\n**Serwer:** {guild.name}",
            discord.Color.green()
        )

class TicketControlView(discord.ui.View):
    def __init__(self, user_id):
        super().__init__(timeout=None)
        self.user_id = user_id
    
    @discord.ui.button(label="🔒 Zamknij Ticket", style=discord.ButtonStyle.danger, emoji="🔒", custom_id="close_ticket_persistent")
    async def close_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):
        # Sprawdź czy użytkownik może zamknąć ticket
        if interaction.user.id != self.user_id and not any(role.id == ADMIN_ROLE_ID for role in interaction.user.roles):
            await interaction.response.send_message("❌ Nie możesz zamknąć tego ticketu!", ephemeral=True)
            return
        
        embed = discord.Embed(
            title="🔒 Zamykanie Ticketu",
            description="Ticket zostanie zamknięty za 5 sekund...",
            color=discord.Color.red()
        )
        
        await interaction.response.send_message(embed=embed)
        await discord.utils.sleep_until(discord.utils.utcnow() + timedelta(seconds=5))
        await interaction.followup.channel.delete()

# === SYSTEM OPINII ===
@bot.tree.command(name="opinia", description="Wyślij opinię (tylko dla klientów)")
@app_commands.describe(tekst="Treść Twojej opinii")
async def opinia(interaction: discord.Interaction, tekst: str):
    # Sprawdź czy użytkownik ma rolę klienta
    if not any(role.id == KLIENT_ROLE_ID for role in interaction.user.roles):
        return await interaction.response.send_message("❌ Tylko klienci mogą wystawiać opinie! Musisz mieć rolę klienta.", ephemeral=True)
    
    # Sprawdź czy komenda jest używana na właściwym kanale
    if interaction.channel.id != OPINIE_CHANNEL_ID:
        opinie_channel = bot.get_channel(OPINIE_CHANNEL_ID)
        return await interaction.response.send_message(f"❌ Opinie można wystawiać tylko na kanale {opinie_channel.mention}!", ephemeral=True)
    
    # Sprawdź długość opinii
    if len(tekst) < 10:
        return await interaction.response.send_message("❌ Opinia musi mieć minimum 10 znaków!", ephemeral=True)
    
    if len(tekst) > 1000:
        return await interaction.response.send_message("❌ Opinia może mieć maksymalnie 1000 znaków!", ephemeral=True)
    
    # Tworzenie embeda z opinią (nie anonimowo)
    embed = discord.Embed(
        title="⭐ Nowa Opinia Klienta",
        description=tekst,  # Normalny tekst zamiast ukrytego
        color=0x00FF00,  # Zielony kolor
        timestamp=discord.utils.utcnow()
    )
    embed.add_field(name="📊 Ocena", value="⭐⭐⭐⭐⭐", inline=True)
    embed.add_field(name="👤 Od", value=f"{interaction.user.mention}", inline=True)  # Prawdziwy użytkownik
    embed.set_footer(text="Dziękujemy za opinię!")
    
    # Wysłanie opinii jako bot
    await interaction.response.send_message(embed=embed)
    
    # Powiadomienie DM do właściciela o nowej opinii
    await send_owner_notification(
        "⭐ Nowa opinia!",
        f"**Kanał:** <#{OPINIE_CHANNEL_ID}>\n**Od:** {interaction.user.mention} ({interaction.user.name})\n**Opinia:** {tekst[:100]}{'...' if len(tekst) > 100 else ''}",
        discord.Color.gold()
    )

# === WYDARZENIA ===
@bot.event
async def on_member_join(member):
    """Wysyła gorącą wiadomość powitalną do nowych użytkowników"""
    try:
        welcome_embed = discord.Embed(
            title="🔥 HEJ! TU MILENKA!",
            description=f"Cześć {member.mention}! 💋\n\nCieszę się, że dołączyłeś na mój prywatny serwer! 😘\n\nTutaj znajdziesz:\n🔥 Najgorętsze zdjęcia i filmy\n💋 Ekskluzywne treści tylko dla Ciebie\n👙 Używaną bieliznę z moim zapachem\n🎥 Personalizowane sesje\n\n**Jak zacząć?**\n🎫 Znajdź kanał z ticketami i kliknij 'Utwórz ticket'\n💰 Sprawdź moje cenniki w kategoriach\n💬 Napisz do mnie co Cię kręci!\n\nNie mogę się doczekać zabawy z Tobą... 😈💦\n\nMilenka xoxo 💕",
            color=0xFF1493  # Deep pink/hot pink
        )
        welcome_embed.set_footer(text="Tylko dla dorosłych • Dyskretnie i bezpiecznie • 18+")
        
        await member.send(embed=welcome_embed)
        
    except discord.Forbidden:
        # Użytkownik ma wyłączone DM
        pass
    except Exception as e:
        print(f"Błąd wysyłania wiadomości powitalnej: {e}")

@bot.event
async def on_message(message):
    # Ignoruj wiadomości od bota
    if message.author.bot:
        return
    
    # Sprawdź czy to kanał opinii
    if message.channel.id == OPINIE_CHANNEL_ID:
        # Usuń wiadomość jeśli nie jest komendą /opinia
        if not message.content.startswith('/opinia'):
            try:
                await message.delete()
                # Wyślij ephemeral info do użytkownika
                try:
                    embed = discord.Embed(
                        title="❌ Wiadomość usunięta",
                        description=f"Na kanale <#{OPINIE_CHANNEL_ID}> można wysyłać tylko opinie używając komendy `/opinia`!\n\nPrzykład: `/opinia Świetna obsługa i szybka realizacja!`",
                        color=discord.Color.red()
                    )
                    await message.author.send(embed=embed)
                except discord.Forbidden:
                    pass  # Użytkownik ma wyłączone DM
            except discord.NotFound:
                pass  # Wiadomość już została usunięta
    
    # Przetwarzaj inne komendy bota
    await bot.process_commands(message)

# Sprawdzenie uprawnień po ID roli
def has_permission(interaction: discord.Interaction) -> bool:
    return any(role.id in ALLOWED_ROLE_IDS for role in interaction.user.roles)

# Dynamiczne tworzenie komend (tylko dla administratorów)
def create_service_command(name, description):
    @app_commands.command(name=name, description=description)
    @app_commands.describe(metoda_platnosci="Wybierz metodę płatności")
    @app_commands.choices(metoda_platnosci=payment_choices)
    async def service_cmd(interaction: discord.Interaction, metoda_platnosci: app_commands.Choice[str]):
        if not has_permission(interaction):
            return await interaction.response.send_message("🚫 Nie masz uprawnień do tej komendy.", ephemeral=True)

        metoda = metoda_platnosci.value
        service_info = SERVICES[name]
        payment_instruction = PAYMENT_METHODS[metoda]

        # Sprawdź czy to kanał publiczny dla @everyone
        mention = "@everyone" if interaction.channel.type == discord.ChannelType.text else ""

        # Tworzenie embeda
        embed = discord.Embed(
            title="🛒 Zamówienie Usługi",
            description=f"{mention}\n\n**📦 Usługa:** {service_info}\n**💳 Metoda płatności:** {metoda_platnosci.name}\n\n📋 **Instrukcja płatności:**\n{payment_instruction}\n\n💡 **Przygotuj wszystko, co potrzebne do płatności, a następnie oznacz {OWNER_TAG} jak będziesz gotowy.**",
            color=discord.Color.purple()
        )
        
        embed.set_footer(
            text="Akceptowane płatności: BLIK, PayPal, Paysafecard, Bitcoin (Crypto) • Bezpiecznie i dyskretnie"
        )

        await interaction.response.send_message(embed=embed)
        
        # Powiadomienie DM do właściciela o zamówieniu
        await send_owner_notification(
            "🛒 Nowe zamówienie!",
            f"**Użytkownik:** {interaction.user.mention}\n**Usługa:** {service_info}\n**Metoda płatności:** {metoda_platnosci.name}\n**Kanał:** {interaction.channel.mention}",
            discord.Color.gold()
        )

    return service_cmd

# === KOMENDY ===
@bot.tree.command(name="klient", description="Nadaje rolę klienta użytkownikowi")
@app_commands.describe(uzytkownik="Użytkownik któremu nadać rolę klienta")
async def klient_role(interaction: discord.Interaction, uzytkownik: discord.Member):
    if not has_permission(interaction):
        return await interaction.response.send_message("🚫 Nie masz uprawnień do tej komendy.", ephemeral=True)
    
    guild = interaction.guild
    klient_role = guild.get_role(KLIENT_ROLE_ID)
    
    if not klient_role:
        return await interaction.response.send_message("❌ Nie znaleziono roli klienta!", ephemeral=True)
    
    if klient_role in uzytkownik.roles:
        return await interaction.response.send_message(f"❌ {uzytkownik.mention} już ma rolę klienta!", ephemeral=True)
    
    try:
        await uzytkownik.add_roles(klient_role)
        
        embed = discord.Embed(
            title="✅ Nadano rolę klienta",
            description=f"Użytkownik {uzytkownik.mention} otrzymał rolę **{klient_role.name}**!",
            color=discord.Color.green()
        )
        
        await interaction.response.send_message(embed=embed)
        
        # Powiadomienie DM do nowego klienta
        try:
            client_embed = discord.Embed(
                title="🎉 Gratulacje!",
                description=f"Otrzymałeś rolę **{klient_role.name}** na serwerze **{guild.name}**!\n\nDziękujemy za zaufanie i miłych zakupów! ❤️",
                color=discord.Color.gold()
            )
            await uzytkownik.send(embed=client_embed)
        except discord.Forbidden:
            pass  # Użytkownik ma wyłączone DM
            
    except discord.Forbidden:
        await interaction.response.send_message("❌ Nie mam uprawnień do nadawania tej roli!", ephemeral=True)
    except Exception as e:
        await interaction.response.send_message(f"❌ Wystąpił błąd: {e}", ephemeral=True)

@bot.tree.command(name="cennik", description="Wyświetla linki do kanałów z cennikiem")
async def cennik(interaction: discord.Interaction):
    embed = discord.Embed(
        title="📋 Cennik - Wszystkie Kategorie",
        description="**Sprawdź nasze kategorie usług:**",
        color=0xE91E63
    )
    
    # Dodaj linki do kanałów cennika - ZAKTUALIZOWANE
    embed.add_field(
        name="📋 Cennik Ogólny",
        value=f"<#{CENNIK_CHANNELS['ogolny']}>",
        inline=True
    )
    embed.add_field(
        name="⭐ VIP",
        value=f"<#{CENNIK_CHANNELS['vip']}>",
        inline=True
    )
    embed.add_field(
        name="💎 VIP PREMIUM",
        value=f"<#{CENNIK_CHANNELS['vip_premium']}>",
        inline=True
    )
    embed.add_field(
        name="👙 Moja Bielizna",
        value=f"<#{CENNIK_CHANNELS['bielizna']}>",
        inline=True
    )
    embed.add_field(
        name="💋 Influencerki",
        value=f"<#{CENNIK_CHANNELS['influencerki']}>",
        inline=True
    )
    embed.add_field(
        name="🎫 Zamówienia",
        value="Kliknij przycisk **Utwórz ticket** w odpowiednim kanale aby złożyć zamówienie!",
        inline=False
    )
    
    embed.set_footer(text="Wszystkie płatności są bezpieczne i dyskretne • 18+")
    
    await interaction.response.send_message(embed=embed)

# === KOMENDY ADMINISTRACYJNE ===
@bot.tree.command(name="ticket_panel", description="Wysyła panel do tworzenia ticketów")
async def ticket_panel(interaction: discord.Interaction):
    if not has_permission(interaction):
        return await interaction.response.send_message("🚫 Nie masz uprawnień do tej komendy.", ephemeral=True)
    
    # Embed jak na Twoim screenie
    embed = discord.Embed(
        title="🎫 Ticket Wsparcia",
        description="**Cześć! Potrzebujesz pomocy z zakupem?** ❤️\n\n**Stwórz ticket aby:**\n• Kupić pakiety zdjęć i filmów\n• Zamówić VIP dostęp\n• Rozwiązać problemy z płatnością\n• Zamówić używaną bieliznę\n• Zapytać o kolaboracje\n• Uzyskać pomoc techniczną\n\n**Kliknij przycisk poniżej aby rozpocząć!** 👆",
        color=0xE91E63  # Różowy kolor jak na screenie
    )
    embed.set_footer(text="Wszystkie płatności bezpieczne • 18+")
    
    view = TicketView()
    await interaction.response.send_message(embed=embed, view=view)

@bot.tree.command(name="close_ticket", description="Zamyka aktualny ticket")
async def close_ticket_cmd(interaction: discord.Interaction):
    if not interaction.channel.name.startswith("ticket-"):
        return await interaction.response.send_message("❌ Ta komenda działa tylko w ticketach!", ephemeral=True)
    
    # Sprawdź uprawnienia
    channel_user = interaction.channel.name.replace("ticket-", "")
    if interaction.user.name.lower() != channel_user and not any(role.id == ADMIN_ROLE_ID for role in interaction.user.roles):
        return await interaction.response.send_message("❌ Nie możesz zamknąć tego ticketu!", ephemeral=True)
    
    embed = discord.Embed(
        title="🔒 Zamykanie Ticketu",
        description="Ticket zostanie zamknięty za 5 sekund...",
        color=discord.Color.red()
    )
    
    await interaction.response.send_message(embed=embed)
    await discord.utils.sleep_until(discord.utils.utcnow() + timedelta(seconds=5))
    await interaction.channel.delete()

@bot.event
async def on_ready():
    print(f"✅ Zalogowano jako {bot.user}")
    
    # 🔥 NOWY GORĄCY STATUS BOTA! 🔥
    await bot.change_presence(
        status=discord.Status.online,
        activity=discord.Game("💋 Obsługuję gorące zamówienia")
    )
    print("🔥 Status ustawiony: 💋 Obsługuję gorące zamówienia")
    
    # Dodanie wszystkich komend dynamicznie (zachowujemy dla kompatybilności)
    for service_name, service_desc in SERVICES.items():
        bot.tree.add_command(create_service_command(service_name, service_desc))
    
    # Dodaj persistent views z custom_id
    bot.add_view(TicketView())
    
    try:
        synced = await bot.tree.sync()
        print(f"🔃 Synced {len(synced)} komend.")
    except Exception as e:
        print(f"❌ Błąd synchronizacji: {e}")

# Uruchamianie bota z tokena ze zmiennych środowiskowych (bezpieczne)
if __name__ == "__main__":
    token = os.getenv('TOKEN')
    if not token:
        print("❌ Brak tokena! Ustaw zmienną środowiskową TOKEN")
    else:
        bot.run(token)

import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# Tytuł aplikacji
st.title("🎅 Interaktywny Święty Mikołaj")
st.write("Dostosuj wygląd Mikołaja za pomocą poniższego panelu bocznemu:")

# Panel boczny do konfiguracji
st.sidebar.header("Ustawienia Mikołaja")
kolor_ubrania = st.sidebar.color_picker("Kolor ubrania (czapka, spodnie, brzuch, ręce)", "#D32F2F")
wielkosc_worka = st.sidebar.slider("Wielkość worka z prezentami", min_value=1.5, max_value=4.5, value=3.0, step=0.1)
liczba_platkow = st.sidebar.slider("Liczba płatków śniegu", min_value=10, max_value=300, value=150, step=10)

# Definiowanie stałych kolorów
KOLOR_TLA = "#0B1D3A"       # Ciemnogranatowe nocne niebo
KOLOR_FUTERKA = "#FFFFFF"    # Śnieżnobiały
KOLOR_SKORY = "#FFD1A9"      # Ciepły odcień skóry

# Inicjalizacja wykresu
fig, ax = plt.subplots(figsize=(8, 10))
fig.patch.set_facecolor(KOLOR_TLA)
ax.set_facecolor(KOLOR_TLA)

# Funkcje pomocnicze
def rysuj_kolo(x, y, promien, kolor, zorder=2):
    kolo = patches.Circle((x, y), promien, color=kolor, zorder=zorder)
    ax.add_patch(kolo)

def rysuj_prostokat(x, y, szerokosc, wysokosc, kolor, zorder=2):
    prostokat = patches.Rectangle((x, y), szerokosc, wysokosc, color=kolor, zorder=zorder)
    ax.add_patch(prostokat)

def rysuj_wielokat(punkty, kolor, zorder=2):
    wielokat = patches.Polygon(punkty, closed=True, color=kolor, zorder=zorder)
    ax.add_patch(wielokat)

# Ustawienie ziarna losowości dla stałej pozycji śniegu przy zmianie suwaków
random.seed(42)

# 1. Płatki śniegu
for i in range(liczba_platkow):
    x_snieg = random.uniform(-10, 10)
    y_snieg = random.uniform(-11, 6)
    rozmiar = random.uniform(0.08, 0.15) if y_snieg > 2 else random.uniform(0.03, 0.08)
    rysuj_kolo(x_snieg, y_snieg, rozmiar, "#FFFFFF", zorder=1)

# 2. Worek (Wielkość kontrolowana suwakiem)
rysuj_kolo(4.2, -4.8, wielkosc_worka, "#8B5A2B", zorder=2)
rysuj_kolo(3.0, -2.8, wielkosc_worka * 0.36, "#8B5A2B", zorder=2) # skalowanie góry worka
punkty_sznurka = [[2.6, -3.1], [3.4, -2.6], [3.0, -3.5]]
rysuj_wielokat(punkty_sznurka, "#FFD700", zorder=3)

# 3. Nogi
rysuj_prostokat(-1.5, -9, 0.8, 2.5, kolor_ubrania, zorder=2)
rysuj_prostokat(-1.8, -9.5, 1.2, 0.7, "#1A1A1A", zorder=3)
rysuj_prostokat(0.7, -9, 0.8, 2.5, kolor_ubrania, zorder=2)
rysuj_prostokat(0.6, -9.5, 1.2, 0.7, "#1A1A1A", zorder=3)

# 4. Brzuch
rysuj_kolo(0, -4.5, 3.2, kolor_ubrania, zorder=2)

# Ręce
punkty_lewa_reka = [[-2.5, -3.5], [-4.5, -2.0], [-4.0, -1.3], [-2.0, -2.8]]
rysuj_wielokat(punkty_lewa_reka, kolor_ubrania, zorder=3)
rysuj_kolo(-4.3, -1.6, 0.5, "#1A1A1A", zorder=4)

punkty_prawa_reka = [[2.4, -3.4], [3.5, -2.9], [3.1, -2.3], [1.9, -2.8]]
rysuj_wielokat(punkty_prawa_reka, kolor_ubrania, zorder=4)
rysuj_kolo(3.2, -2.8, 0.5, "#1A1A1A", zorder=5)

# Pas i klamra
rysuj_prostokat(-3.12, -5.0, 6.24, 0.8, "#1A1A1A", zorder=3)
rysuj_prostokat(-0.8, -5.2, 1.6, 1.2, "#FFD700", zorder=4)
rysuj_prostokat(-0.4, -4.8, 0.8, 0.4, "#1A1A1A", zorder=5)
rysuj_prostokat(-0.1, -4.8, 0.2, 0.4, "#FFD700", zorder=6)

# Pionowy biały pas futerka
rysuj_prostokat(-0.4, -4.5, 0.8, 3.0, KOLOR_FUTERKA, zorder=2.5)

# 5. Twarz i broda
rysuj_kolo(0, -0.8, 1.4, KOLOR_SKORY, zorder=3)
rysuj_kolo(0, -2.3, 1.4, KOLOR_FUTERKA, zorder=3.5)
rysuj_kolo(-0.8, -2.0, 1.0, KOLOR_FUTERKA, zorder=3.5)
rysuj_kolo(0.8, -2.0, 1.0, KOLOR_FUTERKA, zorder=3.5)
rysuj_kolo(-1.2, -1.4, 0.7, KOLOR_FUTERKA, zorder=3.5)
rysuj_kolo(1.2, -1.4, 0.7, KOLOR_FUTERKA, zorder=3.5)

# Oczy, nos i rumieńce
rysuj_kolo(-0.4, -0.6, 0.13, "#1A1A1A", zorder=4)
rysuj_kolo(0.4, -0.6, 0.13, "#1A1A1A", zorder=4)
rysuj_kolo(0, -0.9, 0.3, "#E57373", zorder=4)
rysuj_kolo(-0.8, -0.9, 0.22, "#FF8A80", zorder=3.8)
rysuj_kolo(0.8, -0.9, 0.22, "#FF8A80", zorder=3.8)

# 6. Czapka
punkty_czapki_dol = [[-1.4, 0.3], [1.4, 0.3], [1.2, 1.5], [-1.0, 1.8]]
rysuj_wielokat(punkty_czapki_dol, kolor_ubrania, zorder=4)
punkty_czapki_gora = [[-1.0, 1.8], [1.2, 1.5], [2.2, 0.8]]
rysuj_wielokat(punkty_czapki_gora, kolor_ubrania, zorder=4)

rysuj_kolo(2.2, 0.8, 0.4, KOLOR_FUTERKA, zorder=5)
rysuj_prostokat(-1.5, 0.1, 3.0, 0.5, KOLOR_FUTERKA, zorder=5)

# Parametry osi
plt.xlim(-8, 8)
plt.ylim(-11, 6)
plt.axis('off')
plt.title("Wesołych Świąt!", fontsize=14, color="white", weight="bold")

# Wyświetlenie wykresu w Streamlit
st.pyplot(fig)

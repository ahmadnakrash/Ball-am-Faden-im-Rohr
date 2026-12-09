# Simulation technischer Systeme - Ball am Faden im Rohr
# Bedienung: Pfeile oben/unten, Leertaste, B, R oder Enter.
# Pro Tastendruck wird die Masse oder der Drehimpuls schrittweise geändert.

import math
import pygame
import pygame_widgets
from pygame_widgets.textbox import TextBox

# Konstanten und Initialisierung
WIDTH, HEIGHT = 1000, 700
FPS = 60
DT = 1 / FPS  # Zeitschritt pro Bild in s
SUB = 10      # Physikalische Teilschritte pro Bild
h = DT / SUB  # Dauer eines Teilschritts
SC = 200      # Pixel pro Meter

m = 0.058     # Masse des Balls in kg
M = 0.10      # Hängende Masse in kg
g = 9.81      # Erdbeschleunigung in m/s²
R_MIN = 0.10  # Kleinster Radius in m
R_MAX = 1.00  # Größter Radius in m
TAU = 0.05    # Drehmoment in Nm
# Zeitintervall für die Änderung von Masse oder Drehimpuls pro Tastendruck.
TASTE_DT = 0.1

WHITE = (245, 245, 245)
BLACK = (60, 60, 60)
GRAY = (150, 150, 150)
BLUE = (170, 170, 200)
GREEN = (180, 220, 40)
RED = (220, 70, 50)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Ball am Faden im Rohr - STS')
clock = pygame.time.Clock()

# Anfangszustand
r = 0.5
rd = 0.0
phi = 0.0
L = m * r**2 * 3.0  # Drehimpuls bei einer Anfangswinkelgeschwindigkeit von 3 rad/s

# Ausgabefelder


def ausgabe(x, y, breite, text):
    feld = TextBox(screen, x, y, breite, 32, fontSize=18)
    feld.disable()  # Texteingabe verhindern
    feld.setText(text)
    return feld


titel_oben = ausgabe(30, 12, 430, 'Draufsicht')
titel_seite = ausgabe(560, 12, 410, 'Seitenansicht')
masse_feld = ausgabe(30, 465, 430, '')
radius_feld = ausgabe(30, 501, 430, '')
omega_feld = ausgabe(560, 465, 410, '')
gl_feld = ausgabe(560, 501, 410, '')
hoehe_feld = ausgabe(30, 625, 430, '')
L_feld = ausgabe(560, 625, 410, '')
masse_label = ausgabe(30, 545, 430, 'Pfeil hoch/runter: Masse +/- 15 g')
antrieb_label = ausgabe(560, 545, 410, 'Leertaste: Antreiben | B: Bremsen')
hilfe_label = ausgabe(30, 665, 940, 'R / Enter: Neustart | Ein Schritt pro Tastendruck')

# Hauptschleife
running = True
while running:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            # Tastatursteuerung
            if event.key == pygame.K_UP:
                M = M + 0.15 * TASTE_DT
                if M > 0.5:
                    M = 0.5
            if event.key == pygame.K_DOWN:
                M = M - 0.15 * TASTE_DT
                if M < 0.02:
                    M = 0.02
            if event.key == pygame.K_SPACE:
                L = L + TAU * TASTE_DT
            if event.key == pygame.K_b:
                L = L - TAU * TASTE_DT
                if L < 0.0:
                    L = 0.0
            if event.key == pygame.K_r or event.key == pygame.K_RETURN:
                r = 0.5
                rd = 0.0
                phi = 0.0
                L = m * r**2 * 3.0

    if running:
        # Bewegung in kleinen Zeitschritten berechnen
        for i in range(SUB):
            omega = L / (m * r**2)  # Winkelgeschwindigkeit aus dem Drehimpuls
            # Radiale Beschleunigung des gekoppelten Systems
            rdd = (m * r * omega**2 - M * g) / (m + M)
            rd = rd + rdd * h  # Radialgeschwindigkeit aktualisieren
            r = r + rd * h    # Radius aktualisieren

            # Radius begrenzen und Bewegung gegen den Anschlag stoppen
            if r < R_MIN:
                r = R_MIN
                if rd < 0:
                    rd = 0.0
            if r > R_MAX:
                r = R_MAX
                if rd > 0:
                    rd = 0.0

            phi = phi + L / (m * r**2) * h  # Drehwinkel aktualisieren

        omega = L / (m * r**2)
        omega_gl = math.sqrt(M * g / (m * r))  # Winkelgeschwindigkeit im Gleichgewicht
        hoehe = r - R_MIN  # Höhe der Masse über ihrer tiefsten Position

        # Darstellung
        screen.fill(WHITE)

        # Draufsicht
        mitte = pygame.Vector2(250, 250)
        # Ballposition aus Radius und Winkel berechnen (Bildschirm-y zeigt nach unten).
        ball = mitte + r * SC * pygame.Vector2(math.cos(phi), -math.sin(phi))
        pygame.draw.circle(screen, GRAY, mitte, int(r * SC), width=1)
        pygame.draw.line(screen, BLACK, mitte, ball, 2)
        pygame.draw.circle(screen, BLACK, mitte, 6)
        pygame.draw.circle(screen, GREEN, ball, 12)

        # Seitenansicht: Rohr und hängende Masse
        rohr = pygame.Rect(748, 70, 24, 150)
        pygame.draw.rect(screen, BLUE, rohr)
        innen = pygame.Rect(752, 70, 16, 150)
        pygame.draw.rect(screen, WHITE, innen)
        my = 230 + (R_MAX - r) * SC  # Bei größerem Radius steigt die Masse.
        groesse = 12 + int(M * 80)
        gewicht = pygame.Rect(int(760 - groesse / 2), int(my), groesse, groesse)
        pygame.draw.line(screen, BLACK, (760, 70), (760, my), 2)
        pygame.draw.rect(screen, RED, gewicht)

        # Messwerte anzeigen
        masse_feld.setText('Ball: 58 g | Masse: ' + str(int(M * 1000)) + ' g')
        radius_feld.setText('Radius: ' + str(int(r * 1000) / 1000) + ' m')
        omega_feld.setText('Omega: ' + str(int(omega * 100) / 100) + ' rad/s')
        gl_feld.setText('Omega Gleichgewicht: ' + str(int(omega_gl * 100) / 100) + ' rad/s')
        hoehe_feld.setText('Hoehe: ' + str(int(hoehe * 100)) + ' cm')
        L_feld.setText('L: ' + str(int(L * 10000) / 10000) + ' kg m^2/s')

        pygame_widgets.update(events)
        pygame.display.flip()
        clock.tick(FPS)

pygame.quit()

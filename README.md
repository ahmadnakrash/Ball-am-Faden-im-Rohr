# Ball am Faden im Rohr

Python-Simulation einer gekoppelten Drehbewegung im Rahmen des Moduls **Simulation technischer Systeme (STS)**. Das Programm visualisiert die gekoppelte Bewegung eines rotierenden Balls, der über einen Faden durch ein Rohr mit einer hängenden Masse verbunden ist.

Ziel ist es, den Zusammenhang zwischen Drehimpuls, Winkelgeschwindigkeit, Bahnradius und hängender Masse anschaulich zu untersuchen.

## Simulationsvorschau

![Ball am Faden im Rohr](simulation-vorschau.png)

## Funktionen

- Animierte Draufsicht des rotierenden Balls und Seitenansicht der hängenden Masse
- Schrittweise Änderung der hängenden Masse und des Drehimpulses per Tastatur
- Anzeige von Radius, Winkelgeschwindigkeit, Gleichgewichtswinkelgeschwindigkeit, Höhe und Drehimpuls
- Numerische Berechnung mit 60 Bildern pro Sekunde und 10 physikalischen Teilschritten pro Bild (Sollwerte)
- Begrenzung des Bahnradius und Neustart des Bewegungszustands

## Voraussetzungen

- Python 3
- Pygame
- pygame-widgets
- Eine grafische Desktop-Umgebung zum Öffnen des Simulationsfensters

## Installation und Start

1. Das Repository über GitHub als ZIP herunterladen oder mit Git klonen.
2. Ein Terminal im entpackten bzw. geklonten Projektordner öffnen.
3. Die benötigten Bibliotheken installieren:

   ```bash
   python -m pip install pygame pygame-widgets
   ```

4. Die Simulation starten:

   ```bash
   python ball_am_faden.py
   ```

Falls der Python-Befehl auf dem eigenen System `python3` oder `py` lautet, diesen entsprechend verwenden.

## Tastatursteuerung

| Taste | Funktion |
| --- | --- |
| ↑ | Hängende Masse um 15 g erhöhen (maximal 500 g) |
| ↓ | Hängende Masse um 15 g verringern (minimal 20 g) |
| Leertaste | Drehimpuls um 0,005 kg·m²/s erhöhen |
| B | Drehimpuls um 0,005 kg·m²/s verringern (minimal 0) |
| R / Enter | Radius, Radialgeschwindigkeit, Drehwinkel und Drehimpuls zurücksetzen; die eingestellte hängende Masse bleibt erhalten |

Die Eingaben erfolgen schrittweise pro Tastendruck. Das Simulationsfenster lässt sich über die Schließen-Schaltfläche beenden.

## Physikalisches Modell

Der Ball rotiert auf einer horizontalen Ebene. Die hängende Masse übt über den Faden eine nach innen gerichtete Kraft aus. Eine Änderung des Radius beeinflusst bei konstantem Drehimpuls die Winkelgeschwindigkeit. Das Modell geht von einem idealisierten System ohne Reibung aus; an den Radiusgrenzen wird die Bewegung in Richtung des Anschlags gestoppt.

Die Winkelgeschwindigkeit ergibt sich aus dem Drehimpuls:

$$\omega = \frac{L}{m r^2}$$

Die radiale Beschleunigung des gekoppelten Systems lautet:

$$\ddot{r} = \frac{m r \omega^2 - M g}{m + M}$$

Die Gleichgewichtswinkelgeschwindigkeit bei gegebener Masse und gegebenem Radius ist:

$$\omega_{\mathrm{gl}} = \sqrt{\frac{M g}{m r}}$$

Dabei bezeichnet $m$ die Masse des Balls, $M$ die hängende Masse, $r$ den Bahnradius, $L$ den Drehimpuls und $g$ die Erdbeschleunigung.

Die Radialgeschwindigkeit und der Radius werden mit dem semi-impliziten Euler-Verfahren schrittweise aktualisiert. Zwischen den Antriebs- und Bremsimpulsen bleibt der Drehimpuls im Modell konstant. Die Simulation dient der Veranschaulichung eines idealisierten physikalischen Systems und ersetzt keine experimentelle Messung.

### Anfangswerte und Parameter

| Größe | Wert |
| --- | ---: |
| Ballmasse | 58 g |
| Hängende Masse beim Programmstart | 100 g |
| Anfangsradius | 0,5 m |
| Anfangswinkelgeschwindigkeit | 3 rad/s |
| Anfangsradialgeschwindigkeit | 0 m/s |
| Minimaler Radius | 0,1 m |
| Maximaler Radius | 1,0 m |
| Erdbeschleunigung | 9,81 m/s² |
| Drehmoment für Antrieb und Bremse | 0,05 Nm |
| Simulationszeitschritt | 1/600 s |

## Projektstruktur

```text
Ball-am-Faden-im-Rohr/
├── ball_am_faden.py  # Python-Projekt
└── README.md        # Projektdokumentation
```

## Technologien

- **Python** – Programmierung und numerische Berechnung
- **Pygame** – grafische Darstellung und Tastatursteuerung
- **pygame-widgets** – Anzeigefelder der Benutzeroberfläche

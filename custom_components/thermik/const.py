"""Konstanten fuer Thermik."""

DOMAIN = "thermik"

CONF_ROOMS = "rooms"
CONF_NAME = "name"
CONF_VALVE = "valve"
CONF_SENSOR = "sensor"

# Optionale Funktionen pro Raum
CONF_WINDOWS = "windows"
CONF_WINDOW_DELAY = "window_delay"  # Minuten
CONF_SCHEDULE = "schedule"
CONF_ECO_TEMP = "eco_temp"
CONF_PRESENCE = "presence"
CONF_AWAY_TEMP = "away_temp"
CONF_AWAY_DELAY = "away_delay"  # Minuten

OPTIONAL_KEYS = (
    CONF_WINDOWS,
    CONF_WINDOW_DELAY,
    CONF_SCHEDULE,
    CONF_ECO_TEMP,
    CONF_PRESENCE,
    CONF_AWAY_TEMP,
    CONF_AWAY_DELAY,
)

VALVE_OPEN = 30.0
VALVE_CLOSED = 5.0
HYSTERESIS = 0.5

# Abgestufte Ventilsteuerung: Ventil-Soll = Raum-Soll + Abstand * VALVE_GAIN,
# mindestens Raum-Soll + VALVE_MIN_BOOST, hoechstens VALVE_OPEN.
# Beispiel: Raum 22,0, Soll 22,5 -> Abstand 0,5 -> Ventil auf 25,0.
VALVE_GAIN = 5.0
VALVE_MIN_BOOST = 1.0
VALVE_STEP = 0.5
# Bei geschlossenem Ventil erst ab diesem Abstand wieder heizen (gegen Flattern).
REOPEN_THRESHOLD = 0.2
MIN_TEMP = 5.0
MAX_TEMP = 30.0
TARGET_STEP = 0.5
DEFAULT_TARGET = 21.0
POLL_SECONDS = 60

DEFAULT_WINDOW_DELAY = 2
DEFAULT_ECO_TEMP = 18.0
DEFAULT_AWAY_TEMP = 17.0
DEFAULT_AWAY_DELAY = 30

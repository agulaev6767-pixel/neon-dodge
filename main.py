import array
import json
import math
import os
os.environ.setdefault("SDL_AUDIODRIVER", "android")
os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")
import random
import tempfile
import threading
import time
import traceback
import urllib.parse
import urllib.request
import webbrowser
import pygame

INIT_W, INIT_H = 540, 960
TARGET_FPS = 60
SAVE_FILE = "save_data.json"
DEBUG_LOG_FILE = "neon_debug.log"
TIKTOK_URL = "https://www.tiktok.com/@sociofucked?_r=1&_t=ZS-9BolwY7Xnk4"
CHEST_PRICE = 50

SUPPORT_BOT_TOKEN = "9283638229:AAHA2KSJs9Z5rCwPJrStYxGN6rycpZMPlN0"
SUPPORT_CHAT_ID = "7839506289"

ANIMATE_UI = True

BG_COLOR = (11, 13, 24)
PANEL_COLOR = (20, 24, 44)
PANEL_BORDER = (60, 80, 135)
PLAYER_COLOR = (0, 255, 200)
GLOW_COLOR = (0, 110, 95)
ENEMY_COLOR = (255, 55, 95)
ENEMY_INNER = (135, 16, 42)
DASHER_COLOR = (255, 95, 35)
DASHER_INNER = (145, 35, 10)
ZIGZAG_COLOR = (255, 70, 175)
ZIGZAG_INNER = (130, 20, 90)
HEAVY_COLOR = (255, 140, 20)
HEAVY_INNER = (110, 55, 8)
BONUS_COLOR = (255, 205, 0)
SHIELD_COLOR = (90, 185, 255)
MAGNET_COLOR = (210, 90, 255)
SLOW_COLOR = (90, 235, 255)
PULSE_COLOR = (255, 110, 220)
LUMEN_COLOR = (60, 245, 185)
LUMEN_CORE = (210, 255, 240)
GUIDE_COLOR = (120, 220, 255)
TEXT_COLOR = (242, 246, 255)
DIM_TEXT = (155, 168, 200)
STAR_COLOR = (70, 80, 122)

PHASE_A_COL = (0, 245, 255)
PHASE_B_COL = (255, 65, 165)

PLAYER_SKINS = [
    {"id": "cyan", "name_en": "NEX-01 CYAN", "name_ru": "НЕКС-01 ЦИАН", "price": 0, "body": (0, 255, 200), "glow": (0, 110, 95), "frame": (175, 255, 238), "eye": (0, 255, 200), "face_style": "visor"},
    {"id": "volt", "name_en": "VOLT-7 SUN", "name_ru": "ВОЛЬТ-7 СОЛНЦЕ", "price": 55, "body": (255, 205, 0), "glow": (145, 95, 0), "frame": (255, 240, 160), "eye": (255, 110, 20), "face_style": "visor"},
    {"id": "plasma", "name_en": "PLASMA MAGENTA", "name_ru": "ПЛАЗМА МАДЖЕНТА", "price": 90, "body": (215, 75, 255), "glow": (95, 20, 130), "frame": (245, 180, 255), "eye": (255, 95, 180), "face_style": "visor"},
    {"id": "cryo", "name_en": "CRYO ICE", "name_ru": "КРИО ЛЁД", "price": 135, "body": (90, 200, 255), "glow": (25, 80, 135), "frame": (220, 245, 255), "eye": (140, 255, 255), "face_style": "visor"},
    {"id": "pig_glasses", "name_en": "PIG SPECS", "name_ru": "СВИН В ОЧКАХ", "price": 75, "body": (215, 115, 125), "glow": (110, 45, 55), "frame": (55, 32, 36), "eye": (35, 20, 22), "face_style": "glasses"},
    {"id": "cyber_geek", "name_en": "CYBER GEEK", "name_ru": "КИБЕР-ГИК", "price": 110, "body": (48, 52, 64), "glow": (95, 55, 25), "frame": (255, 135, 35), "eye": (245, 245, 250), "face_style": "glasses"},
    {"id": "mike_rbx", "name_en": "MIKE ROBLOX", "name_ru": "МАЙК-РОБЛОКС", "price": 150, "body": (120, 215, 55), "glow": (50, 105, 20), "frame": (150, 85, 50), "eye": (55, 155, 175), "face_style": "cyclops"},
    {"id": "sponge_plea", "name_en": "SPONGE PLEA", "name_ru": "ГУБКА УМОЛЯЕТ", "price": 195, "body": (255, 225, 35), "glow": (140, 105, 10), "frame": (220, 50, 45), "eye": (55, 185, 255), "face_style": "plea"},
    {"id": "sith_plaid", "name_en": "SITH PLAID", "name_ru": "СИТХ В КЛЕТКЕ", "price": 260, "body": (165, 35, 45), "glow": (120, 15, 25), "frame": (255, 55, 75), "eye": (255, 85, 85), "face_style": "sith"},
    {"id": "god_mask", "name_en": "GOD MASK", "name_ru": "МАСКА БОГ", "price": 340, "body": (34, 34, 42), "glow": (150, 25, 35), "frame": (235, 45, 55), "eye": (255, 70, 80), "face_style": "mask"},
    {"id": "viper_tt", "name_en": "VIPER REEL", "name_ru": "ВАЙПЕР ЛЕНТА", "price": 420, "body": (65, 245, 95), "glow": (20, 110, 40), "frame": (200, 255, 210), "eye": (255, 245, 70), "face_style": "visor"},
    {"id": "crimson_fyp", "name_en": "CRIMSON FYP", "name_ru": "АЛЫЙ РЕК", "price": 520, "body": (245, 42, 82), "glow": (125, 12, 35), "frame": (255, 210, 90), "eye": (255, 235, 120), "face_style": "visor"},
    {"id": "cobalt_star", "name_en": "COBALT VIRAL", "name_ru": "КОБАЛЬТ ТРЕНД", "price": 650, "body": (45, 125, 255), "glow": (18, 52, 130), "frame": (155, 225, 255), "eye": (180, 245, 255), "face_style": "visor"},
    {"id": "omega_king", "name_en": "OMEGA KING", "name_ru": "ОМЕГА КОРОЛЬ", "price": 800, "body": (255, 195, 25), "glow": (155, 95, 5), "frame": (255, 255, 255), "eye": (255, 65, 145), "face_style": "mask"},
    {"id": "ultra_gold", "name_en": "ULTRA GOLD", "name_ru": "УЛЬТРАЗОЛОТОЙ", "price": 99999, "ach_only": True, "radiant": True, "body": (255, 215, 35), "glow": (255, 175, 15), "frame": (255, 250, 180), "eye": (255, 255, 255), "face_style": "mask"},
    {"id": "astral_prism", "name_en": "ASTRAL PRISM", "name_ru": "АСТРАЛЬНЫЙ ПРИЗМ", "price": 99999, "ach_only": True, "radiant": True, "body": (110, 245, 255), "glow": (60, 145, 255), "frame": (235, 255, 255), "eye": (255, 230, 95), "face_style": "visor"},
    {"id": "void_emperor", "name_en": "VOID EMPEROR", "name_ru": "ИМПЕРАТОР БЕЗДНЫ", "price": 99999, "ach_only": True, "radiant": True, "body": (185, 55, 255), "glow": (110, 20, 180), "frame": (255, 175, 255), "eye": (255, 75, 175), "face_style": "sith"},
    {"id": "solar_legend", "name_en": "SOLAR LEGEND", "name_ru": "ЛЕГЕНДА СОЛНЦА", "price": 99999, "ach_only": True, "radiant": True, "body": (255, 130, 25), "glow": (255, 65, 10), "frame": (255, 240, 120), "eye": (255, 255, 160), "face_style": "cyclops"},
    {"id": "chest_neon_reaper", "name_en": "CHEST REAPER", "name_ru": "ЖНЕЦ СУНДУКОВ", "price": 99999, "chest_only": True, "radiant": True, "body": (255, 45, 145), "glow": (140, 15, 85), "frame": (120, 255, 220), "eye": (255, 240, 90), "face_style": "mask"},
    {"id": "chest_quantum_fox", "name_en": "QUANTUM CORE", "name_ru": "КВАНТОВОЕ ЯДРО", "price": 99999, "chest_only": True, "radiant": False, "body": (85, 255, 155), "glow": (20, 135, 85), "frame": (235, 255, 245), "eye": (255, 85, 165), "face_style": "cyclops"},
]

ARENA_SKINS = [
    {"id": "cosmos", "name_en": "DEEP COSMOS", "name_ru": "ГЛУБОКИЙ КОСМОС", "price": 0, "bg": (11, 13, 24), "star": (70, 80, 122), "panel": (20, 24, 44), "border": (60, 80, 135), "accent": (120, 220, 255)},
    {"id": "pig_office", "name_en": "TIRED OFFICE", "name_ru": "СОННЫЙ ОФИС", "price": 65, "bg": (28, 18, 16), "star": (195, 125, 115), "panel": (46, 29, 26), "border": (185, 95, 105), "accent": (235, 145, 135)},
    {"id": "sunset", "name_en": "CYBER SUNSET", "name_ru": "КИБЕР-ЗАКАТ", "price": 90, "bg": (24, 11, 26), "star": (175, 95, 95), "panel": (38, 18, 42), "border": (165, 65, 110), "accent": (255, 165, 75)},
    {"id": "geek_stage", "name_en": "PRO STAGE", "name_ru": "КИБЕР-СЦЕНА", "price": 115, "bg": (16, 17, 22), "star": (245, 145, 55), "panel": (28, 30, 38), "border": (255, 135, 35), "accent": (255, 185, 85)},
    {"id": "matrix", "name_en": "MATRIX GRID", "name_ru": "МАТРИЧНЫЙ СЕТ", "price": 140, "bg": (8, 20, 18), "star": (55, 145, 115), "panel": (14, 34, 30), "border": (35, 125, 95), "accent": (90, 255, 165)},
    {"id": "rbx_world", "name_en": "BLOCK WORLD", "name_ru": "БЛОК-МИР", "price": 170, "bg": (20, 26, 22), "star": (145, 235, 85), "panel": (34, 44, 36), "border": (120, 215, 55), "accent": (165, 255, 105)},
    {"id": "sponge_reef", "name_en": "PLEA REEF", "name_ru": "РИФ УМОЛЕНИЙ", "price": 210, "bg": (10, 24, 36), "star": (255, 225, 55), "panel": (18, 40, 58), "border": (55, 185, 255), "accent": (255, 225, 55)},
    {"id": "sith_forest", "name_en": "CRIMSON WOODS", "name_ru": "АЛЫЙ ЛЕС", "price": 265, "bg": (28, 9, 13), "star": (255, 75, 95), "panel": (46, 15, 21), "border": (225, 45, 65), "accent": (255, 95, 110)},
    {"id": "god_night", "name_en": "GOD ECLIPSE", "name_ru": "НОЧЬ БОГА", "price": 340, "bg": (14, 14, 18), "star": (235, 55, 65), "panel": (24, 24, 30), "border": (235, 45, 55), "accent": (255, 85, 95)},
    {"id": "supernova", "name_en": "SUPERNOVA", "name_ru": "СВЕРХНОВАЯ", "price": 410, "bg": (14, 10, 32), "star": (140, 115, 205), "panel": (26, 18, 54), "border": (115, 80, 190), "accent": (255, 215, 95)},
    {"id": "purple_nebula", "name_en": "PURPLE NEBULA", "name_ru": "ФИОЛЕТ ТУМАН", "price": 500, "bg": (20, 9, 34), "star": (185, 110, 255), "panel": (34, 15, 56), "border": (145, 70, 225), "accent": (225, 145, 255)},
    {"id": "ultraviolet", "name_en": "ULTRAVIOLET", "name_ru": "УЛЬТРАФИОЛЕТ", "price": 600, "bg": (16, 8, 38), "star": (120, 235, 255), "panel": (28, 14, 62), "border": (175, 65, 255), "accent": (95, 245, 255)},
    {"id": "toxic_bunker", "name_en": "TOXIC BUNKER", "name_ru": "ТОКСИК БУНКЕР", "price": 720, "bg": (15, 22, 9), "star": (165, 245, 55), "panel": (26, 38, 15), "border": (125, 195, 35), "accent": (190, 255, 75)},
    {"id": "eclipse_void", "name_en": "ECLIPSE VOID", "name_ru": "ЗАТМЕНИЕ", "price": 850, "bg": (10, 9, 24), "star": (255, 205, 75), "panel": (20, 18, 42), "border": (220, 170, 55), "accent": (255, 220, 105)},
    {"id": "golden_sanctum", "name_en": "GOLDEN SANCTUM", "name_ru": "ЗОЛОТОЙ ХРАМ", "price": 99999, "ach_only": True, "bg": (34, 24, 6), "star": (255, 215, 65), "panel": (54, 38, 10), "border": (255, 200, 35), "accent": (255, 240, 140)},
    {"id": "chronos_rift", "name_en": "CHRONOS RIFT", "name_ru": "РАЗЛОМ ХРОНОСА", "price": 99999, "ach_only": True, "bg": (9, 24, 34), "star": (90, 245, 255), "panel": (16, 40, 56), "border": (65, 215, 255), "accent": (175, 255, 255)},
    {"id": "nebula_crown", "name_en": "NEBULA CROWN", "name_ru": "КОРОНА ТУМАННОСТИ", "price": 99999, "ach_only": True, "bg": (28, 10, 38), "star": (245, 115, 255), "panel": (46, 17, 62), "border": (225, 85, 255), "accent": (255, 185, 115)},
    {"id": "chest_vault_grid", "name_en": "VAULT MATRIX", "name_ru": "ХРАНИЛИЩЕ СУНДУКА", "price": 99999, "chest_only": True, "bg": (12, 26, 32), "star": (255, 195, 55), "panel": (22, 46, 56), "border": (255, 195, 55), "accent": (90, 255, 210)},
]

TRAIL_SKINS = [
    {"id": "neon", "name_en": "NEON AFTERGLOW", "name_ru": "НЕОНОВЫЙ СЛЕД", "price": 0, "color": (0, 255, 200), "style": "ghost"},
    {"id": "pig_roast", "name_en": "SPECS HAZE", "name_ru": "ДЫМКА В ОЧКАХ", "price": 60, "color": (215, 115, 125), "style": "ghost"},
    {"id": "sparks", "name_en": "SOLAR SPARKS", "name_ru": "СОЛНЕЧНЫЕ ИСКРЫ", "price": 90, "color": (255, 205, 0), "style": "sparks"},
    {"id": "geek_orange", "name_en": "GEEK SPARKS", "name_ru": "ИСКРЫ ГИКА", "price": 120, "color": (255, 135, 35), "style": "sparks"},
    {"id": "rbx_pixel", "name_en": "BLOCK PIXEL", "name_ru": "ПИКСЕЛЬ МАЙКА", "price": 155, "color": (120, 215, 55), "style": "pixel"},
    {"id": "plea_tears", "name_en": "PLEA DROPS", "name_ru": "КАПЛИ УМОЛЕНИЙ", "price": 195, "color": (55, 185, 255), "style": "sparks"},
    {"id": "sith_blade", "name_en": "SITH FLAME", "name_ru": "ПЛАМЯ СИТХА", "price": 250, "color": (255, 55, 75), "style": "sparks"},
    {"id": "god_aura", "name_en": "GOD CRIMSON", "name_ru": "БАГРОВЫЙ БОГ", "price": 325, "color": (235, 45, 55), "style": "ghost"},
    {"id": "pixel", "name_en": "HYPER PIXEL", "name_ru": "ПИКСЕЛЬНЫЙ ШЛЕЙФ", "price": 400, "color": (215, 75, 255), "style": "pixel"},
    {"id": "emerald_ribbon", "name_en": "EMERALD RIBBON", "name_ru": "ИЗУМРУДНАЯ ЛЕНТА", "price": 480, "color": (55, 245, 145), "style": "ghost"},
    {"id": "gold_dust", "name_en": "GOLD DUST", "name_ru": "ЗОЛОТАЯ ПЫЛЬ", "price": 560, "color": (255, 215, 65), "style": "pixel"},
    {"id": "magenta_burst", "name_en": "MAGENTA BURST", "name_ru": "МАДЖЕНТА ВСПЫШКА", "price": 650, "color": (245, 75, 225), "style": "ghost"},
    {"id": "violet_echo", "name_en": "VIOLET ECHO", "name_ru": "ФИОЛЕТ ЭХО", "price": 740, "color": (155, 85, 255), "style": "pixel"},
    {"id": "prism_core", "name_en": "PRISM CORE", "name_ru": "ПРИЗМА ЯДРО", "price": 820, "color": (90, 255, 215), "style": "sparks"},
    {"id": "radiant_gold_trail", "name_en": "ULTRA GOLD TRAIL", "name_ru": "ЗОЛОТОЕ СИЯНИЕ", "price": 99999, "ach_only": True, "color": (255, 215, 35), "style": "sparks"},
    {"id": "hyper_comet_trail", "name_en": "HYPER COMET", "name_ru": "ГИПЕР-КОМЕТА", "price": 99999, "ach_only": True, "color": (90, 245, 255), "style": "ghost"},
    {"id": "celestial_nova_trail", "name_en": "CELESTIAL NOVA", "name_ru": "НЕБЕСНАЯ НОВА", "price": 99999, "ach_only": True, "color": (255, 110, 220), "style": "pixel"},
    {"id": "chest_rift_sparks", "name_en": "CHEST RIFT", "name_ru": "РАЗЛОМ СУНДУКА", "price": 99999, "chest_only": True, "color": (255, 85, 185), "style": "sparks"},
]

CHEST_EXCLUSIVE_SKINS = [s["id"] for s in PLAYER_SKINS if s.get("chest_only")]
CHEST_EXCLUSIVE_ARENAS = [a["id"] for a in ARENA_SKINS if a.get("chest_only")]
CHEST_EXCLUSIVE_TRAILS = [t["id"] for t in TRAIL_SKINS if t.get("chest_only")]

UPGRADE_DEFS = [
    {"id": "dash_lvl", "name_en": "DASH COOLDOWN", "name_ru": "ПЕРЕЗАРЯДКА РЫВКА", "max_lvl": 3, "base_price": 50, "step_price": 45},
    {"id": "magnet_lvl", "name_en": "MAGNET DURATION", "name_ru": "ДЛИТЕЛЬНОСТЬ МАГНИТА", "max_lvl": 3, "base_price": 55, "step_price": 45},
    {"id": "shield_lvl", "name_en": "START SHIELD", "name_ru": "СТАРТОВЫЙ ЩИТ", "max_lvl": 1, "base_price": 95, "step_price": 0},
    {"id": "dash_power_lvl", "name_en": "DASH DISTANCE", "name_ru": "ДАЛЬНОСТЬ РЫВКА", "max_lvl": 3, "base_price": 80, "step_price": 65},
    {"id": "magnet_rad_lvl", "name_en": "MAGNET RADIUS", "name_ru": "РАДИУС МАГНИТА", "max_lvl": 3, "base_price": 90, "step_price": 70},
    {"id": "slow_dur_lvl", "name_en": "SLOW DURATION", "name_ru": "ДЛИНА ЗАМЕДЛЕНИЯ", "max_lvl": 3, "base_price": 140, "step_price": 85},
    {"id": "pulse_rad_lvl", "name_en": "PULSE RADIUS", "name_ru": "РАДИУС ИМПУЛЬСА", "max_lvl": 3, "base_price": 180, "step_price": 95},
    {"id": "lumen_boost_lvl", "name_en": "LUMEN HARVEST", "name_ru": "ДОБЫЧА ЛЮМОВ", "max_lvl": 2, "base_price": 240, "step_price": 150},
    {"id": "score_mult_lvl", "name_en": "SCORE BOOST", "name_ru": "БУСТ ОЧКОВ", "max_lvl": 3, "base_price": 300, "step_price": 120},
    {"id": "combo_win_lvl", "name_en": "COMBO WINDOW", "name_ru": "ВРЕМЯ КОМБО", "max_lvl": 3, "base_price": 380, "step_price": 130},
    {"id": "near_zone_lvl", "name_en": "NEAR MISS ZONE", "name_ru": "ЗОНА РЯДОМ", "max_lvl": 2, "base_price": 480, "step_price": 160},
    {"id": "start_magnet_lvl", "name_en": "START MAGNET", "name_ru": "СТАРТОВЫЙ МАГНИТ", "max_lvl": 1, "base_price": 620, "step_price": 0},
    {"id": "second_wind_lvl", "name_en": "SECOND WIND", "name_ru": "ВТОРОЕ ДЫХАНИЕ", "max_lvl": 1, "base_price": 820, "step_price": 0},
]

RUN_PERKS = [
    {"id": "none", "en": "NO PERK", "ru": "БЕЗ ПЕРКА"},
    {"id": "phase_shift", "en": "PHASE SHIFT", "ru": "ФАЗОВЫЙ СДВИГ"},
    {"id": "magnet_aura", "en": "MAGNET AURA", "ru": "МАГНИТНЫЙ КОНТУР"},
    {"id": "overdrive_plus", "en": "OVERDRIVE+", "ru": "ПЕРЕГРУЗКА+"},
    {"id": "risk_rush", "en": "RISK x1.35", "ru": "РИСК x1.35"},
]

TASK_TEMPLATES = [
    {"kind": "games", "en": "Play {n} runs", "ru": "Сыграть забегов: {n}", "base_n": 2, "step_n": 2, "base_rew": 18, "step_rew": 8},
    {"kind": "score_total", "en": "Earn {n} total score", "ru": "Набрать всего очков: {n}", "base_n": 350, "step_n": 250, "base_rew": 22, "step_rew": 9},
    {"kind": "bonuses", "en": "Collect {n} bonuses", "ru": "Собрать бонусов: {n}", "base_n": 6, "step_n": 5, "base_rew": 20, "step_rew": 8},
    {"kind": "lumens_run", "en": "Pick up {n} lumens", "ru": "Подобрать люмов: {n}", "base_n": 3, "step_n": 2, "base_rew": 24, "step_rew": 10},
    {"kind": "phase_switches", "en": "Switch phase {n} times", "ru": "Сменить фазу раз: {n}", "base_n": 10, "step_n": 8, "base_rew": 16, "step_rew": 7},
    {"kind": "near_misses", "en": "Get {n} near misses", "ru": "Совершить «Рядом!»: {n}", "base_n": 5, "step_n": 4, "base_rew": 22, "step_rew": 9},
    {"kind": "overdrives", "en": "Trigger Overdrive {n} times", "ru": "Включить овердрайв: {n}", "base_n": 2, "step_n": 2, "base_rew": 26, "step_rew": 11},
    {"kind": "survival_sec", "en": "Survive {n}s total", "ru": "Продержаться секунд: {n}", "base_n": 45, "step_n": 30, "base_rew": 20, "step_rew": 8},
]


def _generate_120_achievements():
    achs = []
    special_rewards = {
        1: {"type": "lumens", "amount": 25},
        3: {"type": "lumens", "amount": 40},
        5: {"type": "trail", "id": "radiant_gold_trail"},
        8: {"type": "lumens", "amount": 60},
        10: {"type": "arena", "id": "golden_sanctum"},
        14: {"type": "lumens", "amount": 85},
        16: {"type": "skin", "id": "ultra_gold"},
        20: {"type": "lumens", "amount": 110},
        25: {"type": "trail", "id": "hyper_comet_trail"},
        32: {"type": "arena", "id": "chronos_rift"},
        40: {"type": "skin", "id": "astral_prism"},
        50: {"type": "lumens", "amount": 180},
        62: {"type": "trail", "id": "celestial_nova_trail"},
        75: {"type": "arena", "id": "nebula_crown"},
        90: {"type": "skin", "id": "void_emperor"},
        110: {"type": "skin", "id": "solar_legend"},
        120: {"type": "lumens", "amount": 500},
    }

    series = [
        ("games", "Runner", "Бегун", [1, 3, 5, 10, 15, 25, 35, 50, 75, 100, 130, 160, 200, 250, 300]),
        ("best_score", "High Score", "Рекордсмен", [150, 300, 500, 800, 1200, 1800, 2500, 3500, 5000, 7000, 9500, 12500, 16000, 20000, 25000]),
        ("total_score", "Score Master", "Мастер очков", [500, 1500, 3500, 7000, 12000, 20000, 32000, 50000, 75000, 110000, 150000, 200000, 260000, 330000, 400000]),
        ("lumens_collected", "Lumen Seeker", "Ловец люмов", [5, 15, 30, 60, 100, 160, 240, 350, 500, 700, 950, 1250, 1600, 2000, 2500]),
        ("bonuses_collected", "Bonus Hunter", "Охотник за бонусами", [5, 15, 35, 65, 100, 150, 220, 300, 420, 560, 720, 900, 1100, 1350, 1600]),
        ("phase_switches", "Phase Shifter", "Мастер фаз", [10, 30, 60, 110, 180, 270, 400, 550, 750, 1000, 1300, 1650, 2050, 2500, 3000]),
        ("near_misses", "Edge Walker", "По краю лезвия", [5, 15, 30, 55, 90, 140, 200, 280, 380, 500, 650, 820, 1000, 1250, 1500]),
        ("overdrives", "Overdrive Core", "Ядро перегрузки", [1, 3, 7, 12, 20, 30, 45, 65, 90, 120, 155, 195, 240, 290, 350]),
    ]

    stat_titles = {
        "games": ("Play {t} runs", "Сыграть {t} забегов"),
        "best_score": ("Reach {t} best score", "Набрать рекорд {t}"),
        "total_score": ("Accumulate {t} score", "Набрать всего {t} очков"),
        "lumens_collected": ("Collect {t} lumens", "Собрать {t} люмов"),
        "bonuses_collected": ("Grab {t} bonuses", "Подобрать {t} бонусов"),
        "phase_switches": ("Switch phase {t} times", "Переключить фазу {t} раз"),
        "near_misses": ("Do {t} near misses", "Совершить {t} «Рядом!»"),
        "overdrives": ("Activate Overdrive {t} times", "Включить овердрайв {t} раз"),
    }

    idx = 1
    for tier_i in range(15):
        for stat_key, en_base, ru_base, targets in series:
            if idx > 120:
                break
            tgt = targets[tier_i]
            en_t, ru_t = stat_titles[stat_key]
            rew = special_rewards.get(idx, {"type": "lumens", "amount": 15 + tier_i * 6 + (idx % 5) * 4})
            achs.append({
                "id": f"ach_{idx:03d}_{stat_key}",
                "num": idx,
                "stat": stat_key,
                "target": tgt,
                "title_en": f"{en_base} {tier_i + 1}",
                "title_ru": f"{ru_base} {tier_i + 1}",
                "desc_en": en_t.format(t=tgt),
                "desc_ru": ru_t.format(t=tgt),
                "reward": rew,
            })
            idx += 1
        if idx > 120:
            break

    chest_targets = [1, 3, 5, 10, 15, 25, 40, 60]
    chest_rewards = [
        {"type": "lumens", "amount": 25},
        {"type": "lumens", "amount": 45},
        {"type": "lumens", "amount": 75},
        {"type": "lumens", "amount": 120},
        {"type": "lumens", "amount": 180},
        {"type": "lumens", "amount": 260},
        {"type": "lumens", "amount": 380},
        {"type": "lumens", "amount": 600},
    ]
    for c_i, (ctgt, crew) in enumerate(zip(chest_targets, chest_rewards)):
        achs.append({
            "id": f"ach_chest_{c_i + 1:02d}",
            "num": len(achs) + 1,
            "stat": "chests_opened",
            "target": ctgt,
            "title_en": f"Chest Opener {c_i + 1}",
            "title_ru": f"Открыватель сундуков {c_i + 1}",
            "desc_en": f"Open {ctgt} chests",
            "desc_ru": f"Открыть сундуков: {ctgt}",
            "reward": crew,
        })

    return achs


ACHIEVEMENTS = _generate_120_achievements()
ACHIEVEMENT_MAP = {a["id"]: a for a in ACHIEVEMENTS}

PLAYER_SKIN_MAP = {item["id"]: item for item in PLAYER_SKINS}
ARENA_SKIN_MAP = {item["id"]: item for item in ARENA_SKINS}
TRAIL_SKIN_MAP = {item["id"]: item for item in TRAIL_SKINS}
UPGRADE_DEF_MAP = {item["id"]: item for item in UPGRADE_DEFS}


def _default_upgrades():
    return {item["id"]: 0 for item in UPGRADE_DEFS}


def _sanitize_upgrades(raw_upg):
    upg = _default_upgrades()
    if isinstance(raw_upg, dict):
        for udef in UPGRADE_DEFS:
            uid = udef["id"]
            val = raw_upg.get(uid, 0)
            if isinstance(val, int):
                upg[uid] = max(0, min(udef["max_lvl"], val))
    return upg


def _default_stats():
    return {
        "games": 0,
        "best_score": 0,
        "total_score": 0,
        "lumens_collected": 0,
        "bonuses_collected": 0,
        "phase_switches": 0,
        "near_misses": 0,
        "overdrives": 0,
        "survival_sec": 0,
        "completed_tasks": 0,
        "chests_opened": 0,
    }


def _build_task_for_slot(slot_idx, completed_count):
    tpl_idx = (completed_count * 3 + slot_idx * 2) % len(TASK_TEMPLATES)
    tpl = TASK_TEMPLATES[tpl_idx]
    level = completed_count + slot_idx // 2
    target = int(tpl["base_n"] + level * tpl["step_n"])
    reward = int(tpl["base_rew"] + level * tpl["step_rew"])
    return {
        "id": f"t_{completed_count}_{slot_idx}_{tpl['kind']}",
        "kind": tpl["kind"],
        "target": target,
        "reward": reward,
        "en": tpl["en"].format(n=target),
        "ru": tpl["ru"].format(n=target),
    }


def _sanitize_tasks(raw_tasks, completed_count):
    out = []
    if isinstance(raw_tasks, list):
        for item in raw_tasks[:5]:
            if isinstance(item, dict) and item.get("kind") and item.get("target") and item.get("reward"):
                out.append({
                    "id": str(item.get("id", f"t_{len(out)}")),
                    "kind": str(item["kind"]),
                    "target": max(1, int(item["target"])),
                    "reward": max(1, int(item["reward"])),
                    "en": str(item.get("en", "")),
                    "ru": str(item.get("ru", "")),
                })
    while len(out) < 5:
        out.append(_build_task_for_slot(len(out), completed_count))
    return out


LOCALES = {
    "en": {
        "title": "NEON DODGE",
        "subtitle": "HYPER TOUCH EDITION",
        "play": "PLAY",
        "mode_1p": "1P SOLO",
        "mode_2p_coop": "2P CO-OP",
        "mode_2p_vs": "2P VERSUS",
        "tasks": "TASKS",
        "achievements": "ACHIEVEMENTS",
        "chests": "CHESTS",
        "shop": "SHOP",
        "tutorial": "TUTORIAL",
        "settings": "SETTINGS",
        "support": "CONTACT SUPPORT",
        "guide_btn": "? GUIDE",
        "guide_banner": "ASSISTANT: Tap any button to see what it does.",
        "guide_modes": "Modes: 1P Solo, 2P Co-op (revive ally) or 2P Versus.",
        "guide_perk": "Run Perk: Cycle special bonus active during the run.",
        "guide_play": "Play: Start a run with selected mode and perk.",
        "guide_tasks": "Tasks: 5 quests for Lumens; new ones unlock after claim.",
        "guide_ach": "Achievements: Milestones & chests with exclusive rewards.",
        "guide_chests": "Chests: Spin the roller for chest-only skins, arenas, trails & lumens.",
        "guide_shop": "Shop: Buy or equip pilot skins, arenas, trails & upgrades.",
        "guide_tut": "Tutorial: Practice dodge, powerups, Phase A/B, Overdrive & 2P.",
        "guide_set": "Settings: Volume, music, screen shake, language & FPS.",
        "guide_sup": "Support: Send a bug report or feedback directly.",
        "tasks_title": "TASKS",
        "claim": "CLAIM",
        "claimed": "CLAIMED!",
        "in_progress": "IN PROGRESS",
        "task_toast": "TASK COMPLETED!",
        "ach_title": "ACHIEVEMENTS",
        "locked_lbl": "LOCKED",
        "reward_lum": "+{n} LUM",
        "reward_skin": "SKIN: {n}",
        "reward_arena": "ARENA: {n}",
        "reward_trail": "TRAIL: {n}",
        "chests_title": "LUMEN CHESTS",
        "open_chest": "SPIN ({p} LUM)",
        "spinning_lbl": "ROLLING...",
        "chest_drops_info": "Upgrader reel: chest-only skins, arenas, trails & Lumens!",
        "support_title": "SUPPORT CHAT",
        "support_prompt": "Report an issue or bug",
        "support_placeholder": "Type your message here...",
        "support_send": "SEND",
        "support_sending": "SENDING...",
        "support_sent": "SENT TO SUPPORT!",
        "support_empty": "Write a message first!",
        "support_err": "Send failed. Check internet.",
        "back": "BACK",
        "language": "LANGUAGE",
        "lang_value": "EN",
        "show_fps": "SHOW FPS",
        "volume": "VOLUME",
        "music": "MUSIC",
        "shake": "SCREEN SHAKE",
        "creator_socials": "CREATOR SOCIALS",
        "tiktok_opened": "TikTok link opened!",
        "on": "ON",
        "off": "OFF",
        "score": "Score",
        "best": "Best",
        "best_score": "Best Score",
        "lumens": "LUM",
        "shop_title": "SKIN SHOP",
        "tab_player": "PILOT",
        "tab_arena": "ARENA",
        "tab_trail": "TRAIL",
        "tab_upgrades": "UPGRADES",
        "equipped": "EQUIPPED",
        "equip": "EQUIP",
        "buy": "BUY",
        "ach_locked_btn": "ACHIEVEMENT",
        "chest_locked_btn": "CHEST ONLY",
        "maxed": "MAX",
        "need_lum": "NEED LUM",
        "game_over": "GAME OVER",
        "play_again": "PLAY AGAIN",
        "menu": "MENU",
        "pilot_name": "NEX // PILOT",
        "skip": "SKIP",
        "next_btn": "NEXT",
        "start_btn": "GO!",
        "practice_done": "Great! Tap NEXT.",
        "do_action_first": "Complete the action first!",
        "drag_hint": "Drag left or right",
        "dodge_hint": "Slide away from red!",
        "grab_hint": "Grab the gold sphere!",
        "dasher_hint": "Orange block surges mid-fall!",
        "zigzag_hint": "Pink block weaves sideways!",
        "heavy_hint": "Heavy block hits hard!",
        "shield_hint": "Grab blue SHIELD & take a hit!",
        "magnet_hint": "Grab purple MAGNET to pull gold!",
        "slow_hint": "Grab cyan SLOW & pass block!",
        "pulse_hint": "Grab magenta PULSE & LUMEN!",
        "phase_hint": "Match PHASE A/B to break blocks!",
        "od_hint": "Fill OVERDRIVE & clear blocks!",
        "modes_hint": "2P Co-op revives ally; 2P VS races!",
        "wave_normal": "FLOW",
        "wave_storm": "STORM",
        "wave_corridor": "CORRIDOR",
        "wave_breather": "BREATHER",
        "shield_tag": "SHIELD",
        "magnet_tag": "MAGNET",
        "slow_tag": "SLOW",
        "pulse_tag": "PULSE",
        "second_wind_tag": "2ND WIND",
        "overdrive_tag": "OVERDRIVE",
        "phase_btn": "PHASE",
        "reviving_tag": "REVIVE",
        "near_miss": "NEAR MISS",
        "phase_break": "PHASE BREAK",
        "dash_ready": "DASH",
        "tutorial_steps": [
            {"mode": "hero", "text": "Hey! I'm Nex. Let's check classic & new mechanics."},
            {"mode": "move", "text": "Drag left or right to move across the screen."},
            {"mode": "dodge", "text": "Dodge the red NORMAL block to a safe side."},
            {"mode": "bonus", "text": "Touch the GOLD sphere for bonus points."},
            {"mode": "dasher", "text": "Orange DASHER surges mid-fall. Dodge it!"},
            {"mode": "zigzag", "text": "Pink ZIGZAG weaves left and right. Dodge it!"},
            {"mode": "heavy", "text": "Heavy block is wide and tough. Dodge it!"},
            {"mode": "shield", "text": "Blue SHIELD absorbs one hit from a block."},
            {"mode": "magnet", "text": "Purple MAGNET pulls gold spheres right to you."},
            {"mode": "slow", "text": "Cyan SLOW slows down falling blocks."},
            {"mode": "pulse", "text": "Magenta PULSE clears nearby blocks; LUMEN gives crystals."},
            {"mode": "phase", "text": "NEW: Match PHASE A/B to smash same-color blocks for bonus!"},
            {"mode": "overdrive", "text": "NEW: At 100% OVERDRIVE, a blast clears nearby blocks!"},
            {"mode": "modes2p", "text": "NEW: 2P Co-op revives downed buddy; 2P Versus compares score!"},
            {"mode": "ready", "text": "All set! Speed rises over time. Ready to play?"},
        ],
    },
    "ru": {
        "title": "NEON DODGE",
        "subtitle": "НЕОНОВЫЙ РАННЕР",
        "play": "ИГРАТЬ",
        "mode_1p": "1 ИГРОК",
        "mode_2p_coop": "2P КООП",
        "mode_2p_vs": "2P ДУЭЛЬ",
        "tasks": "ЗАДАНИЯ",
        "achievements": "ДОСТИЖЕНИЯ",
        "chests": "СУНДУКИ",
        "shop": "МАГАЗИН",
        "tutorial": "ОБУЧЕНИЕ",
        "settings": "НАСТРОЙКИ",
        "support": "НАПИСАТЬ ПОДДЕРЖКЕ",
        "guide_btn": "? ПОМОЩНИК",
        "guide_banner": "ПОМОЩНИК: Нажми на любую кнопку, чтобы узнать её назначение.",
        "guide_modes": "Режимы: 1 игрок, 2P Кооп (напарник спасает) или 2P Дуэль.",
        "guide_perk": "Перк забега: выбирает особый бонус на текущий забег.",
        "guide_play": "Играть: запускает забег в выбранном режиме и с перком.",
        "guide_tasks": "Задания: 5 задач за люмы; после получения сразу новые.",
        "guide_ach": "Достижения: вехи игры и сундуков с наградами.",
        "guide_chests": "Сундуки: рулетка за люмы с редкими скинами, аренами, следами и люмами.",
        "guide_shop": "Магазин: покупка и выбор скинов, арен, следов и улучшений.",
        "guide_tut": "Обучение: практика уворотов, фаз A/B, овердрайва и 2P.",
        "guide_set": "Настройки: громкость, музыка, тряска экрана, язык и FPS.",
        "guide_sup": "Поддержка: отправка отчёта об ошибке или идеи.",
        "tasks_title": "ЗАДАНИЯ",
        "claim": "ЗАБРАТЬ",
        "claimed": "ПОЛУЧЕНО!",
        "in_progress": "В ПРОЦЕССЕ",
        "task_toast": "ЗАДАНИЕ ВЫПОЛНЕНО!",
        "ach_title": "ДОСТИЖЕНИЯ",
        "locked_lbl": "ЗАКРЫТО",
        "reward_lum": "+{n} ЛЮМ",
        "reward_skin": "СКИН: {n}",
        "reward_arena": "АРЕНА: {n}",
        "reward_trail": "ТРЕЙЛ: {n}",
        "chests_title": "СУНДУКИ ЗА ЛЮМЫ",
        "open_chest": "КРУТИТЬ ({p} ЛЮМ)",
        "spinning_lbl": "КРУТИТСЯ...",
        "chest_drops_info": "Рулетка: эксклюзивные скины, арены, следы и люмы!",
        "support_title": "ПОДДЕРЖКА",
        "support_prompt": "Сообщите о проблеме или баге",
        "support_placeholder": "Введите сообщение здесь...",
        "support_send": "ОТПРАВИТЬ",
        "support_sending": "ОТПРАВКА...",
        "support_sent": "ОТПРАВЛЕНО В TELEGRAM!",
        "support_empty": "Сначала напишите сообщение!",
        "support_err": "Ошибка отправки. Проверьте сеть.",
        "back": "НАЗАД",
        "language": "ЯЗЫК",
        "lang_value": "РУС",
        "show_fps": "ПОКАЗ FPS",
        "volume": "ГРОМКОСТЬ",
        "music": "МУЗЫКА",
        "shake": "ТРЯСКА ЭКРАНА",
        "creator_socials": "СОЦСЕТИ СОЗДАТЕЛЯ",
        "tiktok_opened": "Открыт TikTok создателя!",
        "on": "ВКЛ",
        "off": "ВЫКЛ",
        "score": "Счёт",
        "best": "Рекорд",
        "best_score": "Лучший счёт",
        "lumens": "ЛЮМ",
        "shop_title": "МАГАЗИН СКИНОВ",
        "tab_player": "ПИЛОТ",
        "tab_arena": "ПОЛЕ",
        "tab_trail": "СЛЕД",
        "tab_upgrades": "УЛУЧШ.",
        "equipped": "ВЫБРАНО",
        "equip": "ВЫБРАТЬ",
        "buy": "КУПИТЬ",
        "ach_locked_btn": "АЧИВКА",
        "chest_locked_btn": "ИЗ СУНДУКА",
        "maxed": "МАКС",
        "need_lum": "МАЛО ЛЮМ",
        "game_over": "ИГРА ОКОНЧЕНА",
        "play_again": "ЕЩЁ РАЗ",
        "menu": "МЕНЮ",
        "pilot_name": "НЕКС // ПИЛОТ",
        "skip": "ПРОПУСТИТЬ",
        "next_btn": "ДАЛЕЕ",
        "start_btn": "В БОЙ!",
        "practice_done": "Отлично! Жми ДАЛЕЕ.",
        "do_action_first": "Сначала выполни действие!",
        "drag_hint": "Веди пальцем влево/вправо",
        "dodge_hint": "Уйди от красного блока!",
        "grab_hint": "Забери золотую сферу!",
        "dasher_hint": "Оранжевый блок ускоряется!",
        "zigzag_hint": "Розовый блок идёт зигзагом!",
        "heavy_hint": "Тяжёлый блок широкий!",
        "shield_hint": "Возьми синий ЩИТ и прими удар!",
        "magnet_hint": "Возьми МАГНИТ — сфера притянется!",
        "slow_hint": "Возьми ЗАМЕДЛ. и пройди блок!",
        "pulse_hint": "Возьми ИМПУЛЬС и ЛЮМЕН!",
        "phase_hint": "Включи ФАЗУ A/B под цвет и разбей блок!",
        "od_hint": "Заряди ОВЕРДРАЙВ до 100%!",
        "modes_hint": "В 2P Кооп напарник спасает, в Дуэли — гонка очков!",
        "wave_normal": "ПОТОК",
        "wave_storm": "ШТОРМ",
        "wave_corridor": "КОРИДОР",
        "wave_breather": "ПЕРЕДЫШКА",
        "shield_tag": "ЩИТ",
        "magnet_tag": "МАГНИТ",
        "slow_tag": "ЗАМЕДЛ.",
        "pulse_tag": "ИМПУЛЬС",
        "second_wind_tag": "СПАСЕН.",
        "overdrive_tag": "ОВЕРДРАЙВ",
        "phase_btn": "ФАЗА",
        "reviving_tag": "СПАСЕНИЕ",
        "near_miss": "РЯДОМ!",
        "phase_break": "РАЗБИТО!",
        "dash_ready": "РЫВОК",
        "tutorial_steps": [
            {"mode": "hero", "text": "Привет! Я Некс. Разберём базу и новые фишки."},
            {"mode": "move", "text": "Веди влево или вправо, чтобы двигать блок."},
            {"mode": "dodge", "text": "Увернись от красного блока в сторону."},
            {"mode": "bonus", "text": "Забери золотую сферу (+25 к счёту)."},
            {"mode": "dasher", "text": "Оранжевый блок делает рывок на полпути."},
            {"mode": "zigzag", "text": "Розовый блок двигается зигзагом. Уйди в сторону!"},
            {"mode": "heavy", "text": "Тяжёлый блок крупнее обычного. Увернись!"},
            {"mode": "shield", "text": "Синий ЩИТ гасит один удар врага."},
            {"mode": "magnet", "text": "Фиолетовый МАГНИТ притягивает сферы к тебе."},
            {"mode": "slow", "text": "Бирюзовый ЗАМЕДЛ. временно снижает скорость."},
            {"mode": "pulse", "text": "ИМПУЛЬС сносит рядом врагов, а ЛЮМЕН даёт кристаллы."},
            {"mode": "phase", "text": "НОВОЕ: Включи ФАЗУ A/B в цвет блока — разобьёшь его и получишь бонус!"},
            {"mode": "overdrive", "text": "НОВОЕ: На 100% ОВЕРДРАЙВА срабатывает волна очистки!"},
            {"mode": "modes2p", "text": "НОВОЕ: 2P Кооп возрождает упавшего, 2P Дуэль — счёт двоих!"},
            {"mode": "ready", "text": "Готово! Скорость растёт со временем. Погнали?"},
        ],
    },
}

screen = None
clock = None
SOUNDS = {}
MUSIC_SOUND = None
MUSIC_CHANNEL = None
_MUSIC_MOOD = None
_ACTIVE_LOG_PATH = None
_MASTER_VOLUME = 0.75
_MUSIC_ENABLED = True
_SHAKE_ENABLED = True


class QuitRequested(Exception):
    pass


def _to_display(surf, alpha=False):
    if surf is None or pygame.display.get_surface() is None:
        return surf
    try:
        return surf.convert_alpha() if alpha else surf.convert()
    except Exception:
        return surf


def _get_base_dir():
    try:
        if "__file__" in globals() and __file__:
            return os.path.dirname(os.path.abspath(__file__))
    except Exception:
        pass
    try:
        return os.getcwd()
    except Exception:
        return tempfile.gettempdir()


def _find_tiktok_png_path():
    filename = "tiktok.png"
    dirs = []
    for d in (_get_base_dir(), os.getcwd()):
        if d and d not in dirs:
            dirs.append(d)
    for d in dirs:
        p = os.path.join(d, filename)
        if os.path.exists(p) and os.path.isfile(p):
            return p
    return None


def _resolve_log_path():
    global _ACTIVE_LOG_PATH
    if _ACTIVE_LOG_PATH:
        return _ACTIVE_LOG_PATH
    candidates = [
        os.path.join(_get_base_dir(), DEBUG_LOG_FILE),
        os.path.join(tempfile.gettempdir(), DEBUG_LOG_FILE),
    ]
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "a", encoding="utf-8") as f:
                f.write("")
            _ACTIVE_LOG_PATH = path
            return path
        except Exception:
            continue
    _ACTIVE_LOG_PATH = os.path.join(tempfile.gettempdir(), DEBUG_LOG_FILE)
    return _ACTIVE_LOG_PATH


def dbg(msg):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    try:
        print(line, flush=True)
    except Exception:
        pass
    try:
        with open(_resolve_log_path(), "a", encoding="utf-8") as f:
            f.write(line + "\n")
            f.flush()
    except Exception:
        pass


def _fill_rect_border(surface, rect, col, bw):
    if bw <= 0 or rect.width <= 0 or rect.height <= 0:
        return
    bw = min(bw, rect.width // 2, rect.height // 2)
    surface.fill(col, (rect.left, rect.top, rect.width, bw))
    surface.fill(col, (rect.left, rect.bottom - bw, rect.width, bw))
    surface.fill(col, (rect.left, rect.top, bw, rect.height))
    surface.fill(col, (rect.right - bw, rect.top, bw, rect.height))


def run_startup_checks():
    global _ACTIVE_LOG_PATH
    _ACTIVE_LOG_PATH = None
    try:
        p = _resolve_log_path()
        if os.path.exists(p):
            os.remove(p)
    except Exception:
        pass

    dbg(f"CHECK 1: Starting Neon Dodge self-check. Log: {_resolve_log_path()}")
    assert INIT_W > 0 and INIT_H > 0 and TARGET_FPS > 0, "Invalid display constants"
    assert set(LOCALES.keys()) >= {"en", "ru"}, "Missing locales"
    for lang_k, loc_d in LOCALES.items():
        assert len(loc_d.get("tutorial_steps", [])) > 0, f"Empty tutorial for {lang_k}"
    assert len(PLAYER_SKINS) >= 1 and len(ARENA_SKINS) >= 1 and len(TRAIL_SKINS) >= 1, "Empty skins"
    assert len(ACHIEVEMENTS) >= 100, "Achievements count must be >= 100"
    dbg(f"CHECK 1 OK: Constants, skins, locales, and {len(ACHIEVEMENTS)} achievements verified.")


def _get_arena_skin(skin_id):
    ar = ARENA_SKIN_MAP.get(skin_id)
    if isinstance(ar, dict) and "bg" in ar and "panel" in ar and "border" in ar and "star" in ar:
        return ar
    return ARENA_SKIN_MAP["cosmos"]


def _get_player_skin(skin_id):
    sk = PLAYER_SKIN_MAP.get(skin_id)
    if isinstance(sk, dict) and "body" in sk and "glow" in sk and "frame" in sk and "eye" in sk:
        return sk
    return PLAYER_SKIN_MAP["cyan"]


def _get_trail_skin(trail_id):
    tr = TRAIL_SKIN_MAP.get(trail_id)
    if isinstance(tr, dict) and "color" in tr and "style" in tr:
        return tr
    return TRAIL_SKIN_MAP["neon"]


def get_save_path():
    android_dir = os.environ.get("ANDROID_PRIVATE") or os.environ.get("ANDROID_APP_PATH")
    if android_dir and os.path.isdir(android_dir):
        return os.path.join(android_dir, SAVE_FILE)
    try:
        from android.storage import app_storage_path
        p = app_storage_path()
        if p:
            return os.path.join(p, SAVE_FILE)
    except Exception:
        pass
    return os.path.join(_get_base_dir(), SAVE_FILE)



def load_save_data():
    default_stats = _default_stats()
    default_data = {
        "best_score": 0,
        "lumens": 0,
        "lang": "ru",
        "show_fps": True,
        "volume": 0.75,
        "music_enabled": True,
        "shake_enabled": True,
        "selected_player_skin": "cyan",
        "selected_arena_skin": "cosmos",
        "selected_trail_skin": "neon",
        "unlocked_player_skins": ["cyan"],
        "unlocked_arena_skins": ["cosmos"],
        "unlocked_trail_skins": ["neon"],
        "upgrades": _default_upgrades(),
        "stats": default_stats,
        "tasks": _sanitize_tasks([], 0),
        "claimed_achievements": [],
    }
    path = get_save_path()
    if not os.path.exists(path):
        dbg("SAVE: No save_data.json found, using defaults.")
        return default_data
    try:
        with open(path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        if not isinstance(raw, dict):
            return default_data

        best_val = raw.get("best_score", 0)
        best_score = max(0, int(best_val)) if isinstance(best_val, (int, float, str)) and str(best_val).isdigit() else 0

        lum_val = raw.get("lumens", 0)
        lumens = max(0, int(lum_val)) if isinstance(lum_val, (int, float, str)) and str(lum_val).isdigit() else 0

        lang = raw.get("lang", "ru")
        if lang not in LOCALES:
            lang = "ru"
        show_fps = bool(raw.get("show_fps", True))

        vol_raw = raw.get("volume", 0.75)
        volume = max(0.0, min(1.0, float(vol_raw))) if isinstance(vol_raw, (int, float)) else 0.75
        music_enabled = bool(raw.get("music_enabled", True))
        shake_enabled = bool(raw.get("shake_enabled", True))

        unlocked_p = ["cyan"]
        raw_up = raw.get("unlocked_player_skins", [])
        if isinstance(raw_up, list):
            for sid in raw_up:
                if sid in PLAYER_SKIN_MAP and sid not in unlocked_p:
                    unlocked_p.append(sid)

        unlocked_a = ["cosmos"]
        raw_ua = raw.get("unlocked_arena_skins", [])
        if isinstance(raw_ua, list):
            for sid in raw_ua:
                if sid in ARENA_SKIN_MAP and sid not in unlocked_a:
                    unlocked_a.append(sid)

        unlocked_t = ["neon"]
        raw_ut = raw.get("unlocked_trail_skins", [])
        if isinstance(raw_ut, list):
            for sid in raw_ut:
                if sid in TRAIL_SKIN_MAP and sid not in unlocked_t:
                    unlocked_t.append(sid)

        sel_p = raw.get("selected_player_skin", "cyan")
        if sel_p not in unlocked_p:
            sel_p = "cyan"

        sel_a = raw.get("selected_arena_skin", "cosmos")
        if sel_a not in unlocked_a:
            sel_a = "cosmos"

        sel_t = raw.get("selected_trail_skin", "neon")
        if sel_t not in unlocked_t:
            sel_t = "neon"

        upgrades = _sanitize_upgrades(raw.get("upgrades", {}))

        stats = _default_stats()
        raw_st = raw.get("stats", {})
        if isinstance(raw_st, dict):
            for k in stats:
                v = raw_st.get(k, 0)
                if isinstance(v, (int, float)):
                    stats[k] = max(0, int(v))
        stats["best_score"] = max(stats["best_score"], best_score)

        tasks = _sanitize_tasks(raw.get("tasks", []), stats.get("completed_tasks", 0))

        claimed_achs = []
        raw_ca = raw.get("claimed_achievements", [])
        if isinstance(raw_ca, list):
            for aid in raw_ca:
                if aid in ACHIEVEMENT_MAP and aid not in claimed_achs:
                    claimed_achs.append(aid)

        dbg("SAVE: Loaded save_data.json cleanly.")
        return {
            "best_score": best_score,
            "lumens": lumens,
            "lang": lang,
            "show_fps": show_fps,
            "volume": volume,
            "music_enabled": music_enabled,
            "shake_enabled": shake_enabled,
            "selected_player_skin": sel_p,
            "selected_arena_skin": sel_a,
            "selected_trail_skin": sel_t,
            "unlocked_player_skins": unlocked_p,
            "unlocked_arena_skins": unlocked_a,
            "unlocked_trail_skins": unlocked_t,
            "upgrades": upgrades,
            "stats": stats,
            "tasks": tasks,
            "claimed_achievements": claimed_achs,
        }
    except Exception as e:
        dbg(f"SAVE WARN: Corrupt save_data.json ({e}), falling back to defaults.")
        return default_data


def save_data(
    best_score,
    lang,
    show_fps,
    lumens=0,
    sel_player="cyan",
    sel_arena="cosmos",
    unlocked_player=None,
    unlocked_arena=None,
    sel_trail="neon",
    unlocked_trail=None,
    upgrades=None,
    stats=None,
    tasks=None,
    claimed_achievements=None,
    volume=None,
    music_enabled=None,
    shake_enabled=None,
):
    up = ["cyan"]
    if isinstance(unlocked_player, (list, tuple, set)):
        for sid in unlocked_player:
            if sid in PLAYER_SKIN_MAP and sid not in up:
                up.append(sid)

    ua = ["cosmos"]
    if isinstance(unlocked_arena, (list, tuple, set)):
        for sid in unlocked_arena:
            if sid in ARENA_SKIN_MAP and sid not in ua:
                ua.append(sid)

    ut = ["neon"]
    if isinstance(unlocked_trail, (list, tuple, set)):
        for sid in unlocked_trail:
            if sid in TRAIL_SKIN_MAP and sid not in ut:
                ut.append(sid)

    upg_clean = _sanitize_upgrades(upgrades)

    st_clean = _default_stats()
    if isinstance(stats, dict):
        for k in st_clean:
            v = stats.get(k, 0)
            if isinstance(v, (int, float)):
                st_clean[k] = max(0, int(v))
    st_clean["best_score"] = max(st_clean["best_score"], max(0, int(best_score)))

    tasks_clean = _sanitize_tasks(tasks, st_clean.get("completed_tasks", 0))

    ca_clean = []
    if isinstance(claimed_achievements, (list, tuple, set)):
        for aid in claimed_achievements:
            if aid in ACHIEVEMENT_MAP and aid not in ca_clean:
                ca_clean.append(aid)

    vol_val = _MASTER_VOLUME if volume is None else max(0.0, min(1.0, float(volume)))
    mus_val = _MUSIC_ENABLED if music_enabled is None else bool(music_enabled)
    shk_val = _SHAKE_ENABLED if shake_enabled is None else bool(shake_enabled)

    payload = {
        "best_score": max(0, int(best_score)),
        "lumens": max(0, int(lumens)),
        "lang": lang if lang in LOCALES else "ru",
        "show_fps": bool(show_fps),
        "volume": vol_val,
        "music_enabled": mus_val,
        "shake_enabled": shk_val,
        "selected_player_skin": sel_player if sel_player in up else "cyan",
        "selected_arena_skin": sel_arena if sel_arena in ua else "cosmos",
        "selected_trail_skin": sel_trail if sel_trail in ut else "neon",
        "unlocked_player_skins": up,
        "unlocked_arena_skins": ua,
        "unlocked_trail_skins": ut,
        "upgrades": upg_clean,
        "stats": st_clean,
        "tasks": tasks_clean,
        "claimed_achievements": ca_clean,
    }
    path = get_save_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
    except Exception as e:
        dbg(f"SAVE ERR: {e}")


def send_support_message_async(text, lang, best_score, lumens, sel_player, sel_arena, callback):
    def _worker():
        try:
            ps = _get_player_skin(sel_player)
            ar = _get_arena_skin(sel_arena)
            p_name = ps["name_ru"] if lang == "ru" else ps["name_en"]
            a_name = ar["name_ru"] if lang == "ru" else ar["name_en"]
            msg_body = (
                "🛠 НОВОЕ СООБЩЕНИЕ В ПОДДЕРЖКУ (NEON DODGE)\n"
                f"Язык: {lang.upper()} | Рекорд: {best_score} | Люмы: {lumens}\n"
                f"Пилот: {p_name} | Арена: {a_name}\n"
                "────────────────────────\n"
                f"{text}"
            )
            url = f"https://api.telegram.org/bot{SUPPORT_BOT_TOKEN}/sendMessage"
            data = urllib.parse.urlencode(
                {
                    "chat_id": SUPPORT_CHAT_ID,
                    "text": msg_body,
                }
            ).encode("utf-8")
            req = urllib.request.Request(url, data=data, method="POST")
            with urllib.request.urlopen(req, timeout=8) as resp:
                ok = resp.status == 200
            callback(bool(ok))
        except Exception as e:
            dbg(f"SUPPORT SEND ERR: {e}")
            callback(False)

    th = threading.Thread(target=_worker, daemon=True)
    th.start()


def _trim_cache(cache, limit, batch=256):
    if len(cache) > limit:
        for key in list(cache.keys())[:batch]:
            cache.pop(key, None)


def _midi_to_freq(midi_note):
    return 440.0 * (2.0 ** ((midi_note - 69) / 12.0))


def _make_arcade_music_track(sample_rate=22050, mood="calm", volume=0.14):
    bpm = 114.0 if mood != "slowmo" else 96.0
    step_dur = 60.0 / bpm / 2.0
    steps_per_bar = 8
    bars = 4
    total_steps = steps_per_bar * bars
    samples_per_step = max(1, int(sample_rate * step_dur))

    chords = (
        (57, 60, 64, 67),
        (53, 57, 60, 65),
        (60, 64, 67, 71),
        (55, 59, 62, 67),
    )
    bass_roots = (45, 41, 48, 43)
    melody = (
        69, None, 72, 74, 76, None, 74, 72,
        69, None, 65, 67, 69, None, 72, None,
        72, None, 76, 79, 77, None, 76, 74,
        71, None, 74, 76, 74, 71, 67, 69,
    )

    buf = array.array("h")
    lp = 0.0
    alpha = 0.085 if mood == "slowmo" else (0.17 if mood == "intense" else 0.13)

    ph_bass = 0.0
    ph_pad1 = 0.0
    ph_pad2 = 0.0
    ph_lead = 0.0
    ph_arp = 0.0

    for st in range(total_steps):
        bar_i = (st // steps_per_bar) % bars
        ch = chords[bar_i]
        f_bass = _midi_to_freq(bass_roots[bar_i])
        f_p1 = _midi_to_freq(ch[0])
        f_p2 = _midi_to_freq(ch[2])
        m_note = melody[st % len(melody)]
        f_lead = _midi_to_freq(m_note) if m_note else 0.0
        f_arp = _midi_to_freq(ch[st % len(ch)] + 12)

        for i in range(samples_per_step):
            p = i / max(1, samples_per_step)
            gate = min(1.0, i / max(1, sample_rate * 0.018)) * min(1.0, (samples_per_step - i) / max(1, sample_rate * 0.035))

            ph_bass += (2.0 * math.pi * f_bass) / sample_rate
            ph_pad1 += (2.0 * math.pi * f_p1) / sample_rate
            ph_pad2 += (2.0 * math.pi * f_p2) / sample_rate
            ph_arp += (2.0 * math.pi * f_arp) / sample_rate

            bass_v = 0.34 * (0.78 * math.sin(ph_bass) + 0.22 * math.sin(2.0 * ph_bass)) * gate
            pad_v = 0.14 * (math.sin(ph_pad1) + 0.65 * math.sin(ph_pad2))

            arp_env = max(0.0, 1.0 - p * 1.4) ** 1.6
            arp_tri = 2.0 * abs(2.0 * ((ph_arp / (2.0 * math.pi)) % 1.0) - 1.0) - 1.0
            arp_v = (0.11 if mood == "intense" else 0.075) * arp_tri * arp_env

            lead_v = 0.0
            if m_note:
                ph_lead += (2.0 * math.pi * f_lead) / sample_rate
                lead_tri = 2.0 * abs(2.0 * ((ph_lead / (2.0 * math.pi)) % 1.0) - 1.0) - 1.0
                lead_v = 0.16 * lead_tri * gate

            kick_v = 0.0
            if (st % 4 == 0) and i < int(sample_rate * 0.085):
                tk = i / max(1, sample_rate * 0.085)
                fk = 98.0 * ((1.0 - tk) ** 2) + 42.0
                kick_v = 0.20 * ((1.0 - tk) ** 2) * math.sin(2.0 * math.pi * fk * tk)

            raw_mix = bass_v + pad_v + arp_v + lead_v + kick_v
            lp += alpha * (raw_mix - lp)
            val = max(-0.88, min(0.88, lp))
            buf.append(int(val * volume * 32767))

    return pygame.mixer.Sound(buffer=buf.tobytes())

MUSIC_TRACKS = {}


def init_audio():
    global SOUNDS, MUSIC_SOUND, MUSIC_CHANNEL, _MUSIC_MOOD, MUSIC_TRACKS
    SOUNDS = {}
    MUSIC_SOUND = None
    MUSIC_CHANNEL = None
    _MUSIC_MOOD = None
    MUSIC_TRACKS = {}
    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)
        try:
            pygame.mixer.set_num_channels(8)
        except Exception:
            pass
        sample_rate = 22050

        def make_tone(freq_start, freq_end, duration, volume=0.16, wave_type="sine"):
            n_samples = max(1, int(sample_rate * duration))
            buf = array.array("h")
            phase = 0.0
            lp = 0.0
            for i in range(n_samples):
                p = i / max(1, n_samples - 1)
                env = (1.0 - p) ** 1.5
                freq = freq_start + (freq_end - freq_start) * p
                phase += (2.0 * math.pi * freq) / sample_rate
                if wave_type == "square":
                    val = 0.75 if math.sin(phase) >= 0 else -0.75
                elif wave_type == "saw":
                    val = 2.0 * ((phase / (2.0 * math.pi)) % 1.0) - 1.0
                else:
                    val = math.sin(phase)
                lp += 0.35 * (val - lp)
                sample = int(max(-32767, min(32767, lp * env * volume * 32767)))
                buf.append(sample)
            return pygame.mixer.Sound(buffer=buf.tobytes())

        SOUNDS["click"] = make_tone(520, 720, 0.05, volume=0.14, wave_type="sine")
        SOUNDS["bonus"] = make_tone(620, 1080, 0.11, volume=0.17, wave_type="sine")
        SOUNDS["powerup"] = make_tone(460, 1180, 0.16, volume=0.18, wave_type="sine")
        SOUNDS["dash"] = make_tone(300, 740, 0.08, volume=0.15, wave_type="sine")
        SOUNDS["shield_break"] = make_tone(380, 160, 0.15, volume=0.20, wave_type="saw")
        SOUNDS["hit"] = make_tone(180, 68, 0.22, volume=0.22, wave_type="saw")

        MUSIC_TRACKS = {
            "calm": _make_arcade_music_track(sample_rate=sample_rate, mood="calm", volume=0.55),
            "intense": _make_arcade_music_track(sample_rate=sample_rate, mood="intense", volume=0.55),
            "slowmo": _make_arcade_music_track(sample_rate=sample_rate, mood="slowmo", volume=0.55),
        }
        MUSIC_SOUND = MUSIC_TRACKS["calm"]
        _MUSIC_MOOD = "calm"
        try:
            MUSIC_CHANNEL = pygame.mixer.Channel(7)
        except Exception:
            MUSIC_CHANNEL = None
        dbg("AUDIO OK: Soft arcade synth music and SFX ready.")
    except Exception as e:
        SOUNDS = {}
        MUSIC_SOUND = None
        MUSIC_CHANNEL = None
        _MUSIC_MOOD = None
        MUSIC_TRACKS = {}
        dbg(f"AUDIO WARN: Disabled ({e})")


def set_audio_prefs(volume=None, music_enabled=None, shake_enabled=None):
    global _MASTER_VOLUME, _MUSIC_ENABLED, _SHAKE_ENABLED
    if volume is not None:
        _MASTER_VOLUME = max(0.0, min(1.0, float(volume)))
    if music_enabled is not None:
        _MUSIC_ENABLED = bool(music_enabled)
    if shake_enabled is not None:
        _SHAKE_ENABLED = bool(shake_enabled)

    for snd in SOUNDS.values():
        try:
            snd.set_volume(_MASTER_VOLUME)
        except Exception:
            pass
    if MUSIC_CHANNEL is not None:
        try:
            if not _MUSIC_ENABLED or _MASTER_VOLUME <= 0.001:
                MUSIC_CHANNEL.stop()
            else:
                MUSIC_CHANNEL.set_volume(_MASTER_VOLUME * 0.65)
                if MUSIC_SOUND is not None and not MUSIC_CHANNEL.get_busy():
                    MUSIC_CHANNEL.play(MUSIC_SOUND, loops=-1)
        except Exception:
            pass


def set_music_mood(mood="calm", volume=0.60):
    global MUSIC_SOUND, _MUSIC_MOOD
    if not _MUSIC_ENABLED or _MASTER_VOLUME <= 0.001:
        if MUSIC_CHANNEL is not None:
            try:
                MUSIC_CHANNEL.stop()
            except Exception:
                pass
        return
    if MUSIC_CHANNEL is None and MUSIC_SOUND is None:
        return
    try:
        if mood != _MUSIC_MOOD and mood in MUSIC_TRACKS:
            MUSIC_SOUND = MUSIC_TRACKS[mood]
            _MUSIC_MOOD = mood
            if MUSIC_CHANNEL is not None:
                MUSIC_CHANNEL.play(MUSIC_SOUND, loops=-1)
        start_background_music(volume=volume)
    except Exception:
        pass



def start_background_music(volume=0.60):
    if MUSIC_SOUND is None or not _MUSIC_ENABLED or _MASTER_VOLUME <= 0.001:
        return
    try:
        v = max(0.0, min(1.0, volume * _MASTER_VOLUME))
        if MUSIC_CHANNEL is not None:
            MUSIC_CHANNEL.set_volume(v)
            if not MUSIC_CHANNEL.get_busy() or MUSIC_CHANNEL.get_sound() is not MUSIC_SOUND:
                MUSIC_CHANNEL.play(MUSIC_SOUND, loops=-1)
        else:
            MUSIC_SOUND.set_volume(v)
            MUSIC_SOUND.play(loops=-1)
    except Exception:
        pass


def play_sound(name, pitch_mult=1.0):
    if _MASTER_VOLUME <= 0.001:
        return
    snd = SOUNDS.get(name)
    if snd is not None:
        try:
            snd.set_volume(_MASTER_VOLUME)
            snd.play()
        except Exception:
            pass


def ease_out_cubic(x):
    x = max(0.0, min(1.0, x))
    return 1.0 - (1.0 - x) ** 3


def ease_in_out_cubic(x):
    x = max(0.0, min(1.0, x))
    if x < 0.5:
        return 4.0 * x * x * x
    return 1.0 - ((-2.0 * x + 2.0) ** 3) / 2.0


def get_layout():
    if screen is None:
        return INIT_W, INIT_H, 1.0
    sw, sh = screen.get_size()
    sw = max(320, sw)
    sh = max(480, sh)
    scale = min(sw / 540.0, sh / 960.0)
    return sw, sh, scale


def find_font_path():
    candidates = [
        "/system/fonts/Roboto-Bold.ttf",
        "/system/fonts/NotoSans-Bold.ttf",
        "/system/fonts/DroidSans-Bold.ttf",
        "/system/fonts/Roboto-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return None


FONT_PATH = find_font_path()
_FONT_CACHE = {}
_TEXT_CACHE = {}
_ENEMY_TEX_CACHE = {}
_DASHER_TEX_CACHE = {}
_ZIGZAG_TEX_CACHE = {}
_HEAVY_TEX_CACHE = {}
_BONUS_TEX_CACHE = {}
_LUMEN_TEX_CACHE = {}
_LOGO_TEX_CACHE = {}
_BTN_TEX_CACHE = {}
_PANEL_TEX_CACHE = {}
_WRAP_CACHE = {}
_TIKTOK_IMG_RAW = None
_TIKTOK_IMG_LOADED = False
_TIKTOK_SCALED_CACHE = {}


def _get_tiktok_png_surface(target_px):
    global _TIKTOK_IMG_RAW, _TIKTOK_IMG_LOADED
    if not _TIKTOK_IMG_LOADED:
        _TIKTOK_IMG_LOADED = True
        p = _find_tiktok_png_path()
        if p:
            try:
                loaded = pygame.image.load(p)
                _TIKTOK_IMG_RAW = loaded.convert_alpha() if pygame.display.get_surface() is not None else loaded
                dbg(f"TIKTOK PNG: Loaded {p}")
            except Exception as e:
                _TIKTOK_IMG_RAW = None
                dbg(f"TIKTOK PNG ERR: {e}")
    if _TIKTOK_IMG_RAW is None:
        return None
    sz = max(16, int(round(target_px)))
    cached = _TIKTOK_SCALED_CACHE.get(sz)
    if cached is not None:
        return cached
    try:
        scaled_img = pygame.transform.smoothscale(_TIKTOK_IMG_RAW, (sz, sz))
        scaled_img = _to_display(scaled_img, alpha=True)
        _trim_cache(_TIKTOK_SCALED_CACHE, 32, 8)
        _TIKTOK_SCALED_CACHE[sz] = scaled_img
        return scaled_img
    except Exception:
        return None


def _safe_font(path, size):
    if path:
        try:
            return pygame.font.Font(path, size)
        except Exception:
            pass
    try:
        return pygame.font.Font(None, size)
    except Exception:
        return pygame.font.SysFont(None, size)


def get_font(base_size, scale):
    px = max(12, int(round(base_size * scale)))
    cached = _FONT_CACHE.get(px)
    if cached is not None:
        return cached
    f = None
    try:
        f = pygame.font.Font(None, px)
    except Exception:
        try:
            f = pygame.font.SysFont(None, px)
        except Exception:
            f = None
    _FONT_CACHE[px] = f
    return f



def get_fitted_font(text, base_size, scale, max_w, min_size=13):
    sz = float(base_size)
    while sz > min_size:
        f = get_font(sz, scale)
        if f.size(str(text))[0] <= max_w:
            return f
        sz -= 1.0
    return get_font(min_size, scale)


def get_cached_text(text, font, color):
    key = (text, id(font), color)
    surf = _TEXT_CACHE.get(key)
    if surf is None:
        try:
            surf = _to_display(font.render(text, True, color), alpha=True)
        except Exception:
            surf = _to_display(font.render(str(text).encode("ascii", "replace").decode("ascii"), True, color), alpha=True)
        _trim_cache(_TEXT_CACHE, 1024, 256)
        _TEXT_CACHE[key] = surf
    return surf


def draw_text(surface, text, font, color, x, y, center=True):
    img = get_cached_text(text, font, color)
    if center:
        surface.blit(img, (int(x) - img.get_width() // 2, int(y) - img.get_height() // 2))
    else:
        surface.blit(img, (int(x), int(y)))
    return img


def build_wrapped_lines(text, font, max_width):
    if not text:
        return []
    key = (text, id(font), int(max_width))
    cached = _WRAP_CACHE.get(key)
    if cached is not None:
        return cached

    words = text.split(" ")
    lines = []
    current = ""
    for word in words:
        test = f"{current} {word}".strip()
        if font.size(test)[0] <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)

    _trim_cache(_WRAP_CACHE, 256, 64)
    _WRAP_CACHE[key] = lines
    return lines


def draw_wrapped_cached(surface, lines, font, color, x, y, line_spacing=5):
    cy = y
    for line in lines:
        img = get_cached_text(line, font, color)
        surface.blit(img, (x, cy))
        cy += img.get_height() + line_spacing


def get_panel_surface(w, h, border_col, border_w, fill_col=None):
    base_fill = PANEL_COLOR if not isinstance(fill_col, (tuple, list)) else tuple(fill_col[:3])
    b_col = None if not isinstance(border_col, (tuple, list)) else tuple(border_col[:3])
    key = (int(w), int(h), b_col, int(border_w), base_fill)
    surf = _PANEL_TEX_CACHE.get(key)
    if surf is not None:
        return surf

    surf = pygame.Surface((max(1, int(w)), max(1, int(h))))
    surf.fill(base_fill)
    if b_col is not None and border_w > 0:
        _fill_rect_border(surf, surf.get_rect(), b_col, int(border_w))
    surf = _to_display(surf, alpha=False)

    _trim_cache(_PANEL_TEX_CACHE, 120, 30)
    _PANEL_TEX_CACHE[key] = surf
    return surf


def get_button_texture(w, h, fill_col, border_col, border_w, text, font, text_col):
    f_col = PANEL_COLOR if not isinstance(fill_col, (tuple, list)) else tuple(fill_col[:3])
    b_col = None if not isinstance(border_col, (tuple, list)) else tuple(border_col[:3])
    t_col = TEXT_COLOR if not isinstance(text_col, (tuple, list)) else tuple(text_col[:3])
    key = (int(w), int(h), f_col, b_col, int(border_w), str(text), id(font), t_col)
    surf = _BTN_TEX_CACHE.get(key)
    if surf is not None:
        return surf

    surf = pygame.Surface((max(1, int(w)), max(1, int(h))))
    surf.fill(f_col)
    if b_col is not None and border_w > 0:
        _fill_rect_border(surf, surf.get_rect(), b_col, int(border_w))

    txt = get_cached_text(str(text), font, t_col)
    surf.blit(txt, txt.get_rect(center=(int(w) // 2, int(h) // 2)))
    surf = _to_display(surf, alpha=False)

    _trim_cache(_BTN_TEX_CACHE, 180, 45)
    _BTN_TEX_CACHE[key] = surf
    return surf


def get_enemy_texture(side_px, kind="normal", phase="any"):
    s = max(16, int(round(side_px)))
    if kind == "dasher":
        cache = _DASHER_TEX_CACHE
        outer_col, inner_col, core_col = DASHER_COLOR, DASHER_INNER, (120, 22, 4)
    elif kind == "zigzag":
        cache = _ZIGZAG_TEX_CACHE
        outer_col, inner_col, core_col = ZIGZAG_COLOR, ZIGZAG_INNER, (95, 14, 65)
    elif kind == "heavy":
        cache = _HEAVY_TEX_CACHE
        outer_col, inner_col, core_col = HEAVY_COLOR, HEAVY_INNER, (80, 38, 5)
    else:
        cache = _ENEMY_TEX_CACHE
        outer_col, inner_col, core_col = ENEMY_COLOR, ENEMY_INNER, (95, 10, 30)

    if phase == "A":
        outer_col = PHASE_A_COL
        inner_col = (14, 48, 66)
    elif phase == "B":
        outer_col = PHASE_B_COL
        inner_col = (68, 16, 48)

    key = (s, phase)
    tex = cache.get(key)
    if tex is not None:
        return tex

    surf = pygame.Surface((s, s))
    surf.fill(inner_col)
    pad = max(4, s // 5)
    surf.fill(core_col, (pad, pad, s - pad * 2, s - pad * 2))
    border = max(2, s // 11)
    _fill_rect_border(surf, surf.get_rect(), outer_col, border)

    if kind == "dasher":
        arrow_w = max(4, s // 4)
        surf.fill(BONUS_COLOR, (s // 2 - arrow_w // 2, pad, arrow_w, s - pad * 2))
    elif kind == "zigzag":
        bar_h = max(3, s // 6)
        surf.fill(outer_col, (pad, s // 2 - bar_h // 2, s - pad * 2, bar_h))
    elif kind == "heavy":
        sq = max(6, s // 3)
        surf.fill(outer_col, (s // 2 - sq // 2, s // 2 - sq // 2, sq, sq))

    surf = _to_display(surf, alpha=False)
    _trim_cache(cache, 140, 35)
    cache[key] = surf
    return surf


def _make_alpha_surface(total):
    try:
        return pygame.Surface((total, total), pygame.SRCALPHA)
    except Exception:
        s = pygame.Surface((total, total))
        s.set_colorkey((0, 0, 0))
        return s


def get_bonus_texture(diam_px, kind="gold", bg_col=None):
    d = max(18, int(round(diam_px)))
    key = (d, kind)
    tex = _BONUS_TEX_CACHE.get(key)
    if tex is not None:
        return tex

    pad = max(4, d // 5)
    total = d + pad * 2
    surf = _make_alpha_surface(total)

    c = total // 2
    r_outer = d // 2
    if kind == "shield":
        glow, main_col, core_col = (25, 75, 130, 120), (*SHIELD_COLOR, 255), (190, 230, 255, 255)
    elif kind == "magnet":
        glow, main_col, core_col = (85, 25, 115, 120), (*MAGNET_COLOR, 255), (240, 180, 255, 255)
    elif kind == "slow":
        glow, main_col, core_col = (25, 95, 115, 120), (*SLOW_COLOR, 255), (210, 250, 255, 255)
    elif kind == "pulse":
        glow, main_col, core_col = (110, 35, 85, 120), (*PULSE_COLOR, 255), (255, 200, 240, 255)
    else:
        glow, main_col, core_col = (150, 95, 0, 120), (*BONUS_COLOR, 255), (255, 238, 120, 255)

    try:
        surf.fill(glow, (c - r_outer - pad // 2, c - r_outer - pad // 2, (r_outer + pad // 2) * 2, (r_outer + pad // 2) * 2))
        surf.fill(main_col, (c - r_outer, c - r_outer, r_outer * 2, r_outer * 2))
        inner_r = max(4, int(r_outer * 0.62))
        surf.fill(core_col, (c - inner_r, c - inner_r, inner_r * 2, inner_r * 2))
    except Exception:
        surf.fill(main_col[:3], (c - r_outer, c - r_outer, r_outer * 2, r_outer * 2))

    surf = _to_display(surf, alpha=True)
    _trim_cache(_BONUS_TEX_CACHE, 100, 25)
    _BONUS_TEX_CACHE[key] = surf
    return surf


def get_lumen_texture(diam_px, bg_col=None):
    d = max(18, int(round(diam_px)))
    key = (d, "alpha_crystal")
    tex = _LUMEN_TEX_CACHE.get(key)
    if tex is not None:
        return tex

    pad = max(4, d // 5)
    total = d + pad * 2
    surf = _make_alpha_surface(total)

    c = total // 2
    r = d // 2
    try:
        pygame.draw.polygon(
            surf,
            (60, 245, 185, 85),
            [(c, c - r - pad // 2), (c + r + pad // 2, c), (c, c + r + pad // 2), (c - r - pad // 2, c)],
        )
        pygame.draw.polygon(
            surf,
            (*LUMEN_COLOR, 255),
            [(c, c - r), (c + r, c), (c, c + r), (c - r, c)],
        )
        pygame.draw.polygon(
            surf,
            (20, 140, 110, 220),
            [(c, c), (c + r, c), (c, c + r)],
        )
        ir = max(4, int(r * 0.44))
        pygame.draw.polygon(
            surf,
            (*LUMEN_CORE, 255),
            [(c, c - ir), (c + ir, c), (c, c + ir), (c - ir, c)],
        )
    except Exception:
        surf.fill(LUMEN_COLOR, (c - r // 2, c - r // 2, r, r))

    surf = _to_display(surf, alpha=True)
    _trim_cache(_LUMEN_TEX_CACHE, 80, 20)
    _LUMEN_TEX_CACHE[key] = surf
    return surf


def _draw_skin_face_details(surface, rect, sk, look_x=0.0, dashing=False):
    s = rect.width
    style = sk.get("face_style", "visor")
    shift_x = int(round(max(-1.0, min(1.0, look_x)) * s * 0.09))
    vcx = rect.centerx + shift_x
    vcy = rect.centery - max(1, int(round(s * 0.04)))
    eye_col = BONUS_COLOR if dashing else sk["eye"]

    if style == "cyclops":
        outer_r = max(6, int(round(s * 0.23)))
        inner_r = max(3, int(round(s * 0.11)))
        surface.fill((245, 250, 255), (vcx - outer_r, vcy - outer_r, outer_r * 2, outer_r * 2))
        surface.fill(eye_col, (vcx - inner_r, vcy - inner_r, inner_r * 2, inner_r * 2))
        surface.fill((255, 255, 255), (vcx - inner_r, vcy - inner_r, max(2, inner_r), max(2, inner_r)))
        surface.fill(sk["frame"], (rect.left + max(2, s // 8), rect.top, max(6, s // 3), max(4, s // 8)))
    elif style == "glasses":
        gw = max(5, int(round(s * 0.24)))
        gh = max(4, int(round(s * 0.18)))
        dx = max(4, int(round(s * 0.17)))
        for side_sign in (-1, 1):
            gx = vcx + side_sign * dx
            surface.fill((235, 245, 255), (gx - gw // 2, vcy - gh // 2, gw, gh))
            _fill_rect_border(surface, pygame.Rect(gx - gw // 2, vcy - gh // 2, gw, gh), (20, 20, 24), max(2, s // 18))
            surface.fill(eye_col, (gx - max(2, gw // 5), vcy - max(2, gh // 5), max(3, gw // 2), max(3, gh // 2)))
        surface.fill((20, 20, 24), (vcx - dx // 2, vcy - max(1, s // 24), dx, max(2, s // 20)))
    elif style == "plea":
        er = max(5, int(round(s * 0.17)))
        dx = max(5, int(round(s * 0.18)))
        for side_sign in (-1, 1):
            ex = vcx + side_sign * dx
            surface.fill(eye_col, (ex - er, vcy - er, er * 2, er * 2))
            surface.fill((18, 22, 34), (ex - er // 2, vcy - er // 2, er, er))
            hl = max(2, er // 2)
            surface.fill((255, 255, 255), (ex - er + 1, vcy - er + 1, hl, hl))
        surface.fill((220, 50, 45), (vcx - max(2, s // 14), rect.bottom - max(5, s // 6), max(4, s // 7), max(4, s // 7)))
    elif style == "sith":
        visor_w = max(12, int(round(s * 0.72)))
        visor_h = max(5, int(round(s * 0.24)))
        surface.fill((24, 10, 14), (vcx - visor_w // 2, vcy - visor_h // 2, visor_w, visor_h))
        ew = max(4, int(round(s * 0.11)))
        eh = max(3, int(round(s * 0.08)))
        dx = max(4, int(round(s * 0.16)))
        surface.fill(eye_col, (vcx - dx - ew // 2, vcy - eh // 2, ew, eh))
        surface.fill(eye_col, (vcx + dx - ew // 2, vcy - eh // 2, ew, eh))
        sb_w = max(2, s // 16)
        surface.fill((255, 55, 75), (rect.right - sb_w, rect.top - max(6, s // 4), sb_w, s + max(6, s // 4)))
    elif style == "mask":
        mw = max(14, int(round(s * 0.76)))
        mh = max(8, int(round(s * 0.42)))
        surface.fill((24, 24, 30), (vcx - mw // 2, vcy - mh // 2 + max(1, s // 14), mw, mh))
        _fill_rect_border(surface, pygame.Rect(vcx - mw // 2, vcy - mh // 2 + max(1, s // 14), mw, mh), (235, 45, 55), max(2, s // 18))
        ew = max(4, int(round(s * 0.12)))
        eh = max(3, int(round(s * 0.10)))
        dx = max(4, int(round(s * 0.17)))
        surface.fill(eye_col, (vcx - dx - ew // 2, vcy - eh // 2 + max(1, s // 14), ew, eh))
        surface.fill(eye_col, (vcx + dx - ew // 2, vcy - eh // 2 + max(1, s // 14), ew, eh))
    else:
        visor_w = max(12, int(round(s * 0.74)))
        visor_h = max(6, int(round(s * 0.34)))
        surface.fill((16, 20, 36), (vcx - visor_w // 2, vcy - visor_h // 2, visor_w, visor_h))
        eye_w = max(4, int(round(s * 0.12)))
        eye_h = max(4, int(round(s * 0.13)))
        eye_dx = max(4, int(round(s * 0.17)))
        ey = vcy - eye_h // 2
        surface.fill(eye_col, (vcx - eye_dx - eye_w // 2, ey, eye_w, eye_h))
        surface.fill(eye_col, (vcx + eye_dx - eye_w // 2, ey, eye_w, eye_h))


def _draw_radiant_halo(surface, ix, iy, half_s, glow_pad, t, scale):
    pulse = 0.65 + 0.35 * math.sin(t * 7.5) if ANIMATE_UI else 0.85
    halo_pad = int(round((glow_pad + 6 * pulse) * scale))
    halo_rect = pygame.Rect(ix - half_s - halo_pad, iy - half_s - halo_pad, (half_s + halo_pad) * 2, (half_s + halo_pad) * 2)
    _fill_rect_border(surface, halo_rect, (255, 225, 70), max(2, int(round(3 * scale))))
    ray_len = int(round((8 + 5 * pulse) * scale))
    ray_w = max(2, int(round(2 * scale)))
    surface.fill((255, 245, 140), (ix - ray_w // 2, halo_rect.top - ray_len, ray_w, ray_len))
    surface.fill((255, 245, 140), (ix - ray_w // 2, halo_rect.bottom, ray_w, ray_len))
    surface.fill((255, 245, 140), (halo_rect.left - ray_len, iy - ray_w // 2, ray_len, ray_w))
    surface.fill((255, 245, 140), (halo_rect.right, iy - ray_w // 2, ray_len, ray_w))


class TrailNode:
    def __init__(self):
        self.active = False
        self.nx = 0.5
        self.ny = 0.84
        self.side = 40
        self.life = 0.0
        self.max_life = 0.22
        self.color = PLAYER_COLOR
        self.style = "ghost"

    def spawn(self, nx, ny, side, color, style="ghost", life=0.22):
        self.active = True
        self.nx = float(nx)
        self.ny = float(ny)
        self.side = int(side)
        self.color = color
        self.style = style
        self.life = float(life)
        self.max_life = max(0.01, float(life))

    def update(self, dt):
        if self.active:
            self.life -= dt
            if self.life <= 0.0:
                self.active = False

    def draw(self, surface, sw, sh):
        if not self.active:
            return
        ratio = max(0.0, self.life / self.max_life)
        cx = int(self.nx * sw)
        cy = int(self.ny * sh)
        if self.style == "sparks":
            r = max(2, int(self.side * 0.14 * ratio))
            surface.fill(self.color, (cx - r, cy - r, r * 2, r * 2))
        elif self.style == "pixel":
            s = max(4, int(self.side * 0.45 * ratio))
            surface.fill(self.color, (cx - s // 2, cy - s // 2, s, s))
        else:
            s = max(8, int(self.side * (0.45 + 0.45 * ratio)))
            bw = max(2, int(s * 0.14))
            _fill_rect_border(surface, pygame.Rect(cx - s // 2, cy - s // 2, s, s), self.color, bw)


class Particle:
    def __init__(self, nx=0.0, ny=0.0, vx=0.0, vy=0.0, color=PLAYER_COLOR, radius=4.0, life=0.0):
        self.reset(nx, ny, vx, vy, color, radius, life)

    def reset(self, nx, ny, vx, vy, color, radius, life):
        self.nx = float(nx)
        self.ny = float(ny)
        self.vx = float(vx)
        self.vy = float(vy)
        self.color = color
        self.radius = float(radius)
        self.life = float(life)
        self.max_life = max(0.01, float(life))

    @property
    def alive(self):
        return self.life > 0.0

    def update(self, dt):
        if self.life <= 0.0:
            return
        self.nx += self.vx * dt
        self.ny += self.vy * dt
        self.life -= dt
        if self.nx < 0.04:
            self.nx = 0.04
            self.vx = abs(self.vx)
        elif self.nx > 0.96:
            self.nx = 0.96
            self.vx = -abs(self.vx)

    def draw(self, surface, sw, sh, scale, fast_rect=True):
        if self.life <= 0.0:
            return
        ratio = max(0.25, self.life / self.max_life)
        r = max(2, int(round(self.radius * ratio * scale)))
        px = int(self.nx * sw)
        py = int(self.ny * sh)
        s = r * 2
        surface.fill(self.color, (px - r, py - r, s, s))


class PulseRing:
    def __init__(self, nx=0.0, ny=0.0, color=BONUS_COLOR, max_r=36.0, duration=0.28, active=False):
        self.reset(nx, ny, color, max_r, duration, active)

    def reset(self, nx, ny, color, max_r, duration=0.28, active=True):
        self.nx = float(nx)
        self.ny = float(ny)
        self.color = color
        self.max_r = float(max_r)
        self.duration = max(0.01, float(duration))
        self.timer = 0.0 if active else self.duration

    def update(self, dt):
        if self.timer < self.duration:
            self.timer += dt

    @property
    def alive(self):
        return self.timer < self.duration

    def draw(self, surface, sw, sh, scale):
        if not self.alive:
            return
        p = self.timer / self.duration
        r = max(4, int(round((6.0 + (self.max_r - 6.0) * p) * scale)))
        w = max(1, int(round(2.0 * (1.0 - p) * scale)))
        x0 = int(self.nx * sw) - r
        y0 = int(self.ny * sh) - r
        side = r * 2
        _fill_rect_border(surface, pygame.Rect(x0, y0, side, side), self.color, w)


class FloatingTag:
    def __init__(self, nx=0.0, ny=0.0, text="", color=TEXT_COLOR, font=None, life=0.0):
        self.nx = float(nx)
        self.ny = float(ny)
        self.img = None
        self.hw = 0
        self.hh = 0
        self.life = float(life)
        self._key = None
        if font is not None and text:
            self.reset(nx, ny, text, color, font, life)

    def reset(self, nx, ny, text, color, font, life=0.7):
        self.nx = float(nx)
        self.ny = float(ny)
        key = (text, id(font), color)
        if key != self._key or self.img is None:
            self.img = get_cached_text(text, font, color)
            self.hw = self.img.get_width() // 2
            self.hh = self.img.get_height() // 2
            self._key = key
        self.life = float(life)

    def update(self, dt):
        if self.life > 0.0:
            self.ny -= 0.16 * dt
            self.life -= dt

    @property
    def alive(self):
        return self.life > 0.0

    def draw(self, surface, sw, sh):
        if not self.alive or self.img is None:
            return
        surface.blit(self.img, (int(self.nx * sw) - self.hw, int(self.ny * sh) - self.hh))


def spawn_burst(particles, nx, ny, color, count=6, speed=0.45, radius=5.2, life=0.34, max_pool=12):
    spawned = 0
    for p in particles:
        if not p.alive:
            ang = random.uniform(0.0, math.tau)
            spd = random.uniform(speed * 0.45, speed)
            p.reset(
                nx,
                ny,
                math.cos(ang) * spd,
                math.sin(ang) * spd,
                color,
                random.uniform(radius * 0.75, radius * 1.15),
                random.uniform(life * 0.75, life * 1.1),
            )
            spawned += 1
            if spawned >= count:
                return
    for _ in range(count - spawned):
        if len(particles) >= max_pool:
            break
        ang = random.uniform(0.0, math.tau)
        spd = random.uniform(speed * 0.45, speed)
        particles.append(
            Particle(
                nx,
                ny,
                math.cos(ang) * spd,
                math.sin(ang) * spd,
                color,
                random.uniform(radius * 0.75, radius * 1.15),
                random.uniform(life * 0.75, life * 1.1),
            )
        )


def draw_hero_character(surface, cx, cy, base_size, t, scale, talking=False, skin=None, has_shield=False):
    sk = _get_player_skin(skin["id"] if isinstance(skin, dict) else skin)
    s = max(24, int(round(base_size * scale)))
    bob = int(math.sin(t * 4.5) * (s * 0.06)) if ANIMATE_UI else 0
    ix = int(cx)
    iy = int(cy) + bob

    glow_pad = max(4, int(round(6 * scale)))
    half_s = s // 2
    glow_half = half_s + glow_pad // 2
    surface.fill(sk["glow"], (ix - glow_half, iy - glow_half, glow_half * 2, glow_half * 2))
    if sk.get("radiant"):
        _draw_radiant_halo(surface, ix, iy, half_s, glow_pad, t, scale)
    hero_rect = pygame.Rect(ix - half_s, iy - half_s, s, s)
    surface.fill(sk["body"], hero_rect)
    _draw_skin_face_details(surface, hero_rect, sk, look_x=(math.sin(t * 2.6) if ANIMATE_UI else 0.0), dashing=False)

    body_top = iy - half_s
    ant_y = body_top - max(6, int(s * 0.16))
    ant_w = max(2, int(round(2 * scale)))
    surface.fill(TEXT_COLOR, (ix - ant_w // 2, ant_y, ant_w, body_top - ant_y))
    ant_r = max(3, int(s * 0.07))
    pulse_col = BONUS_COLOR if (talking or (ANIMATE_UI and math.sin(t * 6.0) > 0.35)) else sk["body"]
    surface.fill(pulse_col, (ix - ant_r, ant_y - ant_r, ant_r * 2, ant_r * 2))

    if has_shield:
        pad = max(4, int(round(6 * scale)))
        sb = max(2, int(round(3 * scale)))
        _fill_rect_border(surface, pygame.Rect(ix - half_s - pad, iy - half_s - pad, s + pad * 2, s + pad * 2), SHIELD_COLOR, sb)


def draw_game_player_face(surface, rect, look_x=0.0, has_shield=False, dashing=False, skin=None, phase=None, t=0.0):
    sk = _get_player_skin(skin["id"] if isinstance(skin, dict) else skin)
    s = rect.width
    b = max(1, s // 22)
    if sk.get("radiant"):
        _draw_radiant_halo(surface, rect.centerx, rect.centery, s // 2, max(4, s // 8), t, max(0.75, s / 48.0))
    if phase == "A":
        frame_col = PHASE_A_COL
    elif phase == "B":
        frame_col = PHASE_B_COL
    else:
        frame_col = SHIELD_COLOR if has_shield else ((255, 255, 255) if dashing else sk["frame"])
    _fill_rect_border(surface, rect, frame_col, b)
    _draw_skin_face_details(surface, rect, sk, look_x=look_x, dashing=dashing)

    if has_shield:
        pad = max(3, b * 2)
        sb = max(2, b)
        _fill_rect_border(surface, rect.inflate(pad * 2, pad * 2), SHIELD_COLOR, sb)


def get_cached_logo_base(box_w, box_h, scale, arena=None):
    ar = _get_arena_skin(arena["id"] if isinstance(arena, dict) else arena)
    key = (box_w, box_h, round(scale, 2), ar["id"])
    cached = _LOGO_TEX_CACHE.get(key)
    if cached is not None:
        return cached

    pad = max(4, int(round(6 * scale)))
    total_w = box_w + pad * 2
    total_h = box_h + pad * 2
    surf = pygame.Surface((total_w, total_h))
    surf.fill(ar["bg"])

    logo_rect = pygame.Rect(pad, pad, box_w, box_h)
    bw = max(2, int(round(2 * scale)))
    surf.fill(ar["border"], logo_rect.inflate(pad, pad))
    surf.fill(ar["panel"], logo_rect)
    _fill_rect_border(surf, logo_rect, PLAYER_COLOR, bw)

    f_title = get_fitted_font("NEON DODGE", 40, scale, box_w - int(24 * scale))
    f_sub = get_fitted_font("AKKLY TEAM", 17, scale, box_w - int(24 * scale))
    draw_text(surf, "NEON DODGE", f_title, PLAYER_COLOR, logo_rect.centerx, logo_rect.top + int(98 * scale))
    draw_text(surf, "AKKLY TEAM", f_sub, BONUS_COLOR, logo_rect.centerx, logo_rect.top + int(136 * scale))

    surf = _to_display(surf, alpha=False)
    _trim_cache(_LOGO_TEX_CACHE, 32, 8)
    _LOGO_TEX_CACHE[key] = (surf, pad, bw)
    return _LOGO_TEX_CACHE[key]


def draw_branded_logo(surface, cx, cy, max_w, max_h, scale, t=0.0, player_skin=None, arena_skin=None):
    box_w = min(max(220, int(round(430 * scale))), int(max_w))
    box_h = min(max(122, int(round(176 * scale))), int(max_h))
    float_y = int(round(math.sin(t * 3.2) * 3 * scale)) if ANIMATE_UI else 0

    base_surf, pad, bw = get_cached_logo_base(box_w, box_h, scale, arena=arena_skin)
    rect = base_surf.get_rect(center=(int(cx), int(cy) + float_y))
    surface.blit(base_surf, rect)

    inner_left = rect.left + pad
    inner_top = rect.top + pad
    inner_bottom = inner_top + box_h

    accent_w = max(16, int(round(36 * scale)))
    travel = int(round((0.5 + 0.5 * math.sin(t * 3.5)) * max(8, box_w - accent_w - bw * 6))) if ANIMATE_UI else 0
    surface.fill(BONUS_COLOR, (inner_left + bw * 3 + travel, inner_top + bw * 2, accent_w, bw))
    surface.fill(ENEMY_COLOR, (inner_left + box_w - bw * 3 - accent_w - travel, inner_bottom - bw * 3, accent_w, bw))

    icon_y = inner_top + int(36 * scale)
    draw_hero_character(surface, rect.centerx, icon_y, 32.0, t, scale, talking=False, skin=player_skin)
    return rect


class FpsTracker:
    def __init__(self, cap_fps=True, min_fps_floor=60):
        self.cap_fps = cap_fps
        self.min_fps_floor = min_fps_floor
        self.frames = 0
        self.elapsed = 0.0
        self.display_fps = max(TARGET_FPS, min_fps_floor)
        self._now = time.perf_counter()

    def tick(self):
        if self.cap_fps and clock is not None:
            try:
                clock.tick(TARGET_FPS)
            except Exception:
                pass
        now = time.perf_counter()
        raw_dt = now - self._now
        self._now = now
        safe_raw = max(0.0005, min(0.1, raw_dt))
        dt = min(0.05, safe_raw)

        self.frames += 1
        self.elapsed += safe_raw
        if self.elapsed >= 0.25:
            measured = self.frames / self.elapsed
            if self.min_fps_floor > 0 and measured < self.min_fps_floor:
                measured = float(self.min_fps_floor)
            self.display_fps = max(self.min_fps_floor, int(round(measured)))
            self.frames = 0
            self.elapsed = 0.0
        return dt

    def draw(self, surface, enabled, sw, scale):
        if not enabled:
            return None
        shown_fps = max(self.min_fps_floor, self.display_fps)
        f_fps = get_font(17, scale)
        col = BONUS_COLOR if shown_fps >= 60 else (DASHER_COLOR if shown_fps >= 45 else ENEMY_COLOR)
        img = get_cached_text(f"FPS: {shown_fps}", f_fps, col)
        pad = int(12 * scale)
        rect = img.get_rect(topright=(sw - pad, pad))
        box = rect.inflate(int(8 * scale), int(4 * scale))
        surface.fill(PANEL_COLOR, box)
        surface.blit(img, rect)
        return box


def make_stars(count=8):
    return [[random.random(), random.random(), random.uniform(1.5, 3.0)] for _ in range(count)]


def draw_stars(surface, stars, dt, sw, sh, scale, speed_mult=0.6, streak=False, arena=None):
    ar = _get_arena_skin(arena["id"] if isinstance(arena, dict) else arena)
    star_col = ar["star"]
    if ar["id"] == "matrix":
        line_col = (14, 48, 40)
        for gx in (0.2, 0.4, 0.6, 0.8):
            surface.fill(line_col, (int(gx * sw), 0, max(1, int(round(1 * scale))), sh))
    elif ar["id"] == "sunset":
        line_col = (52, 22, 54)
        for gx in (0.15, 0.85):
            surface.fill(line_col, (int(gx * sw), 0, max(2, int(round(2 * scale))), sh))
    elif ar["id"] == "supernova":
        border_w = max(2, int(round(2 * scale)))
        surface.fill(ar["border"], (0, 0, sw, border_w))
        surface.fill(ar["border"], (0, sh - border_w, sw, border_w))

    step = 0.14 * speed_mult * dt
    for st in stars:
        if ANIMATE_UI:
            st[1] += st[2] * step
            if st[1] > 1.0:
                st[0] = random.random()
                st[1] = 0.0
        sr = max(1, int(round(st[2] * scale)))
        sx = int(st[0] * sw)
        sy = int(st[1] * sh)
        if streak and speed_mult > 1.05:
            streak_h = max(sr * 2, int(round(min(22, speed_mult * 5.0) * scale)))
            surface.fill(star_col, (sx, sy - streak_h // 2, max(1, sr), streak_h))
        else:
            surface.fill(star_col, (sx, sy, sr * 2, sr * 2))


def _recycle_particle(p):
    p.reset(
        random.uniform(0.1, 0.9),
        1.02,
        random.uniform(-0.06, 0.06),
        random.uniform(-0.22, -0.10),
        p.color,
        p.radius,
        random.uniform(1.6, 2.8),
    )


def _get_task_progress_val(task_obj, stats):
    kind = task_obj.get("kind")
    if kind == "games":
        return stats.get("games", 0)
    if kind == "score_total":
        return stats.get("total_score", 0)
    if kind == "bonuses":
        return stats.get("bonuses_collected", 0)
    if kind == "lumens_run":
        return stats.get("lumens_collected", 0)
    if kind == "phase_switches":
        return stats.get("phase_switches", 0)
    if kind == "near_misses":
        return stats.get("near_misses", 0)
    if kind == "overdrives":
        return stats.get("overdrives", 0)
    if kind == "survival_sec":
        return stats.get("survival_sec", 0)
    return 0


def _count_claimable_tasks(tasks, stats):
    if not isinstance(tasks, list) or not isinstance(stats, dict):
        return 0
    cnt = 0
    for t_obj in tasks[:5]:
        if _get_task_progress_val(t_obj, stats) >= int(t_obj.get("target", 1)):
            cnt += 1
    return cnt


def _is_ach_unlocked(ach, stats):
    st_key = ach.get("stat")
    val = stats.get(st_key, 0) if isinstance(stats, dict) else 0
    return val >= int(ach.get("target", 1))


def _count_claimable_achievements(stats, claimed_achs):
    claimed_set = set(claimed_achs) if isinstance(claimed_achs, list) else set()
    cnt = 0
    for ach in ACHIEVEMENTS:
        if ach["id"] not in claimed_set and _is_ach_unlocked(ach, stats):
            cnt += 1
    return cnt


def _reward_label(rew, lang, loc):
    rtype = rew.get("type", "lumens")
    if rtype == "lumens":
        return loc["reward_lum"].format(n=rew.get("amount", 10))
    sid = rew.get("id", "")
    if rtype == "skin":
        sk = _get_player_skin(sid)
        nm = sk["name_ru"] if lang == "ru" else sk["name_en"]
        return loc["reward_skin"].format(n=nm)
    if rtype == "arena":
        ar = _get_arena_skin(sid)
        nm = ar["name_ru"] if lang == "ru" else ar["name_en"]
        return loc["reward_arena"].format(n=nm)
    if rtype == "trail":
        tr = _get_trail_skin(sid)
        nm = tr["name_ru"] if lang == "ru" else tr["name_en"]
        return loc["reward_trail"].format(n=nm)
    return ""


def get_menu_buttons(sw, sh, scale):
    btn_w = min(sw - int(48 * scale), int(384 * scale))
    btn_x = (sw - btn_w) // 2
    gap = int(5 * scale)
    play_btn = pygame.Rect(btn_x, int(sh * 0.395), btn_w, int(44 * scale))

    half_w = (btn_w - gap) // 2
    mid_h = int(36 * scale)
    tasks_btn = pygame.Rect(btn_x, play_btn.bottom + gap, half_w, mid_h)
    ach_btn = pygame.Rect(btn_x + half_w + gap, play_btn.bottom + gap, half_w, mid_h)

    chests_btn = pygame.Rect(btn_x, tasks_btn.bottom + gap, half_w, mid_h)
    shop_btn = pygame.Rect(btn_x + half_w + gap, tasks_btn.bottom + gap, half_w, mid_h)

    tut_btn = pygame.Rect(btn_x, chests_btn.bottom + gap, half_w, mid_h)
    set_btn = pygame.Rect(btn_x + half_w + gap, chests_btn.bottom + gap, half_w, mid_h)

    guide_w = int(124 * scale)
    sup_btn = pygame.Rect(btn_x, tut_btn.bottom + gap, btn_w - guide_w - gap, int(36 * scale))
    guide_btn = pygame.Rect(sup_btn.right + gap, tut_btn.bottom + gap, guide_w, int(36 * scale))
    return play_btn, tasks_btn, ach_btn, chests_btn, shop_btn, tut_btn, set_btn, sup_btn, guide_btn


def get_mode_perk_rects(sw, sh, scale):
    card_w = min(sw - int(40 * scale), int(460 * scale))
    card_x = (sw - card_w) // 2
    gap = int(8 * scale)
    m_w = (card_w - gap * 2) // 3
    m_h = int(34 * scale)
    m_y = int(sh * 0.295)
    mode_rects = [
        ("solo", pygame.Rect(card_x, m_y, m_w, m_h)),
        ("coop", pygame.Rect(card_x + m_w + gap, m_y, m_w, m_h)),
        ("vs", pygame.Rect(card_x + (m_w + gap) * 2, m_y, m_w, m_h)),
    ]
    perk_rect = pygame.Rect(card_x, m_y + m_h + int(6 * scale), card_w, int(30 * scale))
    return mode_rects, perk_rect


def draw_menu_buttons_and_best(
    surface,
    sw,
    sh,
    scale,
    loc,
    best_score,
    lumens,
    offset_y=0,
    sway_x=0,
    game_mode="solo",
    perk_idx=0,
    claimable_tasks=0,
    claimable_achs=0,
    guide_mode=False,
):
    play_btn, tasks_btn, ach_btn, chests_btn, shop_btn, tut_btn, set_btn, sup_btn, guide_btn = get_menu_buttons(sw, sh, scale)
    mode_rects, perk_rect = get_mode_perk_rects(sw, sh, scale)

    f_main = get_font(22, scale)
    f_sub_btn = get_font(15, scale)
    f_small = get_font(19, scale)
    f_tag = get_font(14, scale)
    border_w = max(2, int(round(2 * scale)))

    p_rect = play_btn.move(sway_x, offset_y)
    tk_rect = tasks_btn.move(-sway_x, offset_y)
    ac_rect = ach_btn.move(sway_x, offset_y)
    ch_rect = chests_btn.move(-sway_x, offset_y)
    sh_rect = shop_btn.move(sway_x, offset_y)
    t_rect = tut_btn.move(-sway_x, offset_y)
    s_rect = set_btn.move(sway_x, offset_y)
    sp_rect = sup_btn.move(-sway_x, offset_y)
    gd_rect = guide_btn.move(sway_x, offset_y)

    mode_labels = {"solo": loc["mode_1p"], "coop": loc["mode_2p_coop"], "vs": loc["mode_2p_vs"]}
    for m_key, m_rect in mode_rects:
        mr = m_rect.move(0, offset_y)
        active = game_mode == m_key
        m_tex = get_button_texture(
            mr.width,
            mr.height,
            BONUS_COLOR if active else PANEL_COLOR,
            BONUS_COLOR if active else PANEL_BORDER,
            border_w,
            mode_labels[m_key],
            f_tag,
            BG_COLOR if active else TEXT_COLOR,
        )
        surface.blit(m_tex, mr)

    pk = RUN_PERKS[perk_idx % len(RUN_PERKS)]
    pk_lbl = pk["ru"] if loc is LOCALES["ru"] else pk["en"]
    pr = perk_rect.move(0, offset_y)
    pk_tex = get_button_texture(
        pr.width,
        pr.height,
        PANEL_COLOR,
        LUMEN_COLOR if perk_idx > 0 else PANEL_BORDER,
        border_w,
        pk_lbl,
        f_tag,
        LUMEN_COLOR if perk_idx > 0 else DIM_TEXT,
    )
    surface.blit(pk_tex, pr)

    tk_lbl = f"{loc['tasks']} ({claimable_tasks})" if claimable_tasks > 0 else loc["tasks"]
    ac_lbl = f"{loc['achievements']} ({claimable_achs})" if claimable_achs > 0 else loc["achievements"]

    play_tex = get_button_texture(p_rect.width, p_rect.height, PLAYER_COLOR, None, 0, loc["play"], f_main, BG_COLOR)
    tasks_tex = get_button_texture(tk_rect.width, tk_rect.height, PANEL_COLOR, BONUS_COLOR if claimable_tasks > 0 else PANEL_BORDER, border_w, tk_lbl, f_sub_btn, BONUS_COLOR if claimable_tasks > 0 else TEXT_COLOR)
    ach_tex = get_button_texture(ac_rect.width, ac_rect.height, PANEL_COLOR, LUMEN_COLOR if claimable_achs > 0 else PANEL_BORDER, border_w, ac_lbl, f_sub_btn, LUMEN_COLOR if claimable_achs > 0 else TEXT_COLOR)
    chests_tex = get_button_texture(ch_rect.width, ch_rect.height, PANEL_COLOR, BONUS_COLOR, border_w, loc["chests"], f_sub_btn, BONUS_COLOR)
    shop_tex = get_button_texture(sh_rect.width, sh_rect.height, PANEL_COLOR, LUMEN_COLOR, border_w, loc["shop"], f_sub_btn, LUMEN_COLOR)
    tut_tex = get_button_texture(t_rect.width, t_rect.height, PANEL_COLOR, PANEL_BORDER, border_w, loc["tutorial"], f_sub_btn, TEXT_COLOR)
    set_tex = get_button_texture(s_rect.width, s_rect.height, PANEL_COLOR, PANEL_BORDER, border_w, loc["settings"], f_sub_btn, TEXT_COLOR)
    sup_tex = get_button_texture(sp_rect.width, sp_rect.height, PANEL_COLOR, GUIDE_COLOR, border_w, loc["support"], f_tag, GUIDE_COLOR)
    gd_tex = get_button_texture(gd_rect.width, gd_rect.height, BONUS_COLOR if guide_mode else PANEL_COLOR, BONUS_COLOR, border_w, loc["guide_btn"], f_tag, BG_COLOR if guide_mode else BONUS_COLOR)

    surface.blit(play_tex, p_rect)
    surface.blit(tasks_tex, tk_rect)
    surface.blit(ach_tex, ac_rect)
    surface.blit(chests_tex, ch_rect)
    surface.blit(shop_tex, sh_rect)
    surface.blit(tut_tex, t_rect)
    surface.blit(set_tex, s_rect)
    surface.blit(sup_tex, sp_rect)
    surface.blit(gd_tex, gd_rect)

    stats_top = sp_rect.bottom + int(12 * scale)
    lum_str = f"{lumens} {loc['lumens']}"
    best_str = f"{loc['best_score']}: {best_score}"
    draw_text(surface, lum_str, f_small, LUMEN_COLOR, sw // 2, stats_top + f_small.get_height() // 2)
    draw_text(surface, best_str, f_small, BONUS_COLOR, sw // 2, stats_top + f_small.get_height() + int(10 * scale) + f_small.get_height() // 2)


def _build_chest_reel_entries(lang, loc_now, win_entry):
    pool = []
    for lum_amt in (25, 45, 70, 100):
        pool.append({
            "kind": "lumens",
            "id": f"lum_{lum_amt}",
            "amount": lum_amt,
            "title": f"+{lum_amt} {loc_now['lumens']}",
            "sub": loc_now["lumens"],
            "color": BONUS_COLOR,
        })
    for sid in CHEST_EXCLUSIVE_SKINS:
        sk_d = _get_player_skin(sid)
        nm = sk_d["name_ru"] if lang == "ru" else sk_d["name_en"]
        pool.append({
            "kind": "skin",
            "id": sid,
            "title": nm,
            "sub": loc_now["tab_player"],
            "color": PLAYER_COLOR,
        })
    for aid in CHEST_EXCLUSIVE_ARENAS:
        ar_d = _get_arena_skin(aid)
        nm = ar_d["name_ru"] if lang == "ru" else ar_d["name_en"]
        pool.append({
            "kind": "arena",
            "id": aid,
            "title": nm,
            "sub": loc_now["tab_arena"],
            "color": GUIDE_COLOR,
        })
    for tid in CHEST_EXCLUSIVE_TRAILS:
        tr_d = _get_trail_skin(tid)
        nm = tr_d["name_ru"] if lang == "ru" else tr_d["name_en"]
        pool.append({
            "kind": "trail",
            "id": tid,
            "title": nm,
            "sub": loc_now["tab_trail"],
            "color": LUMEN_COLOR,
        })

    total_slots = 34
    win_idx = 26
    reel = [random.choice(pool) for _ in range(total_slots)]
    reel[win_idx] = win_entry
    return reel, win_idx


def run_chests_screen(
    fps_tracker,
    lang,
    show_fps,
    best_score,
    lumens,
    sel_player,
    sel_arena,
    unlocked_player,
    unlocked_arena,
    sel_trail,
    unlocked_trail,
    upgrades,
    stats,
    tasks,
    claimed_achievements,
    stars=None,
):
    dbg("CHESTS: Entering upgrader-style lumen chest spinner.")
    set_music_mood("calm", volume=0.45)
    ar = _get_arena_skin(sel_arena)
    c_stars = stars if isinstance(stars, list) and len(stars) > 0 else make_stars(6)

    up_list = list(unlocked_player) if isinstance(unlocked_player, list) else ["cyan"]
    ua_list = list(unlocked_arena) if isinstance(unlocked_arena, list) else ["cosmos"]
    ut_list = list(unlocked_trail) if isinstance(unlocked_trail, list) else ["neon"]
    st_map = dict(_default_stats())
    if isinstance(stats, dict):
        st_map.update(stats)

    last_drop_title = ""
    last_drop_sub = ""
    last_drop_col = BONUS_COLOR
    t = 0.0

    spinning = False
    spin_timer = 0.0
    spin_duration = 2.6
    spin_start_offset = 0.0
    spin_target_offset = 0.0
    spin_offset = 0.0
    reel_items = []
    pending_reward = None

    def _persist():
        save_data(
            best_score,
            lang,
            show_fps,
            lumens,
            sel_player,
            sel_arena,
            up_list,
            ua_list,
            sel_trail=sel_trail,
            unlocked_trail=ut_list,
            upgrades=upgrades,
            stats=st_map,
            tasks=tasks,
            claimed_achievements=claimed_achievements,
        )

    def _finish_spin(sw_v, slot_w_v, gap_v):
        nonlocal lumens, sel_player, sel_arena, sel_trail, ar, last_drop_title, last_drop_sub, last_drop_col, spinning, pending_reward
        spinning = False
        loc_now = LOCALES.get(lang, LOCALES["ru"])
        rew = pending_reward
        pending_reward = None
        if not rew:
            return

        play_sound("bonus")
        kind_r = rew["kind"]
        if kind_r == "skin":
            item_id = rew["id"]
            if item_id not in up_list:
                up_list.append(item_id)
            sel_player = item_id
            last_drop_title = loc_now["reward_skin"].format(n=rew["title"])
            last_drop_sub = loc_now["equipped"]
            last_drop_col = PLAYER_COLOR
        elif kind_r == "arena":
            item_id = rew["id"]
            if item_id not in ua_list:
                ua_list.append(item_id)
            sel_arena = item_id
            ar = _get_arena_skin(item_id)
            last_drop_title = loc_now["reward_arena"].format(n=rew["title"])
            last_drop_sub = loc_now["equipped"]
            last_drop_col = GUIDE_COLOR
        elif kind_r == "trail":
            item_id = rew["id"]
            if item_id not in ut_list:
                ut_list.append(item_id)
            sel_trail = item_id
            last_drop_title = loc_now["reward_trail"].format(n=rew["title"])
            last_drop_sub = loc_now["equipped"]
            last_drop_col = LUMEN_COLOR
        else:
            bonus_lum = int(rew.get("amount", 30))
            lumens += bonus_lum
            last_drop_title = f"+{bonus_lum} {loc_now['lumens']}"
            last_drop_sub = f"Открыто сундуков: {st_map['chests_opened']}" if lang == "ru" else f"Chests opened: {st_map['chests_opened']}"
            last_drop_col = BONUS_COLOR

        _persist()

    def _start_spin(sw_v, sc_v):
        nonlocal lumens, last_drop_title, last_drop_sub, last_drop_col
        nonlocal spinning, spin_timer, spin_start_offset, spin_target_offset, spin_offset, reel_items, pending_reward
        if spinning:
            return
        loc_now = LOCALES.get(lang, LOCALES["ru"])
        if lumens < CHEST_PRICE:
            play_sound("hit")
            last_drop_title = loc_now["need_lum"]
            last_drop_sub = f"{CHEST_PRICE - lumens} {loc_now['lumens']}"
            last_drop_col = ENEMY_COLOR
            return

        lumens -= CHEST_PRICE
        st_map["chests_opened"] = int(st_map.get("chests_opened", 0)) + 1
        play_sound("powerup")

        avail_skins = [s for s in CHEST_EXCLUSIVE_SKINS if s not in up_list and s in PLAYER_SKIN_MAP]
        avail_arenas = [a for a in CHEST_EXCLUSIVE_ARENAS if a not in ua_list and a in ARENA_SKIN_MAP]
        avail_trails = [tr for tr in CHEST_EXCLUSIVE_TRAILS if tr not in ut_list and tr in TRAIL_SKIN_MAP]

        pool = []
        if avail_skins:
            sid = random.choice(avail_skins)
            sk_d = _get_player_skin(sid)
            pool.append({
                "kind": "skin",
                "id": sid,
                "title": sk_d["name_ru"] if lang == "ru" else sk_d["name_en"],
                "sub": loc_now["tab_player"],
                "color": PLAYER_COLOR,
            })
        if avail_arenas:
            aid = random.choice(avail_arenas)
            ar_d = _get_arena_skin(aid)
            pool.append({
                "kind": "arena",
                "id": aid,
                "title": ar_d["name_ru"] if lang == "ru" else ar_d["name_en"],
                "sub": loc_now["tab_arena"],
                "color": GUIDE_COLOR,
            })
        if avail_trails:
            tid = random.choice(avail_trails)
            tr_d = _get_trail_skin(tid)
            pool.append({
                "kind": "trail",
                "id": tid,
                "title": tr_d["name_ru"] if lang == "ru" else tr_d["name_en"],
                "sub": loc_now["tab_trail"],
                "color": LUMEN_COLOR,
            })

        if pool and random.random() < 0.65:
            win_entry = random.choice(pool)
        else:
            amt = random.choice([30, 45, 70, 100])
            win_entry = {
                "kind": "lumens",
                "id": f"lum_{amt}",
                "amount": amt,
                "title": f"+{amt} {loc_now['lumens']}",
                "sub": loc_now["lumens"],
                "color": BONUS_COLOR,
            }

        reel_items, win_idx = _build_chest_reel_entries(lang, loc_now, win_entry)
        slot_w = int(112 * sc_v)
        gap_w = int(8 * sc_v)
        step_w = slot_w + gap_w
        win_center = win_idx * step_w + slot_w * 0.5
        jitter = random.uniform(-slot_w * 0.22, slot_w * 0.22)

        spin_start_offset = 0.0
        spin_target_offset = max(0.0, win_center + jitter - sw_v * 0.5)
        spin_offset = spin_start_offset
        spin_timer = 0.0
        pending_reward = win_entry
        spinning = True
        _persist()

    while True:
        dt = fps_tracker.tick()
        t += dt

        loc = LOCALES.get(lang, LOCALES["ru"])
        sw, sh, scale = get_layout()
        f_title = get_font(34, scale)
        f_main = get_font(23, scale)
        f_sub = get_font(18, scale)
        f_card = get_font(15, scale)
        f_btn = get_font(21, scale)
        border_w = max(2, int(round(2 * scale)))

        btn_w = min(sw - int(60 * scale), int(340 * scale))
        back_btn = pygame.Rect((sw - btn_w) // 2, sh - int(74 * scale), btn_w, int(52 * scale))
        open_btn = pygame.Rect((sw - btn_w) // 2, int(sh * 0.63), btn_w, int(58 * scale))

        slot_w = int(112 * scale)
        gap_w = int(8 * scale)

        if spinning:
            spin_timer += dt
            p = min(1.0, spin_timer / spin_duration)
            eased = 1.0 - ((1.0 - p) ** 3.2)
            spin_offset = spin_start_offset + (spin_target_offset - spin_start_offset) * eased
            if p >= 1.0:
                _finish_spin(sw, slot_w, gap_w)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                _persist()
                raise QuitRequested()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if back_btn.collidepoint(event.pos) and not spinning:
                    play_sound("click")
                    _persist()
                    return lumens, sel_player, sel_arena, up_list, ua_list, sel_trail, ut_list, st_map
                elif open_btn.collidepoint(event.pos) and not spinning:
                    _start_spin(sw, scale)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE and not spinning:
                    play_sound("click")
                    _persist()
                    return lumens, sel_player, sel_arena, up_list, ua_list, sel_trail, ut_list, st_map

        screen.fill(ar["bg"])
        draw_stars(screen, c_stars, dt, sw, sh, scale, speed_mult=0.45, streak=False, arena=ar)

        draw_text(screen, loc["chests_title"], f_title, BONUS_COLOR, sw // 2, int(sh * 0.068))
        draw_text(screen, f"{lumens} {loc['lumens']}", f_main, LUMEN_COLOR, sw // 2, int(sh * 0.12))

        info_lines = build_wrapped_lines(loc["chest_drops_info"], f_sub, max(80, sw - int(48 * scale)))
        draw_wrapped_cached(screen, info_lines, f_sub, TEXT_COLOR, int(24 * scale), int(sh * 0.165), line_spacing=3)

        reel_h = int(152 * scale)
        reel_y = int(sh * 0.255)
        reel_rect = pygame.Rect(0, reel_y, sw, reel_h)
        screen.fill(ar["panel"], reel_rect)
        _fill_rect_border(screen, reel_rect, ar["border"], border_w)

        step_w = slot_w + gap_w
        card_top = reel_y + int(18 * scale)
        card_h = reel_h - int(36 * scale)

        if reel_items:
            first_idx = max(0, int(spin_offset // step_w) - 1)
            last_idx = min(len(reel_items) - 1, int((spin_offset + sw) // step_w) + 1)
            for idx in range(first_idx, last_idx + 1):
                item = reel_items[idx]
                sx_left = int(round(idx * step_w - spin_offset))
                s_rect = pygame.Rect(sx_left, card_top, slot_w, card_h)
                if s_rect.right < 0 or s_rect.left > sw:
                    continue
                is_center = abs(s_rect.centerx - sw // 2) < step_w * 0.45
                b_col = BONUS_COLOR if is_center else item["color"]
                screen.fill(ar["bg"], s_rect)
                _fill_rect_border(screen, s_rect, b_col, max(2, int(round((3 if is_center else 2) * scale))))

                icon_box = pygame.Rect(s_rect.centerx - int(22 * scale), s_rect.top + int(12 * scale), int(44 * scale), int(44 * scale))
                if item["kind"] == "skin":
                    sk_it = _get_player_skin(item["id"])
                    screen.fill(sk_it["body"], icon_box)
                    _draw_skin_face_details(screen, icon_box, sk_it, look_x=0.0, dashing=False)
                elif item["kind"] == "arena":
                    ar_it = _get_arena_skin(item["id"])
                    screen.fill(ar_it["bg"], icon_box)
                    _fill_rect_border(screen, icon_box, ar_it["border"], border_w)
                elif item["kind"] == "trail":
                    tr_it = _get_trail_skin(item["id"])
                    screen.fill(tr_it["color"], icon_box.inflate(-int(10 * scale), -int(10 * scale)))
                else:
                    screen.fill(BONUS_COLOR, icon_box.inflate(-int(10 * scale), -int(10 * scale)))

                f_it = get_fitted_font(item["title"], 14, scale, slot_w - int(10 * scale), min_size=12)
                draw_text(screen, item["title"], f_it, TEXT_COLOR, s_rect.centerx, icon_box.bottom + int(16 * scale))
                draw_text(screen, item["sub"], f_card, b_col, s_rect.centerx, icon_box.bottom + int(36 * scale))

        marker_w = max(3, int(round(3 * scale)))
        screen.fill(BONUS_COLOR, (sw // 2 - marker_w // 2, reel_y - int(6 * scale), marker_w, reel_h + int(12 * scale)))
        tri_s = int(8 * scale)
        screen.fill(BONUS_COLOR, (sw // 2 - tri_s, reel_y - int(8 * scale), tri_s * 2, max(3, int(5 * scale))))
        screen.fill(BONUS_COLOR, (sw // 2 - tri_s, reel_rect.bottom + int(3 * scale), tri_s * 2, max(3, int(5 * scale))))

        if last_drop_title and not spinning:
            r_box_w = min(sw - int(48 * scale), int(440 * scale))
            r_box = pygame.Rect((sw - r_box_w) // 2, int(sh * 0.46), r_box_w, int(92 * scale))
            r_panel = get_panel_surface(r_box.width, r_box.height, last_drop_col, border_w, fill_col=ar["panel"])
            screen.blit(r_panel, r_box)
            f_win = get_fitted_font(last_drop_title, 22, scale, r_box.width - int(24 * scale))
            draw_text(screen, last_drop_title, f_win, last_drop_col, r_box.centerx, r_box.top + int(32 * scale))
            draw_text(screen, last_drop_sub, f_sub, TEXT_COLOR, r_box.centerx, r_box.top + int(64 * scale))

        can_open = (lumens >= CHEST_PRICE) and (not spinning)
        btn_txt = loc["spinning_lbl"] if spinning else loc["open_chest"].format(p=CHEST_PRICE)
        open_tex = get_button_texture(
            open_btn.width,
            open_btn.height,
            BONUS_COLOR if can_open else ar["panel"],
            BONUS_COLOR if can_open else ar["border"],
            border_w,
            btn_txt,
            f_btn,
            ar["bg"] if can_open else DIM_TEXT,
        )
        screen.blit(open_tex, open_btn)

        back_tex = get_button_texture(back_btn.width, back_btn.height, PLAYER_COLOR if not spinning else ar["panel"], None, 0, loc["back"], f_btn, ar["bg"] if not spinning else DIM_TEXT)
        screen.blit(back_tex, back_btn)

        fps_tracker.draw(screen, show_fps, sw, scale)
        pygame.display.flip()


def run_tasks_screen(
    fps_tracker,
    lang,
    show_fps,
    best_score,
    lumens,
    sel_player,
    sel_arena,
    unlocked_player,
    unlocked_arena,
    sel_trail,
    unlocked_trail,
    upgrades,
    stats,
    tasks,
    claimed_achievements,
    stars=None,
):
    dbg("TASKS: Entering cached tasks screen.")
    set_music_mood("calm", volume=0.45)
    ar = _get_arena_skin(sel_arena)
    t_stars = stars if isinstance(stars, list) and len(stars) > 0 else make_stars(6)
    st_map = dict(_default_stats())
    if isinstance(stats, dict):
        st_map.update(stats)
    task_list = _sanitize_tasks(tasks, st_map.get("completed_tasks", 0))
    status_msg = ""
    status_timer = 0.0

    cached_surf = None
    cached_key = None

    def _persist():
        save_data(
            best_score,
            lang,
            show_fps,
            lumens,
            sel_player,
            sel_arena,
            unlocked_player,
            unlocked_arena,
            sel_trail=sel_trail,
            unlocked_trail=unlocked_trail,
            upgrades=upgrades,
            stats=st_map,
            tasks=task_list,
            claimed_achievements=claimed_achievements,
        )

    def _build_tasks_surface(w_val, h_val, gap_val, c_h, act_w_v, act_h_v, loc_d, ar_d, sc_v, bw_v, f_c, f_b):
        surf = pygame.Surface((w_val, h_val))
        surf.fill(ar_d["bg"])
        for i in range(5):
            t_obj = task_list[i]
            cy = i * (c_h + gap_val)
            cr = pygame.Rect(0, cy, w_val, c_h)
            ar_btn = pygame.Rect(w_val - act_w_v - int(12 * sc_v), cr.centery - act_h_v // 2, act_w_v, act_h_v)

            cur_v = min(int(t_obj.get("target", 1)), _get_task_progress_val(t_obj, st_map))
            tgt_v = int(t_obj.get("target", 1))
            rew_lum = int(t_obj.get("reward", 15))
            ready = cur_v >= tgt_v

            b_col = BONUS_COLOR if ready else ar_d["border"]
            panel = get_panel_surface(cr.width, cr.height, b_col, bw_v, fill_col=ar_d["panel"])
            surf.blit(panel, cr)

            title_txt = t_obj.get("ru" if lang == "ru" else "en", "")
            tx = cr.left + int(14 * sc_v)
            draw_text(surf, title_txt, f_c, TEXT_COLOR, tx, cr.top + int(10 * sc_v), center=False)
            prog_txt = f"{cur_v}/{tgt_v}  |  +{rew_lum} {loc_d['lumens']}"
            draw_text(surf, prog_txt, f_c, LUMEN_COLOR if ready else DIM_TEXT, tx, cr.top + int(36 * sc_v), center=False)

            btn_tex = get_button_texture(
                ar_btn.width,
                ar_btn.height,
                BONUS_COLOR if ready else ar_d["panel"],
                BONUS_COLOR if ready else ar_d["border"],
                bw_v,
                loc_d["claim"] if ready else loc_d["in_progress"],
                f_b,
                ar_d["bg"] if ready else DIM_TEXT,
            )
            surf.blit(btn_tex, ar_btn)
        return _to_display(surf, alpha=False)

    while True:
        dt = fps_tracker.tick()
        if status_timer > 0.0:
            status_timer = max(0.0, status_timer - dt)
            if status_timer == 0.0:
                status_msg = ""

        loc = LOCALES.get(lang, LOCALES["ru"])
        sw, sh, scale = get_layout()
        f_title = get_font(36, scale)
        f_main = get_font(24, scale)
        f_card = get_font(20, scale)
        f_btn = get_font(18, scale)
        border_w = max(2, int(round(2 * scale)))

        btn_w = min(sw - int(60 * scale), int(320 * scale))
        back_btn = pygame.Rect((sw - btn_w) // 2, sh - int(74 * scale), btn_w, int(52 * scale))

        card_w = min(sw - int(32 * scale), int(496 * scale))
        card_x = (sw - card_w) // 2
        list_top = int(sh * 0.16)
        avail_h = max(240, back_btn.top - list_top - int(36 * scale))
        gap_y = int(8 * scale)
        card_h = max(62, (avail_h - gap_y * 4) // 5)
        box_h = card_h * 5 + gap_y * 4

        act_w = int(124 * scale)
        act_h = int(42 * scale)
        claim_rects = []
        for i in range(5):
            cy = list_top + i * (card_h + gap_y)
            ar_btn = pygame.Rect(card_x + card_w - act_w - int(12 * scale), cy + card_h // 2 - act_h // 2, act_w, act_h)
            claim_rects.append(ar_btn)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                _persist()
                raise QuitRequested()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if back_btn.collidepoint(event.pos):
                    play_sound("click")
                    _persist()
                    return lumens, st_map, task_list
                for i in range(5):
                    if claim_rects[i].collidepoint(event.pos):
                        t_obj = task_list[i]
                        cur_v = _get_task_progress_val(t_obj, st_map)
                        tgt_v = int(t_obj.get("target", 1))
                        if cur_v >= tgt_v:
                            rew_lum = int(t_obj.get("reward", 15))
                            lumens += rew_lum
                            st_map["completed_tasks"] = int(st_map.get("completed_tasks", 0)) + 1
                            task_list[i] = _build_task_for_slot(i, st_map["completed_tasks"])
                            cached_surf = None
                            play_sound("powerup")
                            status_msg = f"{loc['claimed']} +{rew_lum} {loc['lumens']}"
                            status_timer = 1.5
                            _persist()
                        else:
                            play_sound("click")
                        break
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    play_sound("click")
                    _persist()
                    return lumens, st_map, task_list

        cur_key = (
            lang,
            ar["id"],
            card_w,
            box_h,
            round(scale, 2),
            tuple((t["id"], _get_task_progress_val(t, st_map), t["target"], t["reward"]) for t in task_list),
        )
        if cached_surf is None or cached_key != cur_key:
            cached_surf = _build_tasks_surface(card_w, box_h, gap_y, card_h, act_w, act_h, loc, ar, scale, border_w, f_card, f_btn)
            cached_key = cur_key

        screen.fill(ar["bg"])
        draw_stars(screen, t_stars, dt, sw, sh, scale, speed_mult=0.35, streak=False, arena=ar)

        draw_text(screen, loc["tasks_title"], f_title, PLAYER_COLOR, sw // 2, int(sh * 0.065))
        draw_text(screen, f"{lumens} {loc['lumens']}", f_main, LUMEN_COLOR, sw // 2, int(sh * 0.115))

        if cached_surf is not None:
            screen.blit(cached_surf, (card_x, list_top))

        if status_msg:
            draw_text(screen, status_msg, f_card, LUMEN_COLOR, sw // 2, back_btn.top - int(18 * scale))

        back_tex = get_button_texture(back_btn.width, back_btn.height, PLAYER_COLOR, None, 0, loc["back"], f_main, ar["bg"])
        screen.blit(back_tex, back_btn)

        fps_tracker.draw(screen, show_fps, sw, scale)
        pygame.display.flip()

def run_achievements_screen(
    fps_tracker,
    lang,
    show_fps,
    best_score,
    lumens,
    sel_player,
    sel_arena,
    unlocked_player,
    unlocked_arena,
    sel_trail,
    unlocked_trail,
    upgrades,
    stats,
    tasks,
    claimed_achievements,
    stars=None,
):
    dbg(f"ACHIEVEMENTS: Entering cached achievements screen ({len(ACHIEVEMENTS)} items).")
    set_music_mood("calm", volume=0.45)
    ar = _get_arena_skin(sel_arena)
    a_stars = stars if isinstance(stars, list) and len(stars) > 0 else make_stars(6)

    up_list = list(unlocked_player) if isinstance(unlocked_player, list) else ["cyan"]
    ua_list = list(unlocked_arena) if isinstance(unlocked_arena, list) else ["cosmos"]
    ut_list = list(unlocked_trail) if isinstance(unlocked_trail, list) else ["neon"]
    claimed_list = list(claimed_achievements) if isinstance(claimed_achievements, list) else []
    claimed_set = set(claimed_list)

    st_map = dict(_default_stats())
    if isinstance(stats, dict):
        st_map.update(stats)

    scroll_y = 0.0
    scroll_vel = 0.0
    drag_active = False
    drag_last_y = 0.0
    drag_moved = False
    status_msg = ""
    status_timer = 0.0
    card_cache = {}

    def _persist():
        save_data(
            best_score,
            lang,
            show_fps,
            lumens,
            sel_player,
            sel_arena,
            up_list,
            ua_list,
            sel_trail=sel_trail,
            unlocked_trail=ut_list,
            upgrades=upgrades,
            stats=st_map,
            tasks=tasks,
            claimed_achievements=claimed_list,
        )

    def _claim_ach_at(px_x, px_y, list_r, c_x, c_w, c_h, step_v, sc_v):
        nonlocal lumens, sel_player, sel_arena, sel_trail, ar, status_msg, status_timer
        if not list_r.collidepoint((px_x, px_y)):
            return
        act_w = int(116 * sc_v)
        act_h = int(38 * sc_v)
        first_idx = max(0, int(scroll_y // step_v) - 1)
        last_idx = min(len(ACHIEVEMENTS) - 1, int((scroll_y + list_r.height) // step_v) + 1)
        for idx in range(first_idx, last_idx + 1):
            ach = ACHIEVEMENTS[idx]
            cy = int(round(list_r.top + idx * step_v - scroll_y))
            cr = pygame.Rect(c_x, cy, c_w, c_h)
            if cr.bottom < list_r.top or cr.top > list_r.bottom:
                continue
            abtn = pygame.Rect(cr.right - act_w - int(12 * sc_v), cr.centery - act_h // 2, act_w, act_h)
            if cr.collidepoint((px_x, px_y)) or abtn.collidepoint((px_x, px_y)):
                aid = ach["id"]
                if aid in claimed_set or not _is_ach_unlocked(ach, st_map):
                    play_sound("click")
                    return
                claimed_set.add(aid)
                claimed_list.append(aid)
                card_cache.pop(aid, None)
                rew = ach.get("reward", {"type": "lumens", "amount": 20})
                rtype = rew.get("type", "lumens")
                play_sound("powerup")
                if rtype == "lumens":
                    amt = int(rew.get("amount", 20))
                    lumens += amt
                    status_msg = f"+{amt} {LOCALES[lang]['lumens']}"
                elif rtype == "skin":
                    sid = rew.get("id", "ultra_gold")
                    if sid in PLAYER_SKIN_MAP and sid not in up_list:
                        up_list.append(sid)
                    sel_player = sid
                    sk = _get_player_skin(sid)
                    status_msg = sk["name_ru"] if lang == "ru" else sk["name_en"]
                elif rtype == "arena":
                    aid_sk = rew.get("id", "golden_sanctum")
                    if aid_sk in ARENA_SKIN_MAP and aid_sk not in ua_list:
                        ua_list.append(aid_sk)
                    sel_arena = aid_sk
                    ar = _get_arena_skin(aid_sk)
                    status_msg = ar["name_ru"] if lang == "ru" else ar["name_en"]
                elif rtype == "trail":
                    tid_sk = rew.get("id", "radiant_gold_trail")
                    if tid_sk in TRAIL_SKIN_MAP and tid_sk not in ut_list:
                        ut_list.append(tid_sk)
                    sel_trail = tid_sk
                    tr = _get_trail_skin(tid_sk)
                    status_msg = tr["name_ru"] if lang == "ru" else tr["name_en"]
                status_timer = 1.6
                _persist()
                break


    while True:
        dt = fps_tracker.tick()
        if status_timer > 0.0:
            status_timer = max(0.0, status_timer - dt)
            if status_timer == 0.0:
                status_msg = ""

        loc = LOCALES.get(lang, LOCALES["ru"])
        sw, sh, scale = get_layout()
        f_title = get_font(34, scale)
        f_sub = get_font(20, scale)
        f_main = get_font(24, scale)
        f_card = get_font(19, scale)
        f_btn = get_font(17, scale)
        border_w = max(2, int(round(2 * scale)))

        btn_w = min(sw - int(60 * scale), int(320 * scale))
        back_btn = pygame.Rect((sw - btn_w) // 2, sh - int(74 * scale), btn_w, int(52 * scale))
        list_top = int(sh * 0.15)
        list_bottom = back_btn.top - int(28 * scale)
        list_rect = pygame.Rect(0, list_top, sw, max(120, list_bottom - list_top))

        card_w = min(sw - int(32 * scale), int(496 * scale))
        card_x = (sw - card_w) // 2
        card_h = int(84 * scale)
        gap_y = int(8 * scale)
        step_h = float(card_h + gap_y)
        total_h = len(ACHIEVEMENTS) * step_h - float(gap_y)
        max_scroll = max(0.0, total_h - float(list_rect.height))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                _persist()
                raise QuitRequested()
            elif event.type == pygame.FINGERDOWN:
                fx = int(round(float(getattr(event, "x", 0.5)) * sw))
                fy = int(round(float(getattr(event, "y", 0.5)) * sh))
                if list_rect.collidepoint((fx, fy)):
                    drag_active = True
                    drag_last_y = float(fy)
                    drag_moved = False
                    scroll_vel = 0.0
            elif event.type == pygame.FINGERMOTION:
                if drag_active:
                    fy = int(round(float(getattr(event, "y", 0.5)) * sh))
                    dy_px = drag_last_y - fy
                    if abs(dy_px) > 4.0 * scale:
                        drag_moved = True
                    drag_last_y = fy
                    scroll_y = max(0.0, min(max_scroll, scroll_y + dy_px))
                    scroll_vel = dy_px / max(0.004, dt)
            elif event.type == pygame.FINGERUP:
                fx = int(round(float(getattr(event, "x", 0.5)) * sw))
                fy = int(round(float(getattr(event, "y", 0.5)) * sh))
                if drag_active:
                    was_tap = not drag_moved
                    drag_active = False
                    drag_moved = False
                    if was_tap:
                        _claim_ach_at(fx, fy, list_rect, card_x, card_w, card_h, step_h, scale)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                if back_btn.collidepoint((mx, my)):
                    play_sound("click")
                    _persist()
                    return lumens, sel_player, sel_arena, up_list, ua_list, sel_trail, ut_list, claimed_list
                if list_rect.collidepoint((mx, my)):
                    drag_active = True
                    drag_last_y = float(my)
                    drag_moved = False
                    scroll_vel = 0.0
            elif event.type == pygame.MOUSEMOTION:
                if drag_active:
                    mx, my = event.pos
                    dy_px = drag_last_y - float(my)
                    if abs(dy_px) > 4.0 * scale:
                        drag_moved = True
                    drag_last_y = float(my)
                    scroll_y = max(0.0, min(max_scroll, scroll_y + dy_px))
                    scroll_vel = dy_px / max(0.004, dt)
            elif event.type == pygame.MOUSEBUTTONUP:
                if drag_active:
                    mx, my = event.pos
                    was_tap = not drag_moved
                    drag_active = False
                    drag_moved = False
                    if was_tap:
                        _claim_ach_at(mx, my, list_rect, card_x, card_w, card_h, step_h, scale)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    play_sound("click")
                    _persist()
                    return lumens, sel_player, sel_arena, up_list, ua_list, sel_trail, ut_list, claimed_list

        if not drag_active:
            scroll_vel *= math.exp(-8.5 * dt)
            if abs(scroll_vel) < 1.5:
                scroll_vel = 0.0
            scroll_y += scroll_vel * dt
            scroll_y = max(0.0, min(max_scroll, scroll_y))

        screen.fill(ar["bg"])
        draw_stars(screen, a_stars, dt, sw, sh, scale, speed_mult=0.35, streak=False, arena=ar)

        draw_text(screen, loc["ach_title"], f_title, PLAYER_COLOR, sw // 2, int(sh * 0.06))
        draw_text(screen, f"{len(claimed_list)}/{len(ACHIEVEMENTS)}  |  {lumens} {loc['lumens']}", f_sub, LUMEN_COLOR, sw // 2, int(sh * 0.11))

        old_clip = screen.get_clip()
        screen.set_clip(list_rect)

        act_w = int(116 * scale)
        act_h = int(38 * scale)
        first_idx = max(0, int(scroll_y // step_h) - 1)
        last_idx = min(len(ACHIEVEMENTS) - 1, int((scroll_y + list_rect.height) // step_h) + 1)

        for idx in range(first_idx, last_idx + 1):
            ach = ACHIEVEMENTS[idx]
            cy = int(round(list_rect.top + idx * step_h - scroll_y))
            aid = ach["id"]
            is_claimed = aid in claimed_set
            is_done = _is_ach_unlocked(ach, st_map)
            cur_v = min(int(ach.get("target", 1)), int(st_map.get(ach.get("stat", ""), 0)))
            state_key = (lang, ar["id"], card_w, card_h, is_claimed, is_done, cur_v)

            c_entry = card_cache.get(aid)
            need_build = True
            if c_entry is not None:
                cached_key, cached_surf = c_entry
                if cached_key == state_key:
                    c_surf = cached_surf
                    need_build = False

            if need_build:
                c_surf = pygame.Surface((card_w, card_h))
                b_col = LUMEN_COLOR if is_claimed else (BONUS_COLOR if is_done else ar["border"])
                panel = get_panel_surface(card_w, card_h, b_col, border_w, fill_col=ar["panel"])
                c_surf.blit(panel, (0, 0))

                tgt_v = int(ach.get("target", 1))
                t_str = f"#{ach['num']} {ach['title_ru'] if lang == 'ru' else ach['title_en']}"
                d_str = ach["desc_ru"] if lang == "ru" else ach["desc_en"]
                r_str = _reward_label(ach.get("reward", {}), lang, loc)
                tx = int(12 * scale)
                draw_text(c_surf, t_str, f_card, TEXT_COLOR, tx, int(8 * scale), center=False)
                draw_text(c_surf, f"{d_str} ({cur_v}/{tgt_v})", f_card, DIM_TEXT, tx, int(31 * scale), center=False)
                draw_text(c_surf, r_str, f_btn, BONUS_COLOR, tx, int(55 * scale), center=False)

                abtn = pygame.Rect(card_w - act_w - int(12 * scale), card_h // 2 - act_h // 2, act_w, act_h)
                if is_claimed:
                    b_fill, b_txt, b_tcol = ar["panel"], loc["claimed"], LUMEN_COLOR
                elif is_done:
                    b_fill, b_txt, b_tcol = BONUS_COLOR, loc["claim"], ar["bg"]
                else:
                    b_fill, b_txt, b_tcol = ar["panel"], loc["locked_lbl"], DIM_TEXT
                b_tex = get_button_texture(abtn.width, abtn.height, b_fill, b_col, border_w, b_txt, f_btn, b_tcol)
                c_surf.blit(b_tex, abtn)

                c_surf = _to_display(c_surf, alpha=False)
                card_cache[aid] = (state_key, c_surf)

            screen.blit(c_surf, (card_x, cy))

        screen.set_clip(old_clip)


        if status_msg:
            draw_text(screen, status_msg, f_card, LUMEN_COLOR, sw // 2, back_btn.top - int(16 * scale))

        back_tex = get_button_texture(back_btn.width, back_btn.height, PLAYER_COLOR, None, 0, loc["back"], f_main, ar["bg"])
        screen.blit(back_tex, back_btn)

        fps_tracker.draw(screen, show_fps, sw, scale)
        pygame.display.flip()




def run_support(fps_tracker, lang, show_fps, best_score, lumens, sel_player, sel_arena, stars=None):
    dbg("SUPPORT: Entering support chat screen.")
    set_music_mood("calm", volume=0.45)
    ar = _get_arena_skin(sel_arena)
    support_stars = stars if isinstance(stars, list) and len(stars) > 0 else make_stars(8)
    input_text = ""
    messages = []
    status_msg = ""
    status_col = GUIDE_COLOR
    status_timer = 0.0
    sending = False
    cursor_t = 0.0

    try:
        pygame.key.start_text_input()
    except Exception:
        pass

    def _on_sent(ok):
        nonlocal sending, status_msg, status_col, status_timer
        sending = False
        loc_now = LOCALES.get(lang, LOCALES["ru"])
        if ok:
            status_msg = loc_now["support_sent"]
            status_col = LUMEN_COLOR
            status_timer = 3.0
        else:
            status_msg = loc_now["support_err"]
            status_col = ENEMY_COLOR
            status_timer = 3.0

    def _submit():
        nonlocal input_text, sending, status_msg, status_col, status_timer
        loc_now = LOCALES.get(lang, LOCALES["ru"])
        clean = input_text.strip()
        if not clean:
            play_sound("hit")
            status_msg = loc_now["support_empty"]
            status_col = ENEMY_COLOR
            status_timer = 2.0
            return
        if sending:
            return
        play_sound("powerup")
        messages.append(clean)
        if len(messages) > 5:
            messages.pop(0)
        input_text = ""
        sending = True
        status_msg = loc_now["support_sending"]
        status_col = BONUS_COLOR
        status_timer = 10.0
        send_support_message_async(clean, lang, best_score, lumens, sel_player, sel_arena, _on_sent)

    try:
        while True:
            dt = fps_tracker.tick()
            cursor_t += dt
            if status_timer > 0.0:
                status_timer = max(0.0, status_timer - dt)
                if status_timer == 0.0 and not sending:
                    status_msg = ""

            loc = LOCALES.get(lang, LOCALES["ru"])
            sw, sh, scale = get_layout()
            f_title = get_font(34, scale)
            f_prompt = get_font(22, scale)
            f_msg = get_font(20, scale)
            f_btn = get_font(24, scale)
            border_w = max(2, int(round(2 * scale)))

            card_w = min(sw - int(36 * scale), int(496 * scale))
            card_x = (sw - card_w) // 2

            btn_w = min(sw - int(60 * scale), int(340 * scale))
            back_btn = pygame.Rect((sw - btn_w) // 2, sh - int(76 * scale), btn_w, int(54 * scale))
            send_btn = pygame.Rect(card_x, back_btn.top - int(66 * scale), card_w, int(52 * scale))
            input_rect = pygame.Rect(card_x, send_btn.top - int(96 * scale), card_w, int(82 * scale))
            hist_top = int(sh * 0.20)
            hist_rect = pygame.Rect(card_x, hist_top, card_w, max(90, input_rect.top - hist_top - int(18 * scale)))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    raise QuitRequested()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if back_btn.collidepoint(event.pos):
                        play_sound("click")
                        return
                    if send_btn.collidepoint(event.pos):
                        _submit()
                elif event.type == pygame.TEXTINPUT:
                    if event.text and len(input_text) < 280:
                        clean_ch = "".join(ch for ch in event.text if ch.isprintable() and ch not in ("\r", "\n"))
                        if clean_ch:
                            input_text += clean_ch[: max(0, 280 - len(input_text))]
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        play_sound("click")
                        return
                    elif event.key == pygame.K_BACKSPACE:
                        input_text = input_text[:-1]
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        _submit()

            screen.fill(ar["bg"])
            draw_stars(screen, support_stars, dt, sw, sh, scale, speed_mult=0.45, streak=False, arena=ar)

            draw_text(screen, loc["support_title"], f_title, PLAYER_COLOR, sw // 2, int(sh * 0.08))
            draw_text(screen, loc["support_prompt"], f_prompt, BONUS_COLOR, sw // 2, int(sh * 0.14))

            hist_panel = get_panel_surface(hist_rect.width, hist_rect.height, ar["border"], border_w, fill_col=ar["panel"])
            screen.blit(hist_panel, hist_rect)

            cur_y = hist_rect.top + int(12 * scale)
            max_line_w = max(60, hist_rect.width - int(28 * scale))
            for m_txt in messages:
                lines = build_wrapped_lines(f"> {m_txt}", f_msg, max_line_w)
                block_h = len(lines) * (f_msg.get_linesize() + int(3 * scale)) + int(8 * scale)
                if cur_y + block_h > hist_rect.bottom - int(8 * scale):
                    break
                bub_rect = pygame.Rect(hist_rect.left + int(10 * scale), cur_y, hist_rect.width - int(20 * scale), block_h)
                screen.fill(ar["bg"], bub_rect)
                _fill_rect_border(screen, bub_rect, GUIDE_COLOR, max(1, int(round(1 * scale))))
                draw_wrapped_cached(screen, lines, f_msg, TEXT_COLOR, bub_rect.left + int(8 * scale), bub_rect.top + int(4 * scale), line_spacing=max(2, int(3 * scale)))
                cur_y += block_h + int(8 * scale)

            inp_panel = get_panel_surface(input_rect.width, input_rect.height, PLAYER_COLOR, border_w, fill_col=ar["panel"])
            screen.blit(inp_panel, input_rect)

            show_txt = input_text if input_text else loc["support_placeholder"]
            txt_col = TEXT_COLOR if input_text else DIM_TEXT
            cur_char = "|" if (ANIMATE_UI and int(cursor_t * 2.5) % 2 == 0 and input_text) else ""
            inp_lines = build_wrapped_lines(show_txt + cur_char, f_msg, max(60, input_rect.width - int(24 * scale)))
            draw_wrapped_cached(screen, inp_lines[:3], f_msg, txt_col, input_rect.left + int(12 * scale), input_rect.top + int(10 * scale), line_spacing=max(2, int(3 * scale)))

            if status_msg:
                draw_text(screen, status_msg, f_msg, status_col, sw // 2, send_btn.top - int(112 * scale))

            send_tex = get_button_texture(
                send_btn.width,
                send_btn.height,
                BONUS_COLOR if not sending else ar["panel"],
                BONUS_COLOR,
                border_w,
                loc["support_sending"] if sending else loc["support_send"],
                f_btn,
                ar["bg"] if not sending else BONUS_COLOR,
            )
            screen.blit(send_tex, send_btn)

            back_tex = get_button_texture(back_btn.width, back_btn.height, PLAYER_COLOR, None, 0, loc["back"], f_btn, ar["bg"])
            screen.blit(back_tex, back_btn)

            fps_tracker.draw(screen, show_fps, sw, scale)
            pygame.display.flip()
    finally:
        try:
            pygame.key.stop_text_input()
        except Exception:
            pass


def run_splash(fps_tracker, lang, show_fps, best_score, lumens=0, player_skin=None, arena_skin=None):
    dbg("SPLASH: Entering splash screen.")
    set_music_mood("calm", volume=0.45)
    t = 0.0
    hold_duration = 1.25
    morph_duration = 0.55
    total_duration = hold_duration + morph_duration
    loc = LOCALES[lang]
    ar = _get_arena_skin(arena_skin["id"] if isinstance(arena_skin, dict) else arena_skin)

    shared_particles = [
        Particle(
            random.uniform(0.08, 0.92),
            random.uniform(0.15, 0.95),
            random.uniform(-0.06, 0.06),
            random.uniform(-0.22, -0.10),
            random.choice((PLAYER_COLOR, BONUS_COLOR, GUIDE_COLOR)),
            random.uniform(2.8, 4.0),
            random.uniform(1.6, 2.8),
        )
        for _ in range(4)
    ]

    while t < total_duration:
        dt = fps_tracker.tick()
        t += dt
        sw, sh, scale = get_layout()

        if ANIMATE_UI:
            for p in shared_particles:
                p.update(dt)
                if not p.alive or p.ny < -0.04:
                    _recycle_particle(p)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                raise QuitRequested()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                play_sound("click")
                if t < hold_duration:
                    t = hold_duration
                else:
                    return t, shared_particles
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_ESCAPE):
                    play_sound("click")
                    if t < hold_duration:
                        t = hold_duration
                    else:
                        return t, shared_particles

        screen.fill(ar["bg"])
        if ANIMATE_UI:
            for p in shared_particles:
                p.draw(screen, sw, sh, scale, fast_rect=True)

        if t <= hold_duration:
            morph_p = 0.0
        else:
            morph_p = ease_in_out_cubic((t - hold_duration) / morph_duration)

        start_y = sh * 0.48
        end_y = sh * 0.185
        logo_y = start_y + (end_y - start_y) * morph_p

        start_w = sw * 0.92
        end_w = sw * 0.88
        max_w = int(start_w + (end_w - start_w) * morph_p)

        start_h = sh * 0.62
        end_h = sh * 0.22
        max_h = int(start_h + (end_h - start_h) * morph_p)

        draw_branded_logo(screen, sw // 2, int(round(logo_y)), max_w, max_h, scale, t=t, player_skin=player_skin, arena_skin=ar)

        if morph_p > 0.01:
            slide_offset = int(round((1.0 - ease_out_cubic(morph_p)) * sh * 0.55))
            draw_menu_buttons_and_best(screen, sw, sh, scale, loc, best_score, lumens, offset_y=slide_offset, sway_x=0)

        fps_tracker.draw(screen, show_fps, sw, scale)
        pygame.display.flip()

    dbg("SPLASH: Completed splash screen.")
    return t, shared_particles


def run_shop(
    fps_tracker,
    lang,
    show_fps,
    best_score,
    lumens,
    sel_player,
    sel_arena,
    unlocked_player,
    unlocked_arena,
    sel_trail="neon",
    unlocked_trail=None,
    upgrades=None,
    stars=None,
):
    dbg("SHOP: Entering touch shop without arrows.")
    set_music_mood("calm", volume=0.45)
    tab = "player"
    status_msg = ""
    status_timer = 0.0
    anim_t = 0.0
    tab_switch_timer = 0.0
    buy_flash_timer = 0.0
    buy_flash_idx = -1
    lum_pulse_timer = 0.0

    scroll_y = 0.0
    scroll_vel = 0.0
    drag_active = False
    drag_last_y = 0.0
    drag_moved = False

    tab_list_surf = None
    tab_list_key = None

    up_list = list(unlocked_player) if isinstance(unlocked_player, list) else ["cyan"]
    ua_list = list(unlocked_arena) if isinstance(unlocked_arena, list) else ["cosmos"]
    ut_list = list(unlocked_trail) if isinstance(unlocked_trail, list) else ["neon"]
    if "cyan" not in up_list:
        up_list.insert(0, "cyan")
    if "cosmos" not in ua_list:
        ua_list.insert(0, "cosmos")
    if "neon" not in ut_list:
        ut_list.insert(0, "neon")

    upg_map = _sanitize_upgrades(upgrades)
    shop_stars = stars if isinstance(stars, list) and len(stars) > 0 else make_stars(6)

    def _persist():
        save_data(
            best_score,
            lang,
            show_fps,
            lumens,
            sel_player,
            sel_arena,
            up_list,
            ua_list,
            sel_trail=sel_trail,
            unlocked_trail=ut_list,
            upgrades=upg_map,
        )

    def _invalidate_tab_surf():
        nonlocal tab_list_surf, tab_list_key
        tab_list_surf = None
        tab_list_key = None

    def _reset_scroll():
        nonlocal scroll_y, scroll_vel, drag_active, drag_moved
        scroll_y = 0.0
        scroll_vel = 0.0
        drag_active = False
        drag_moved = False

    def _build_tab_surface(active_tab_name, items_list, card_w_val, card_h_val, step_h_val, total_h_val, loc_dict, ar_dict, scale_val, bw_val):
        surf_h = max(16, int(math.ceil(total_h_val)) + 4)
        bg_c = ar_dict["bg"]
        panel_c = ar_dict["panel"]
        border_c = ar_dict["border"]

        surf = pygame.Surface((card_w_val, surf_h))
        surf.fill(bg_c)

        action_w = int(124 * scale_val)
        action_h = int(40 * scale_val)
        action_dx = card_w_val - int(138 * scale_val)
        action_dy = (card_h_val - action_h) // 2
        prev_side = int(46 * scale_val)
        upg_prev_side = int(44 * scale_val)
        margin_12 = int(12 * scale_val)
        margin_14 = int(14 * scale_val)

        for idx, sk in enumerate(items_list):
            crect = pygame.Rect(0, int(round(idx * step_h_val)), card_w_val, card_h_val)
            arect = pygame.Rect(action_dx, crect.top + action_dy, action_w, action_h)
            name = sk["name_ru"] if lang == "ru" else sk["name_en"]

            if active_tab_name == "upgrades":
                uid = sk["id"]
                cur_lvl = upg_map.get(uid, 0)
                max_lvl = sk["max_lvl"]
                is_max = cur_lvl >= max_lvl
                price = sk["base_price"] + cur_lvl * sk["step_price"]
                c_border = LUMEN_COLOR if is_max else (PLAYER_COLOR if lumens >= price else border_c)
                c_panel = get_panel_surface(crect.width, crect.height, c_border, bw_val, fill_col=panel_c)
                surf.blit(c_panel, crect)

                prev_rect = pygame.Rect(margin_14, crect.centery - upg_prev_side // 2, upg_prev_side, upg_prev_side)
                surf.fill(LUMEN_COLOR if cur_lvl > 0 else border_c, prev_rect)
                inner_prev = prev_rect.inflate(-bw_val * 2, -bw_val * 2)
                if inner_prev.width > 0 and inner_prev.height > 0:
                    surf.fill(panel_c, inner_prev)
                draw_text(surf, f"L{cur_lvl}", f_small, LUMEN_COLOR if cur_lvl > 0 else DIM_TEXT, prev_rect.centerx, prev_rect.centery)

                text_x = prev_rect.right + margin_12
                draw_text(surf, name, f_small, TEXT_COLOR, text_x, crect.top + int(14 * scale_val), center=False)
                if is_max:
                    sub_lbl, sub_col = f"{cur_lvl}/{max_lvl} ({loc_dict['maxed']})", LUMEN_COLOR
                else:
                    sub_lbl = f"{cur_lvl}/{max_lvl}  |  {price} {loc_dict['lumens']}"
                    sub_col = BONUS_COLOR if lumens >= price else ENEMY_COLOR
                draw_text(surf, sub_lbl, f_small, sub_col, text_x, crect.top + int(42 * scale_val), center=False)

                if is_max:
                    act_fill, act_col, act_lbl = LUMEN_COLOR, bg_c, loc_dict["maxed"]
                elif lumens >= price:
                    act_fill, act_col, act_lbl = BONUS_COLOR, bg_c, loc_dict["buy"]
                else:
                    act_fill, act_col, act_lbl = panel_c, DIM_TEXT, f"{price} {loc_dict['lumens']}"

                act_tex = get_button_texture(arect.width, arect.height, act_fill, c_border, bw_val, act_lbl, f_btn, act_col)
                surf.blit(act_tex, arect)
                continue

            sid = sk["id"]
            price = int(sk["price"])
            ach_only = bool(sk.get("ach_only", False))
            chest_only = bool(sk.get("chest_only", False))
            if active_tab_name == "player":
                is_unlocked = sid in up_list
                is_selected = sid == sel_player
            elif active_tab_name == "arena":
                is_unlocked = sid in ua_list
                is_selected = sid == sel_arena
            else:
                is_unlocked = sid in ut_list
                is_selected = sid == sel_trail

            c_border = LUMEN_COLOR if is_selected else (PLAYER_COLOR if is_unlocked else (BONUS_COLOR if (ach_only or chest_only) else border_c))
            c_panel = get_panel_surface(crect.width, crect.height, c_border, bw_val, fill_col=panel_c)
            surf.blit(c_panel, crect)

            prev_rect = pygame.Rect(margin_14, crect.centery - prev_side // 2, prev_side, prev_side)
            if active_tab_name == "player":
                glow_pad = int(4 * scale_val)
                surf.fill(
                    sk.get("glow", GLOW_COLOR),
                    (prev_rect.left - glow_pad, prev_rect.top - glow_pad, prev_rect.width + glow_pad * 2, prev_rect.height + glow_pad * 2),
                )
                surf.fill(sk.get("body", PLAYER_COLOR), prev_rect)
                _draw_skin_face_details(surf, prev_rect, sk, look_x=0.0, dashing=False)
            elif active_tab_name == "arena":
                ar_bg = sk.get("bg", bg_c)
                ar_border = sk.get("border", border_c)
                ar_star = sk.get("star", STAR_COLOR)
                ar_accent = sk.get("accent", GUIDE_COLOR)
                surf.fill(ar_bg, prev_rect)
                _fill_rect_border(surf, prev_rect, ar_border, bw_val)
                surf.fill(ar_star, (prev_rect.left + int(9 * scale_val), prev_rect.top + int(9 * scale_val), int(5 * scale_val), int(5 * scale_val)))
                surf.fill(ar_accent, (prev_rect.left + int(9 * scale_val), prev_rect.bottom - int(14 * scale_val), int(24 * scale_val), int(5 * scale_val)))
            else:
                tr_col = sk.get("color", PLAYER_COLOR)
                surf.fill(panel_c, prev_rect)
                _fill_rect_border(surf, prev_rect, tr_col, bw_val)
                for step_i in range(3):
                    sx_p = prev_rect.right - int((12 + step_i * 11) * scale_val)
                    sy_p = prev_rect.centery
                    sr_p = max(3, int((8 - step_i * 2) * scale_val))
                    surf.fill(tr_col, (sx_p - sr_p // 2, sy_p - sr_p // 2, sr_p, sr_p))

            text_x = prev_rect.right + margin_12
            draw_text(surf, name, f_small, TEXT_COLOR, text_x, crect.top + int(16 * scale_val), center=False)
            if is_unlocked:
                sub_lbl = loc_dict["equipped"] if is_selected else loc_dict["equip"]
                sub_col = LUMEN_COLOR if is_selected else DIM_TEXT
            elif chest_only:
                sub_lbl = loc_dict["chest_locked_btn"]
                sub_col = BONUS_COLOR
            elif ach_only:
                sub_lbl = loc_dict["ach_locked_btn"]
                sub_col = BONUS_COLOR
            else:
                sub_lbl = f"{price} {loc_dict['lumens']}"
                sub_col = BONUS_COLOR if lumens >= price else ENEMY_COLOR
            draw_text(surf, sub_lbl, f_small, sub_col, text_x, crect.top + int(45 * scale_val), center=False)

            if is_selected:
                act_fill, act_col, act_lbl = LUMEN_COLOR, bg_c, loc_dict["equipped"]
            elif is_unlocked:
                act_fill, act_col, act_lbl = panel_c, PLAYER_COLOR, loc_dict["equip"]
            elif chest_only:
                act_fill, act_col, act_lbl = panel_c, BONUS_COLOR, loc_dict["chest_locked_btn"]
            elif ach_only:
                act_fill, act_col, act_lbl = panel_c, BONUS_COLOR, loc_dict["ach_locked_btn"]
            elif lumens >= price:
                act_fill, act_col, act_lbl = BONUS_COLOR, bg_c, loc_dict["buy"]
            else:
                act_fill, act_col, act_lbl = panel_c, DIM_TEXT, f"{price} {loc_dict['lumens']}"

            act_tex = get_button_texture(arect.width, arect.height, act_fill, c_border, bw_val, act_lbl, f_btn, act_col)
            surf.blit(act_tex, arect)

        return _to_display(surf, alpha=False)

    def _activate_item_at(px_x, px_y):
        nonlocal lumens, sel_player, sel_arena, sel_trail, ar
        nonlocal buy_flash_timer, buy_flash_idx, lum_pulse_timer, status_msg, status_timer

        if not list_rect.collidepoint((px_x, px_y)):
            return

        action_w = int(124 * scale)
        action_h = int(40 * scale)
        action_dx = card_w - int(138 * scale)
        action_dy = (card_h - action_h) // 2
        for idx, sk in enumerate(items):
            cy_f = float(list_top) + idx * step_h - scroll_y
            crect = pygame.Rect(card_x, int(round(cy_f)), card_w, card_h)
            if crect.bottom < list_top or crect.top > list_bottom:
                continue
            arect = pygame.Rect(crect.left + action_dx, crect.top + action_dy, action_w, action_h)
            if crect.collidepoint((px_x, px_y)) or arect.collidepoint((px_x, px_y)):
                if active_tab == "upgrades":
                    uid = sk["id"]
                    cur_lvl = upg_map.get(uid, 0)
                    max_lvl = sk["max_lvl"]
                    if cur_lvl >= max_lvl:
                        play_sound("click")
                    else:
                        price = sk["base_price"] + cur_lvl * sk["step_price"]
                        if lumens >= price:
                            play_sound("powerup")
                            lumens -= price
                            upg_map[uid] = cur_lvl + 1
                            buy_flash_timer = 0.30
                            buy_flash_idx = idx
                            lum_pulse_timer = 0.25
                            _invalidate_tab_surf()
                            _persist()
                        else:
                            play_sound("hit")
                            status_msg = f"{loc['need_lum']}: {price - lumens}"
                            status_timer = 1.2
                elif active_tab == "trail":
                    sid = sk["id"]
                    price = int(sk["price"])
                    locked_special = bool(sk.get("ach_only", False) or sk.get("chest_only", False))
                    if sid in ut_list:
                        play_sound("click")
                        sel_trail = sid
                        buy_flash_timer = 0.20
                        buy_flash_idx = idx
                        _invalidate_tab_surf()
                        _persist()
                    elif locked_special:
                        play_sound("click")
                        status_msg = loc["chest_locked_btn"] if sk.get("chest_only") else loc["ach_locked_btn"]
                        status_timer = 1.2
                    elif lumens >= price:
                        play_sound("powerup")
                        lumens -= price
                        ut_list.append(sid)
                        sel_trail = sid
                        buy_flash_timer = 0.30
                        buy_flash_idx = idx
                        lum_pulse_timer = 0.25
                        _invalidate_tab_surf()
                        _persist()
                    else:
                        play_sound("hit")
                        status_msg = f"{loc['need_lum']}: {price - lumens}"
                        status_timer = 1.2
                elif active_tab == "player":
                    sid = sk["id"]
                    price = int(sk["price"])
                    locked_special = bool(sk.get("ach_only", False) or sk.get("chest_only", False))
                    if sid in up_list:
                        play_sound("click")
                        sel_player = sid
                        buy_flash_timer = 0.20
                        buy_flash_idx = idx
                        _invalidate_tab_surf()
                        _persist()
                    elif locked_special:
                        play_sound("click")
                        status_msg = loc["chest_locked_btn"] if sk.get("chest_only") else loc["ach_locked_btn"]
                        status_timer = 1.2
                    elif lumens >= price:
                        play_sound("powerup")
                        lumens -= price
                        up_list.append(sid)
                        sel_player = sid
                        buy_flash_timer = 0.30
                        buy_flash_idx = idx
                        lum_pulse_timer = 0.25
                        _invalidate_tab_surf()
                        _persist()
                    else:
                        play_sound("hit")
                        status_msg = f"{loc['need_lum']}: {price - lumens}"
                        status_timer = 1.2
                else:
                    sid = sk["id"]
                    price = int(sk["price"])
                    locked_special = bool(sk.get("ach_only", False) or sk.get("chest_only", False))
                    if sid in ua_list:
                        play_sound("click")
                        sel_arena = sid
                        ar = _get_arena_skin(sel_arena)
                        buy_flash_timer = 0.20
                        buy_flash_idx = idx
                        _invalidate_tab_surf()
                        _persist()
                    elif locked_special:
                        play_sound("click")
                        status_msg = loc["chest_locked_btn"] if sk.get("chest_only") else loc["ach_locked_btn"]
                        status_timer = 1.2
                    elif lumens >= price:
                        play_sound("powerup")
                        lumens -= price
                        ua_list.append(sid)
                        sel_arena = sid
                        ar = _get_arena_skin(sel_arena)
                        buy_flash_timer = 0.30
                        buy_flash_idx = idx
                        lum_pulse_timer = 0.25
                        _invalidate_tab_surf()
                        _persist()
                    else:
                        play_sound("hit")
                        status_msg = f"{loc['need_lum']}: {price - lumens}"
                        status_timer = 1.2
                break

    def _handle_press(px_x, px_y):
        nonlocal drag_active, drag_last_y, drag_moved, scroll_vel
        if list_rect.collidepoint((px_x, px_y)):
            drag_active = True
            drag_last_y = float(px_y)
            drag_moved = False
            scroll_vel = 0.0

    while True:
        dt = fps_tracker.tick()
        anim_t += dt
        if tab_switch_timer > 0.0:
            tab_switch_timer = max(0.0, tab_switch_timer - dt)
        if buy_flash_timer > 0.0:
            buy_flash_timer = max(0.0, buy_flash_timer - dt)
            if buy_flash_timer == 0.0:
                buy_flash_idx = -1
        if lum_pulse_timer > 0.0:
            lum_pulse_timer = max(0.0, lum_pulse_timer - dt)
        if status_timer > 0.0:
            status_timer = max(0.0, status_timer - dt)
            if status_timer == 0.0:
                status_msg = ""

        loc = LOCALES.get(lang, LOCALES["ru"])
        ar = _get_arena_skin(sel_arena)
        sel_arena = ar["id"]
        if sel_player not in PLAYER_SKIN_MAP:
            sel_player = "cyan"
        if sel_trail not in TRAIL_SKIN_MAP:
            sel_trail = "neon"

        sw, sh, scale = get_layout()

        f_title = get_font(38, scale)
        f_main = get_font(26, scale)
        f_small = get_font(20, scale)
        f_btn = get_font(17, scale)
        border_w = max(2, int(round(2 * scale)))

        tab_gap = int(8 * scale)
        tab_w = max(64, (min(sw - int(32 * scale), int(496 * scale)) - tab_gap * 3) // 4)
        tab_h = int(46 * scale)
        tab_y = int(sh * 0.16)
        total_tabs_w = tab_w * 4 + tab_gap * 3
        tabs_left = (sw - total_tabs_w) // 2

        tab_specs = (
            ("player", loc["tab_player"]),
            ("arena", loc["tab_arena"]),
            ("trail", loc["tab_trail"]),
            ("upgrades", loc["tab_upgrades"]),
        )
        tab_rects = [pygame.Rect(tabs_left + t_i * (tab_w + tab_gap), tab_y, tab_w, tab_h) for t_i in range(4)]

        active_tab = tab
        if active_tab == "player":
            items = PLAYER_SKINS
        elif active_tab == "arena":
            items = ARENA_SKINS
        elif active_tab == "trail":
            items = TRAIL_SKINS
        else:
            items = UPGRADE_DEFS

        btn_w = min(sw - int(60 * scale), int(320 * scale))
        back_btn = pygame.Rect((sw - btn_w) // 2, int(sh * 0.89), btn_w, int(54 * scale))

        list_top = tab_y + tab_h + int(12 * scale)
        list_bottom = back_btn.top - int(34 * scale)
        list_rect = pygame.Rect(0, list_top, sw, max(80, list_bottom - list_top))

        card_w = min(sw - int(32 * scale), int(496 * scale))
        card_x = (sw - card_w) // 2
        card_h = int(78 * scale) if active_tab == "upgrades" else int(88 * scale)
        card_gap = int(8 * scale)
        step_h = float(card_h + card_gap)
        total_content_h = len(items) * step_h - float(card_gap) if items else 0.0
        max_scroll = max(0.0, total_content_h - float(list_rect.height))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                _persist()
                raise QuitRequested()
            elif event.type == pygame.FINGERDOWN:
                fx = int(round(float(getattr(event, "x", 0.5)) * sw))
                fy = int(round(float(getattr(event, "y", 0.5)) * sh))
                _handle_press(fx, fy)
            elif event.type == pygame.FINGERMOTION:
                if drag_active:
                    fy = int(round(float(getattr(event, "y", 0.5)) * sh))
                    dy_px = drag_last_y - fy
                    if abs(dy_px) > 4.0 * scale:
                        drag_moved = True
                    drag_last_y = fy
                    scroll_y = max(0.0, min(max_scroll, scroll_y + dy_px))
                    scroll_vel = dy_px / max(0.004, dt)
            elif event.type == pygame.FINGERUP:
                fx = int(round(float(getattr(event, "x", 0.5)) * sw))
                fy = int(round(float(getattr(event, "y", 0.5)) * sh))
                if drag_active:
                    was_tap = not drag_moved
                    drag_active = False
                    drag_moved = False
                    if was_tap:
                        _activate_item_at(fx, fy)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                clicked_tab = False
                for t_i, (t_key, _) in enumerate(tab_specs):
                    if tab_rects[t_i].collidepoint(event.pos):
                        play_sound("click")
                        if tab != t_key:
                            tab = t_key
                            _reset_scroll()
                            _invalidate_tab_surf()
                            tab_switch_timer = 0.08
                            buy_flash_timer = 0.0
                            buy_flash_idx = -1
                            status_msg = ""
                            status_timer = 0.0
                            pygame.event.clear(pygame.MOUSEMOTION)
                        clicked_tab = True
                        break
                if clicked_tab:
                    break

                if back_btn.collidepoint(event.pos):
                    play_sound("click")
                    _persist()
                    return lumens, sel_player, sel_arena, up_list, ua_list, sel_trail, ut_list, upg_map

                if event.button in (1, 2, 3):
                    _handle_press(event.pos[0], event.pos[1])
            elif event.type == pygame.MOUSEMOTION:
                if drag_active:
                    dy_px = drag_last_y - float(event.pos[1])
                    if abs(dy_px) > 4.0 * scale:
                        drag_moved = True
                    drag_last_y = float(event.pos[1])
                    scroll_y = max(0.0, min(max_scroll, scroll_y + dy_px))
                    scroll_vel = dy_px / max(0.004, dt)
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button in (1, 2, 3) and drag_active:
                    was_tap = not drag_moved
                    drag_active = False
                    drag_moved = False
                    if was_tap:
                        _activate_item_at(event.pos[0], event.pos[1])
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    play_sound("click")
                    _persist()
                    return lumens, sel_player, sel_arena, up_list, ua_list, sel_trail, ut_list, upg_map

        if not drag_active:
            scroll_vel *= math.exp(-8.5 * dt)
            if abs(scroll_vel) < 1.5:
                scroll_vel = 0.0
            scroll_y += scroll_vel * dt

        if scroll_y < 0.0:
            scroll_y += (0.0 - scroll_y) * min(1.0, 20.0 * dt)
            if scroll_vel < 0.0:
                scroll_vel *= math.exp(-16.0 * dt)
            if abs(scroll_y) < 0.25 and abs(scroll_vel) < 2.0:
                scroll_y = 0.0
                scroll_vel = 0.0
        elif scroll_y > max_scroll:
            scroll_y += (max_scroll - scroll_y) * min(1.0, 20.0 * dt)
            if scroll_vel > 0.0:
                scroll_vel *= math.exp(-16.0 * dt)
            if abs(scroll_y - max_scroll) < 0.25 and abs(scroll_vel) < 2.0:
                scroll_y = max_scroll
                scroll_vel = 0.0

        cur_tab_key = (
            active_tab,
            lang,
            lumens,
            sel_player,
            sel_arena,
            sel_trail,
            tuple(up_list),
            tuple(ua_list),
            tuple(ut_list),
            tuple(sorted(upg_map.items())),
            card_w,
            card_h,
            round(scale, 2),
            ar["id"],
        )
        if tab_list_surf is None or tab_list_key != cur_tab_key:
            tab_list_surf = _build_tab_surface(active_tab, items, card_w, card_h, step_h, total_content_h, loc, ar, scale, border_w)
            tab_list_key = cur_tab_key

        bg_col = ar["bg"]
        panel_col = ar["panel"]
        border_col = ar["border"]

        screen.fill(bg_col)
        draw_stars(screen, shop_stars, dt, sw, sh, scale, speed_mult=0.35, streak=False, arena=ar)

        draw_text(screen, loc["shop_title"], f_title, PLAYER_COLOR, sw // 2, int(sh * 0.07))

        lum_y = int(sh * 0.12)
        if lum_pulse_timer > 0.0:
            lum_y -= int(round(math.sin((lum_pulse_timer / 0.25) * math.pi) * 4 * scale))
        draw_text(screen, f"{lumens} {loc['lumens']}", f_main, LUMEN_COLOR, sw // 2, lum_y)

        tab_prog = 1.0 - (tab_switch_timer / 0.08) if tab_switch_timer > 0.0 else 1.0
        for t_i, (t_key, t_lbl) in enumerate(tab_specs):
            is_act = tab == t_key
            t_tex = get_button_texture(
                tab_w,
                tab_h,
                PLAYER_COLOR if is_act else panel_col,
                PLAYER_COLOR if is_act else border_col,
                border_w,
                t_lbl,
                f_btn,
                bg_col if is_act else TEXT_COLOR,
            )
            screen.blit(t_tex, tab_rects[t_i])
            if is_act:
                ind_w = max(12, int(tab_w * 0.65 * ease_out_cubic(tab_prog)))
                ind_h = max(3, int(round(3 * scale)))
                screen.fill(LUMEN_COLOR, (tab_rects[t_i].centerx - ind_w // 2, tab_rects[t_i].bottom + int(3 * scale), ind_w, ind_h))

        if tab_list_surf is not None and tab_list_surf.get_height() > 0:
            src_top = max(0, min(max(0, tab_list_surf.get_height() - 1), int(round(scroll_y))))
            src_h = min(list_rect.height, tab_list_surf.get_height() - src_top)
            if src_h > 0:
                screen.blit(
                    tab_list_surf,
                    (card_x, list_rect.top),
                    (0, src_top, tab_list_surf.get_width(), src_h),
                )

            if buy_flash_timer > 0.0 and 0 <= buy_flash_idx < len(items):
                cy_f = float(list_top) + buy_flash_idx * step_h - scroll_y
                crect = pygame.Rect(card_x, int(round(cy_f)), card_w, card_h)
                if crect.bottom > list_top and crect.top < list_bottom:
                    _fill_rect_border(screen, crect.inflate(int(4 * scale), int(4 * scale)), BONUS_COLOR, max(2, int(round(2 * scale))))

        if status_msg:
            draw_text(screen, status_msg, f_small, ENEMY_COLOR, sw // 2, back_btn.top - int(20 * scale))

        back_tex = get_button_texture(back_btn.width, back_btn.height, PLAYER_COLOR, None, 0, loc["back"], f_main, bg_col)
        screen.blit(back_tex, back_btn)

        fps_tracker.draw(screen, show_fps, sw, scale)
        pygame.display.flip()


def _draw_tiktok_badge(surface, cx, cy, scale, label_text, f_lbl, border_w, panel_col):
    icon_s = max(38, int(round(48 * scale)))
    icon_rect = pygame.Rect(int(cx) - icon_s // 2, int(cy) - icon_s // 2, icon_s, icon_s)
    surface.fill(panel_col, icon_rect)
    _fill_rect_border(surface, icon_rect, PLAYER_COLOR, border_w)

    png_img = _get_tiktok_png_surface(icon_s - border_w * 2)
    if png_img is not None:
        surface.blit(png_img, png_img.get_rect(center=icon_rect.center))

    lbl_y = icon_rect.bottom + int(12 * scale)
    draw_text(surface, label_text, f_lbl, BONUS_COLOR, int(cx), lbl_y)
    return pygame.Rect(int(cx) - int(140 * scale), icon_rect.top - int(4 * scale), int(280 * scale), icon_s + int(28 * scale))


def run_settings(
    fps_tracker,
    lang,
    show_fps,
    best_score,
    lumens=0,
    sel_player="cyan",
    sel_arena="cosmos",
    unlocked_player=None,
    unlocked_arena=None,
    sel_trail="neon",
    unlocked_trail=None,
    upgrades=None,
    stats=None,
    tasks=None,
    claimed_achievements=None,
):
    dbg("SETTINGS: Entering settings.")
    set_music_mood("calm", volume=0.45)
    ar = _get_arena_skin(sel_arena)
    vol = _MASTER_VOLUME
    mus_en = _MUSIC_ENABLED
    shk_en = _SHAKE_ENABLED
    status_msg = ""
    status_timer = 0.0

    def _persist():
        set_audio_prefs(volume=vol, music_enabled=mus_en, shake_enabled=shk_en)
        save_data(
            best_score,
            lang,
            show_fps,
            lumens,
            sel_player,
            sel_arena,
            unlocked_player,
            unlocked_arena,
            sel_trail=sel_trail,
            unlocked_trail=unlocked_trail,
            upgrades=upgrades,
            stats=stats,
            tasks=tasks,
            claimed_achievements=claimed_achievements,
            volume=vol,
            music_enabled=mus_en,
            shake_enabled=shk_en,
        )

    while True:
        dt = fps_tracker.tick()
        if status_timer > 0.0:
            status_timer = max(0.0, status_timer - dt)
            if status_timer == 0.0:
                status_msg = ""

        loc = LOCALES[lang]
        sw, sh, scale = get_layout()

        f_main = get_font(21, scale)
        f_big = get_font(38, scale)
        f_small = get_font(17, scale)
        f_btn = get_font(21, scale)
        border_w = max(2, int(round(2 * scale)))

        card_w = min(sw - int(36 * scale), int(492 * scale))
        card_x = (sw - card_w) // 2
        row_h = int(64 * scale)
        gap_y = int(9 * scale)
        top_y = int(sh * 0.15)

        lang_card = pygame.Rect(card_x, top_y, card_w, row_h)
        fps_card = pygame.Rect(card_x, lang_card.bottom + gap_y, card_w, row_h)
        vol_card = pygame.Rect(card_x, fps_card.bottom + gap_y, card_w, row_h)
        mus_card = pygame.Rect(card_x, vol_card.bottom + gap_y, card_w, row_h)
        shk_card = pygame.Rect(card_x, mus_card.bottom + gap_y, card_w, row_h)

        step_btn_w = int(42 * scale)
        step_gap = int(8 * scale)
        vol_plus_btn = pygame.Rect(vol_card.right - int(14 * scale) - step_btn_w, vol_card.top + int(11 * scale), step_btn_w, row_h - int(22 * scale))
        vol_minus_btn = pygame.Rect(vol_plus_btn.left - step_gap - step_btn_w, vol_card.top + int(11 * scale), step_btn_w, row_h - int(22 * scale))

        btn_w = min(sw - int(60 * scale), int(320 * scale))
        back_btn = pygame.Rect((sw - btn_w) // 2, sh - int(72 * scale), btn_w, int(50 * scale))
        tt_center_y = back_btn.top - int(56 * scale)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                _persist()
                raise QuitRequested()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                tt_hit = pygame.Rect(sw // 2 - int(140 * scale), tt_center_y - int(28 * scale), int(280 * scale), int(76 * scale))
                if vol_minus_btn.collidepoint(event.pos):
                    vol = max(0.0, round(vol - 0.1, 2))
                    set_audio_prefs(volume=vol)
                    play_sound("click")
                    _persist()
                elif vol_plus_btn.collidepoint(event.pos):
                    vol = min(1.0, round(vol + 0.1, 2))
                    set_audio_prefs(volume=vol)
                    play_sound("click")
                    _persist()
                elif vol_card.collidepoint(event.pos):
                    vol = 0.0 if vol >= 0.95 else min(1.0, round(vol + 0.25, 2))
                    set_audio_prefs(volume=vol)
                    play_sound("click")
                    _persist()
                elif lang_card.collidepoint(event.pos):
                    play_sound("click")
                    lang = "ru" if lang == "en" else "en"
                    _persist()
                elif fps_card.collidepoint(event.pos):
                    play_sound("click")
                    show_fps = not show_fps
                    _persist()
                elif mus_card.collidepoint(event.pos):
                    mus_en = not mus_en
                    set_audio_prefs(music_enabled=mus_en)
                    play_sound("click")
                    _persist()
                elif shk_card.collidepoint(event.pos):
                    shk_en = not shk_en
                    set_audio_prefs(shake_enabled=shk_en)
                    play_sound("click")
                    _persist()
                elif tt_hit.collidepoint(event.pos):
                    play_sound("powerup")
                    try:
                        webbrowser.open(TIKTOK_URL, new=2)
                    except Exception:
                        pass
                    status_msg = loc["tiktok_opened"]
                    status_timer = 2.5
                elif back_btn.collidepoint(event.pos):
                    play_sound("click")
                    _persist()
                    return lang, show_fps
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    play_sound("click")
                    _persist()
                    return lang, show_fps

        screen.fill(ar["bg"])
        draw_text(screen, loc["settings"], f_big, PLAYER_COLOR, sw // 2, int(sh * 0.075))

        pad_x = int(16 * scale)

        lang_p = get_panel_surface(lang_card.width, lang_card.height, PLAYER_COLOR, border_w, fill_col=ar["panel"])
        screen.blit(lang_p, lang_card)
        draw_text(screen, loc["language"], f_small, DIM_TEXT, lang_card.left + pad_x, lang_card.centery - f_small.get_height() // 2, center=False)
        lv_img = get_cached_text(loc["lang_value"], f_main, BONUS_COLOR)
        screen.blit(lv_img, (lang_card.right - pad_x - lv_img.get_width(), lang_card.centery - lv_img.get_height() // 2))

        fps_p = get_panel_surface(fps_card.width, fps_card.height, PLAYER_COLOR if show_fps else ar["border"], border_w, fill_col=ar["panel"])
        screen.blit(fps_p, fps_card)
        draw_text(screen, loc["show_fps"], f_small, DIM_TEXT, fps_card.left + pad_x, fps_card.centery - f_small.get_height() // 2, center=False)
        fps_v = get_cached_text(loc["on"] if show_fps else loc["off"], f_main, PLAYER_COLOR if show_fps else DIM_TEXT)
        screen.blit(fps_v, (fps_card.right - pad_x - fps_v.get_width(), fps_card.centery - fps_v.get_height() // 2))

        vol_p = get_panel_surface(vol_card.width, vol_card.height, BONUS_COLOR, border_w, fill_col=ar["panel"])
        screen.blit(vol_p, vol_card)
        draw_text(screen, loc["volume"], f_small, DIM_TEXT, vol_card.left + pad_x, vol_card.centery - f_small.get_height() // 2, center=False)
        pct = int(round(vol * 100))
        vol_v = get_cached_text(f"{pct}%", f_main, BONUS_COLOR if pct > 0 else DIM_TEXT)
        screen.blit(vol_v, (vol_minus_btn.left - int(10 * scale) - vol_v.get_width(), vol_card.centery - vol_v.get_height() // 2))
        screen.blit(get_button_texture(vol_minus_btn.width, vol_minus_btn.height, ar["panel"], BONUS_COLOR, border_w, "-", f_btn, BONUS_COLOR), vol_minus_btn)
        screen.blit(get_button_texture(vol_plus_btn.width, vol_plus_btn.height, ar["panel"], BONUS_COLOR, border_w, "+", f_btn, BONUS_COLOR), vol_plus_btn)

        mus_p = get_panel_surface(mus_card.width, mus_card.height, PLAYER_COLOR if mus_en else ar["border"], border_w, fill_col=ar["panel"])
        screen.blit(mus_p, mus_card)
        draw_text(screen, loc["music"], f_small, DIM_TEXT, mus_card.left + pad_x, mus_card.centery - f_small.get_height() // 2, center=False)
        mus_v = get_cached_text(loc["on"] if mus_en else loc["off"], f_main, PLAYER_COLOR if mus_en else DIM_TEXT)
        screen.blit(mus_v, (mus_card.right - pad_x - mus_v.get_width(), mus_card.centery - mus_v.get_height() // 2))

        shk_p = get_panel_surface(shk_card.width, shk_card.height, PLAYER_COLOR if shk_en else ar["border"], border_w, fill_col=ar["panel"])
        screen.blit(shk_p, shk_card)
        draw_text(screen, loc["shake"], f_small, DIM_TEXT, shk_card.left + pad_x, shk_card.centery - f_small.get_height() // 2, center=False)
        shk_v = get_cached_text(loc["on"] if shk_en else loc["off"], f_main, PLAYER_COLOR if shk_en else DIM_TEXT)
        screen.blit(shk_v, (shk_card.right - pad_x - shk_v.get_width(), shk_card.centery - shk_v.get_height() // 2))

        _draw_tiktok_badge(screen, sw // 2, tt_center_y, scale, loc["creator_socials"], f_small, border_w, ar["panel"])

        if status_msg:
            draw_text(screen, status_msg, f_small, LUMEN_COLOR, sw // 2, tt_center_y - int(46 * scale))

        back_tex = get_button_texture(back_btn.width, back_btn.height, PLAYER_COLOR, None, 0, loc["back"], f_btn, ar["bg"])
        screen.blit(back_tex, back_btn)

        fps_tracker.draw(screen, show_fps, sw, scale)
        pygame.display.flip()


def get_tutorial_layout(sw, sh, scale, show_fps):
    dlg_h = int(190 * scale)
    dlg_w = min(sw - int(32 * scale), int(500 * scale))
    dialog_rect = pygame.Rect((sw - dlg_w) // 2, sh - dlg_h - int(28 * scale), dlg_w, dlg_h)
    skip_top = int((76 if show_fps else 36) * scale)
    skip_btn = pygame.Rect(sw - int(168 * scale), skip_top, int(148 * scale), int(46 * scale))
    act_btn = pygame.Rect(dialog_rect.right - int(160 * scale), dialog_rect.bottom - int(56 * scale), int(144 * scale), int(44 * scale))
    return skip_btn, act_btn, dialog_rect


def get_tutorial_static_panel(sw, sh, scale, show_fps, lang, step_idx, arena_skin=None):
    ar = _get_arena_skin(arena_skin["id"] if isinstance(arena_skin, dict) else arena_skin)
    loc = LOCALES[lang]
    steps = loc["tutorial_steps"]
    skip_btn, act_btn, dialog_rect = get_tutorial_layout(sw, sh, scale, show_fps)
    f_small = get_font(22, scale)
    f_dialog = get_font(24, scale)
    border_w = max(2, int(round(2 * scale)))

    panel_surf = pygame.Surface((sw, sh))
    panel_surf.set_colorkey((1, 1, 1))
    panel_surf.fill((1, 1, 1))

    skip_tex = get_button_texture(skip_btn.width, skip_btn.height, ar["panel"], ar["border"], border_w, loc["skip"], f_small, DIM_TEXT)
    panel_surf.blit(skip_tex, skip_btn)

    dlg_panel = get_panel_surface(dialog_rect.width, dialog_rect.height, PLAYER_COLOR, border_w, fill_col=ar["panel"])
    panel_surf.blit(dlg_panel, dialog_rect)

    pad_18 = int(18 * scale)
    step_data = steps[step_idx]
    lines = build_wrapped_lines(step_data["text"], f_dialog, max(60, dialog_rect.width - int(36 * scale)))
    draw_text(panel_surf, loc["pilot_name"], f_small, PLAYER_COLOR, dialog_rect.left + pad_18, dialog_rect.top + int(16 * scale), center=False)
    draw_text(panel_surf, f"{step_idx + 1}/{len(steps)}", f_small, DIM_TEXT, dialog_rect.right - int(26 * scale), dialog_rect.top + int(24 * scale))
    draw_wrapped_cached(panel_surf, lines, f_dialog, TEXT_COLOR, dialog_rect.left + pad_18, dialog_rect.top + int(44 * scale), line_spacing=max(4, int(5 * scale)))
    panel_surf = _to_display(panel_surf, alpha=False)
    return panel_surf, skip_btn, act_btn, dialog_rect, f_small, f_dialog


def run_tutorial(fps_tracker, lang, show_fps, player_skin=None, arena_skin=None):
    dbg("TUTORIAL: Entering tutorial.")
    set_music_mood("calm", volume=0.45)
    ar = _get_arena_skin(arena_skin["id"] if isinstance(arena_skin, dict) else arena_skin)
    loc = LOCALES[lang]
    steps = loc["tutorial_steps"]

    player_x = 0.5
    player_y = 0.68
    target_x = None
    step_idx = 0
    practice_done = False
    warn_timer = 0.0
    step_cooldown = 0.14
    t = 0.0
    spawn_acc = 0.0
    tut_particles = [
        Particle(
            random.uniform(0.08, 0.92),
            random.uniform(0.1, 0.72),
            random.uniform(-0.05, 0.05),
            random.uniform(-0.20, -0.09),
            random.choice((PLAYER_COLOR, BONUS_COLOR, GUIDE_COLOR)),
            random.uniform(2.5, 4.0),
            random.uniform(1.4, 2.6),
        )
        for _ in range(4)
    ]
    tut_rings = [PulseRing() for _ in range(2)]

    enemy_y = -0.08
    enemy_x = 0.5
    enemy_base_x = 0.5
    dasher_y = -0.08
    dasher_x = 0.5
    dasher_boosted = False
    bonus_x = 0.72
    bonus_base_y = player_y
    bonus_y = bonus_base_y
    aux_x = 0.30
    aux_y = player_y
    shield_active = False
    magnet_active = False
    slow_active = False
    pulse_fired = False
    phase_cur = "A"
    od_charge = 0
    start_x = player_x

    sw, sh, scale = get_layout()
    p_side = max(36, int(round(48 * scale)))
    e_side = max(36, int(round(52 * scale)))
    h_side = max(44, int(round(64 * scale)))
    b_diam = max(26, int(round(36 * scale)))

    etex = get_enemy_texture(e_side, "normal")
    dtex = get_enemy_texture(e_side, "dasher")
    ztex = get_enemy_texture(e_side, "zigzag")
    htex = get_enemy_texture(h_side, "heavy")
    btex_gold = get_bonus_texture(b_diam, "gold", bg_col=ar["bg"])
    btex_shield = get_bonus_texture(b_diam, "shield", bg_col=ar["bg"])
    btex_magnet = get_bonus_texture(b_diam, "magnet", bg_col=ar["bg"])
    btex_slow = get_bonus_texture(b_diam, "slow", bg_col=ar["bg"])
    btex_pulse = get_bonus_texture(b_diam, "pulse", bg_col=ar["bg"])
    ltex = get_lumen_texture(b_diam, bg_col=ar["bg"])

    cached_panel_key = None
    static_panel = None
    skip_btn = None
    act_btn = None
    dialog_rect = None
    f_small = None
    f_dialog = None
    f_hint = None

    def _rebuild_step_ui():
        nonlocal sw, sh, scale, p_side, e_side, h_side, b_diam
        nonlocal etex, dtex, ztex, htex, btex_gold, btex_shield, btex_magnet, btex_slow, btex_pulse, ltex
        nonlocal cached_panel_key, static_panel, skip_btn, act_btn, dialog_rect, f_small, f_dialog, f_hint
        sw, sh, scale = get_layout()
        p_side = max(36, int(round(48 * scale)))
        e_side = max(36, int(round(52 * scale)))
        h_side = max(44, int(round(64 * scale)))
        b_diam = max(26, int(round(36 * scale)))

        etex = get_enemy_texture(e_side, "normal")
        dtex = get_enemy_texture(e_side, "dasher")
        ztex = get_enemy_texture(e_side, "zigzag")
        htex = get_enemy_texture(h_side, "heavy")
        btex_gold = get_bonus_texture(b_diam, "gold", bg_col=ar["bg"])
        btex_shield = get_bonus_texture(b_diam, "shield", bg_col=ar["bg"])
        btex_magnet = get_bonus_texture(b_diam, "magnet", bg_col=ar["bg"])
        btex_slow = get_bonus_texture(b_diam, "slow", bg_col=ar["bg"])
        btex_pulse = get_bonus_texture(b_diam, "pulse", bg_col=ar["bg"])
        ltex = get_lumen_texture(b_diam, bg_col=ar["bg"])

        f_hint = get_font(22, scale)
        panel_key = (sw, sh, round(scale, 2), show_fps, lang, step_idx, ar["id"])
        if panel_key != cached_panel_key:
            static_panel, skip_btn, act_btn, dialog_rect, f_small, f_dialog = get_tutorial_static_panel(
                sw, sh, scale, show_fps, lang, step_idx, arena_skin=ar
            )
            cached_panel_key = panel_key

    def setup_step(idx):
        nonlocal step_idx, practice_done, warn_timer, step_cooldown, target_x, start_x
        nonlocal enemy_y, enemy_x, enemy_base_x, dasher_y, dasher_x, dasher_boosted
        nonlocal bonus_x, bonus_base_y, bonus_y, aux_x, aux_y
        nonlocal shield_active, magnet_active, slow_active, pulse_fired, phase_cur, od_charge

        step_idx = max(0, min(len(steps) - 1, idx))
        mode = steps[step_idx]["mode"]
        practice_done = mode in ("hero", "modes2p", "ready")
        warn_timer = 0.0
        step_cooldown = 0.14
        target_x = None
        start_x = player_x
        enemy_y = -0.08
        enemy_x = player_x
        enemy_base_x = player_x
        dasher_y = -0.08
        dasher_x = player_x
        dasher_boosted = False
        bonus_base_y = player_y
        bonus_y = bonus_base_y
        shield_active = False
        magnet_active = False
        slow_active = False
        pulse_fired = False
        phase_cur = "A"
        od_charge = 0

        if mode == "bonus":
            bonus_x = 0.24 if player_x > 0.5 else 0.76
        elif mode == "shield":
            bonus_x = 0.26 if player_x > 0.5 else 0.74
        elif mode == "magnet":
            bonus_x = 0.25 if player_x > 0.5 else 0.75
            aux_x = 0.78 if bonus_x < 0.5 else 0.22
        elif mode == "slow":
            bonus_x = 0.25 if player_x > 0.5 else 0.75
            enemy_x = 0.75 if bonus_x < 0.5 else 0.25
        elif mode == "pulse":
            bonus_x = 0.25 if player_x > 0.5 else 0.75
            aux_x = 0.76 if bonus_x < 0.5 else 0.24
            enemy_x = bonus_x
        elif mode == "phase":
            enemy_x = player_x
            phase_cur = "B"
        elif mode == "overdrive":
            enemy_x = player_x
            od_charge = 75

        _rebuild_step_ui()

    def _trigger_ring(nx, ny, col, max_r=38.0):
        for r in tut_rings:
            if not r.alive:
                r.reset(nx, ny, col, max_r=max_r, duration=0.28, active=True)
                return

    setup_step(0)


    while True:
        dt = fps_tracker.tick()
        t += dt
        if step_cooldown > 0.0:
            step_cooldown = max(0.0, step_cooldown - dt)
        if warn_timer > 0.0:
            warn_timer = max(0.0, warn_timer - dt)

        sw, sh, scale = get_layout()
        if (sw, sh, round(scale, 2), show_fps, lang, step_idx, ar["id"]) != cached_panel_key:
            _rebuild_step_ui()

        mode = steps[step_idx]["mode"]
        is_last = step_idx == len(steps) - 1
        border_w = max(2, int(round(2 * scale)))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                raise QuitRequested()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                if skip_btn.collidepoint((mx, my)):
                    play_sound("click")
                    dbg("TUTORIAL: Skipped by user.")
                    return False
                if mode == "phase" and not practice_done:
                    ph_rect = pygame.Rect(dialog_rect.left + int(18 * scale), act_btn.top, int(112 * scale), act_btn.height)
                    if ph_rect.collidepoint((mx, my)):
                        phase_cur = "B" if phase_cur == "A" else "A"
                        play_sound("dash")
                        continue
                if act_btn.collidepoint((mx, my)):
                    if step_cooldown > 0.0:
                        continue
                    if practice_done:
                        play_sound("click")
                        if is_last:
                            dbg("TUTORIAL: Completed -> start game.")
                            return True
                        setup_step(step_idx + 1)
                    else:
                        play_sound("click")
                        warn_timer = 1.1
                elif not dialog_rect.collidepoint((mx, my)):
                    if mode == "phase" and not practice_done:
                        phase_cur = "B" if phase_cur == "A" else "A"
                        play_sound("dash")
                    target_x = max(0.10, min(0.90, mx / max(1, sw)))
            elif event.type == pygame.MOUSEMOTION:
                mx, my = event.pos
                if any(event.buttons) and not dialog_rect.collidepoint((mx, my)):
                    target_x = max(0.10, min(0.90, mx / max(1, sw)))
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    play_sound("click")
                    return False
                elif event.key == pygame.K_SPACE:
                    if mode == "phase" and not practice_done:
                        phase_cur = "B" if phase_cur == "A" else "A"
                        play_sound("dash")
                    elif practice_done and step_cooldown <= 0.0:
                        play_sound("click")
                        if is_last:
                            return True
                        setup_step(step_idx + 1)
                elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    if step_cooldown <= 0.0 and practice_done:
                        play_sound("click")
                        if is_last:
                            return True
                        setup_step(step_idx + 1)
                elif event.key == pygame.K_LEFT:
                    target_x = max(0.10, player_x - 0.14)
                elif event.key == pygame.K_RIGHT:
                    target_x = min(0.90, player_x + 0.14)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            target_x = max(0.10, player_x - 0.75 * dt)
        elif keys[pygame.K_RIGHT]:
            target_x = min(0.90, player_x + 0.75 * dt)

        prev_x = player_x
        if target_x is not None:
            player_x = target_x
            target_x = None
        player_x = max(0.10, min(0.90, player_x))
        look_x = max(-1.0, min(1.0, (player_x - prev_x) * 45.0))


        if ANIMATE_UI:
            spawn_acc += dt
            if spawn_acc >= 0.45:
                spawn_acc = 0.0
                for p in tut_particles:
                    if not p.alive or p.ny < -0.04:
                        _recycle_particle(p)
                        break
            for p in tut_particles:
                p.update(dt)
            for r in tut_rings:
                r.update(dt)

        bonus_y = bonus_base_y + (math.sin(t * 5.0) * 0.015 if ANIMATE_UI else 0.0)
        p_norm_w = p_side / max(1, sw)
        p_norm_h = p_side / max(1, sh)
        e_norm_w = e_side / max(1, sw)
        e_norm_h = e_side / max(1, sh)
        b_norm_w = b_diam / max(1, sw)
        b_norm_h = b_diam / max(1, sh)

        if mode == "move":
            if abs(player_x - start_x) >= 0.10:
                practice_done = True
        elif mode == "dodge":
            if not practice_done:
                enemy_y += 0.52 * dt
                if abs(enemy_x - player_x) < (p_norm_w + e_norm_w) * 0.52 and abs(enemy_y - player_y) < (p_norm_h + e_norm_h) * 0.52:
                    play_sound("hit")
                    spawn_burst(tut_particles, player_x, player_y, ENEMY_COLOR, count=6, speed=0.35, max_pool=12)
                    enemy_y = -0.08
                    enemy_x = player_x
                elif enemy_y > player_y + 0.08:
                    practice_done = True
                    play_sound("bonus")
        elif mode == "bonus":
            if not practice_done:
                if abs(player_x - bonus_x) < (p_norm_w + b_norm_w) * 0.62 and abs(player_y - bonus_y) < (p_norm_h + b_norm_h) * 0.62:
                    practice_done = True
                    play_sound("bonus")
                    _trigger_ring(bonus_x, bonus_y, BONUS_COLOR, max_r=38.0)
                    spawn_burst(tut_particles, bonus_x, bonus_y, BONUS_COLOR, count=6, speed=0.35, max_pool=12)
        elif mode == "dasher":
            if not practice_done:
                spd = 0.92 if dasher_boosted else 0.42
                dasher_y += spd * dt
                if not dasher_boosted and dasher_y >= player_y * 0.48:
                    dasher_boosted = True
                    play_sound("dash")
                    _trigger_ring(dasher_x, dasher_y, DASHER_COLOR, max_r=34.0)
                if abs(dasher_x - player_x) < (p_norm_w + e_norm_w) * 0.50 and abs(dasher_y - player_y) < (p_norm_h + e_norm_h) * 0.50:
                    play_sound("hit")
                    dasher_y = -0.08
                    dasher_x = player_x
                    dasher_boosted = False
                elif dasher_y > player_y + 0.09:
                    practice_done = True
                    play_sound("bonus")
        elif mode == "zigzag":
            if not practice_done:
                enemy_y += 0.44 * dt
                enemy_x = max(0.14, min(0.86, enemy_base_x + math.sin(enemy_y * 12.0) * 0.22))
                if abs(enemy_x - player_x) < (p_norm_w + e_norm_w) * 0.50 and abs(enemy_y - player_y) < (p_norm_h + e_norm_h) * 0.50:
                    play_sound("hit")
                    enemy_y = -0.08
                    enemy_base_x = player_x
                    enemy_x = enemy_base_x
                elif enemy_y > player_y + 0.09:
                    practice_done = True
                    play_sound("bonus")
        elif mode == "heavy":
            if not practice_done:
                h_norm_w = h_side / max(1, sw)
                h_norm_h = h_side / max(1, sh)
                enemy_y += 0.36 * dt
                if abs(enemy_x - player_x) < (p_norm_w + h_norm_w) * 0.52 and abs(enemy_y - player_y) < (p_norm_h + h_norm_h) * 0.52:
                    play_sound("hit")
                    enemy_y = -0.08
                    enemy_x = player_x
                elif enemy_y > player_y + 0.10:
                    practice_done = True
                    play_sound("bonus")
        elif mode == "shield":
            if not practice_done:
                if not shield_active and abs(player_x - bonus_x) < (p_norm_w + b_norm_w) * 0.62 and abs(player_y - bonus_y) < (p_norm_h + b_norm_h) * 0.62:
                    shield_active = True
                    enemy_y = -0.08
                    enemy_x = player_x
                    play_sound("powerup")
                    _trigger_ring(bonus_x, bonus_y, SHIELD_COLOR, max_r=40.0)
                if shield_active:
                    enemy_y += 0.54 * dt
                    if abs(enemy_x - player_x) < (p_norm_w + e_norm_w) * 0.52 and abs(enemy_y - player_y) < (p_norm_h + e_norm_h) * 0.52:
                        shield_active = False
                        practice_done = True
                        play_sound("shield_break")
                        _trigger_ring(player_x, player_y, SHIELD_COLOR, max_r=44.0)
                        spawn_burst(tut_particles, player_x, player_y, SHIELD_COLOR, count=7, speed=0.40, max_pool=12)
                    elif enemy_y > 1.05:
                        enemy_y = -0.08
                        enemy_x = player_x
        elif mode == "magnet":
            if not practice_done:
                if not magnet_active and abs(player_x - bonus_x) < (p_norm_w + b_norm_w) * 0.62 and abs(player_y - bonus_y) < (p_norm_h + b_norm_h) * 0.62:
                    magnet_active = True
                    play_sound("powerup")
                    _trigger_ring(bonus_x, bonus_y, MAGNET_COLOR, max_r=42.0)
                if magnet_active:
                    aux_x += (player_x - aux_x) * min(1.0, 9.0 * dt)
                    aux_y += (player_y - aux_y) * min(1.0, 9.0 * dt)
                    if math.hypot(player_x - aux_x, player_y - aux_y) < 0.055:
                        practice_done = True
                        play_sound("bonus")
                        _trigger_ring(player_x, player_y, BONUS_COLOR, max_r=38.0)
                        spawn_burst(tut_particles, player_x, player_y, BONUS_COLOR, count=6, speed=0.35, max_pool=12)
        elif mode == "slow":
            if not practice_done:
                if not slow_active and abs(player_x - bonus_x) < (p_norm_w + b_norm_w) * 0.62 and abs(player_y - bonus_y) < (p_norm_h + b_norm_h) * 0.62:
                    slow_active = True
                    enemy_y = -0.08
                    play_sound("powerup")
                    _trigger_ring(bonus_x, bonus_y, SLOW_COLOR, max_r=40.0)
                if slow_active:
                    enemy_y += 0.22 * dt
                    if abs(enemy_x - player_x) < (p_norm_w + e_norm_w) * 0.50 and abs(enemy_y - player_y) < (p_norm_h + e_norm_h) * 0.50:
                        slow_active = False
                        enemy_y = -0.08
                        play_sound("hit")
                    elif enemy_y > player_y + 0.09:
                        practice_done = True
                        play_sound("bonus")
        elif mode == "pulse":
            if not practice_done:
                if not pulse_fired and abs(player_x - bonus_x) < (p_norm_w + b_norm_w) * 0.62 and abs(player_y - bonus_y) < (p_norm_h + b_norm_h) * 0.62:
                    pulse_fired = True
                    play_sound("powerup")
                    _trigger_ring(player_x, player_y, PULSE_COLOR, max_r=64.0)
                    spawn_burst(tut_particles, enemy_x, enemy_y, PULSE_COLOR, count=6, speed=0.38, max_pool=12)
                if pulse_fired and abs(player_x - aux_x) < (p_norm_w + b_norm_w) * 0.62 and abs(player_y - aux_y) < (p_norm_h + b_norm_h) * 0.62:
                    practice_done = True
                    play_sound("bonus")
                    _trigger_ring(aux_x, aux_y, LUMEN_COLOR, max_r=42.0)
                    spawn_burst(tut_particles, aux_x, aux_y, LUMEN_COLOR, count=6, speed=0.38, max_pool=12)
        elif mode == "phase":
            if not practice_done:
                enemy_x = player_x
                enemy_y += 0.30 * dt
                if abs(enemy_x - player_x) < (p_norm_w + e_norm_w) * 0.55 and abs(enemy_y - player_y) < (p_norm_h + e_norm_h) * 0.55:
                    if phase_cur == "B":
                        practice_done = True
                        play_sound("bonus")
                        _trigger_ring(enemy_x, enemy_y, PHASE_B_COL, max_r=46.0)
                        spawn_burst(tut_particles, enemy_x, enemy_y, PHASE_B_COL, count=7, speed=0.40, max_pool=12)
                    else:
                        enemy_y = -0.08
                        play_sound("hit")
                elif enemy_y > player_y + 0.08:
                    enemy_y = -0.08
        elif mode == "overdrive":
            if not practice_done:
                enemy_x = player_x
                enemy_y += 0.36 * dt
                od_charge = min(100.0, od_charge + 35.0 * dt)
                if od_charge >= 100.0:
                    practice_done = True
                    play_sound("powerup")
                    _trigger_ring(player_x, player_y, BONUS_COLOR, max_r=72.0)
                    spawn_burst(tut_particles, enemy_x, enemy_y, BONUS_COLOR, count=8, speed=0.45, max_pool=12)
                elif enemy_y > 1.05:
                    enemy_y = -0.08





        screen.fill(ar["bg"])
        if ANIMATE_UI:
            for p in tut_particles:
                p.draw(screen, sw, sh, scale, fast_rect=True)
            for r in tut_rings:
                r.draw(screen, sw, sh, scale)

        px = int(player_x * sw)
        py = int(player_y * sh)
        if mode in ("hero", "modes2p", "ready"):
            draw_hero_character(screen, px, py - int(18 * scale), 64.0, t, scale, talking=(mode == "hero"), skin=player_skin, has_shield=False)
            if mode == "modes2p":
                p2_x = int(max(0.14, min(0.86, player_x + 0.14)) * sw)
                draw_hero_character(screen, p2_x, py - int(18 * scale), 54.0, t + 0.6, scale, talking=False, skin=player_skin, has_shield=True)
        else:
            p_rect = pygame.Rect(px - p_side // 2, py - p_side // 2, p_side, p_side)
            sk = _get_player_skin(player_skin["id"] if isinstance(player_skin, dict) else player_skin)
            if sk.get("radiant"):
                _draw_radiant_halo(screen, px, py, p_side // 2, max(4, p_side // 8), t, scale)
            body_c = PHASE_A_COL if (mode == "phase" and phase_cur == "A") else (PHASE_B_COL if (mode == "phase" and phase_cur == "B") else sk["body"])
            screen.fill(body_c, p_rect)
            draw_game_player_face(
                screen,
                p_rect,
                look_x=look_x,
                has_shield=shield_active,
                dashing=magnet_active,
                skin=sk,
                phase=(phase_cur if mode == "phase" else None),
                t=t,
            )

        if mode == "dodge" and not practice_done:
            screen.blit(etex, (int(enemy_x * sw) - e_side // 2, int(enemy_y * sh) - e_side // 2))
        elif mode == "bonus" and not practice_done:
            screen.blit(btex_gold, (int(bonus_x * sw) - b_diam // 2, int(bonus_y * sh) - b_diam // 2))
        elif mode == "dasher" and not practice_done:
            screen.blit(dtex, (int(dasher_x * sw) - e_side // 2, int(dasher_y * sh) - e_side // 2))
        elif mode == "zigzag" and not practice_done:
            screen.blit(ztex, (int(enemy_x * sw) - e_side // 2, int(enemy_y * sh) - e_side // 2))
        elif mode == "heavy" and not practice_done:
            screen.blit(htex, (int(enemy_x * sw) - h_side // 2, int(enemy_y * sh) - h_side // 2))
        elif mode == "shield" and not practice_done:
            if not shield_active:
                screen.blit(btex_shield, (int(bonus_x * sw) - b_diam // 2, int(bonus_y * sh) - b_diam // 2))
            else:
                screen.blit(etex, (int(enemy_x * sw) - e_side // 2, int(enemy_y * sh) - e_side // 2))
        elif mode == "magnet" and not practice_done:
            if not magnet_active:
                screen.blit(btex_magnet, (int(bonus_x * sw) - b_diam // 2, int(bonus_y * sh) - b_diam // 2))
            screen.blit(btex_gold, (int(aux_x * sw) - b_diam // 2, int(aux_y * sh) - b_diam // 2))
        elif mode == "slow" and not practice_done:
            if not slow_active:
                screen.blit(btex_slow, (int(bonus_x * sw) - b_diam // 2, int(bonus_y * sh) - b_diam // 2))
            else:
                screen.blit(etex, (int(enemy_x * sw) - e_side // 2, int(enemy_y * sh) - e_side // 2))
        elif mode == "pulse" and not practice_done:
            if not pulse_fired:
                screen.blit(btex_pulse, (int(bonus_x * sw) - b_diam // 2, int(bonus_y * sh) - b_diam // 2))
                screen.blit(etex, (int(enemy_x * sw) - e_side // 2, int(enemy_y * sh) - e_side // 2))
            screen.blit(ltex, (int(aux_x * sw) - b_diam // 2, int(aux_y * sh) - b_diam // 2))
        elif mode == "phase" and not practice_done:
            p_etex = get_enemy_texture(e_side, "normal", phase="B")
            screen.blit(p_etex, (int(enemy_x * sw) - e_side // 2, int(enemy_y * sh) - e_side // 2))
        elif mode == "od" and not practice_done:
            screen.blit(etex, (int(enemy_x * sw) - e_side // 2, int(enemy_y * sh) - e_side // 2))

        if static_panel is not None:
            screen.blit(static_panel, (0, 0))

        hint_y = dialog_rect.top - int(32 * scale)
        if warn_timer > 0.0:
            draw_text(screen, loc["do_action_first"], f_hint, ENEMY_COLOR, sw // 2, hint_y)
        elif practice_done and mode not in ("hero", "modes2p", "ready"):
            draw_text(screen, loc["practice_done"], f_hint, BONUS_COLOR, sw // 2, hint_y)
        else:
            hint_map = {
                "move": loc["drag_hint"],
                "dodge": loc["dodge_hint"],
                "bonus": loc["grab_hint"],
                "dasher": loc["dasher_hint"],
                "zigzag": loc["zigzag_hint"],
                "heavy": loc["heavy_hint"],
                "shield": loc["shield_hint"],
                "magnet": loc["magnet_hint"],
                "slow": loc["slow_hint"],
                "pulse": loc["pulse_hint"],
                "phase": loc["phase_hint"],
                "od": loc["od_hint"],
                "modes2p": loc["modes_hint"],
            }
            if mode in hint_map:
                draw_text(screen, hint_map[mode], f_hint, GUIDE_COLOR, sw // 2, hint_y)

        if mode == "phase" and not practice_done:
            ph_col = PHASE_A_COL if phase_cur == "A" else PHASE_B_COL
            ph_rect = pygame.Rect(dialog_rect.left + int(18 * scale), act_btn.top, int(112 * scale), act_btn.height)
            screen.blit(get_button_texture(ph_rect.width, ph_rect.height, ar["panel"], ph_col, border_w, f"{loc['phase_btn']} {phase_cur}", f_small, ph_col), ph_rect)
        elif mode == "overdrive" and not practice_done:
            draw_text(
                screen,
                f"{loc['overdrive_tag']}: {int(od_charge)}%",
                f_small,
                BONUS_COLOR,
                dialog_rect.left + int(18 * scale),
                act_btn.centery - f_small.get_height() // 2,
                center=False,
            )



        if is_last:
            btn_fill, btn_border, btn_text, btn_tcol = BONUS_COLOR, None, loc["start_btn"], ar["bg"]
        elif practice_done:
            btn_fill, btn_border, btn_text, btn_tcol = PLAYER_COLOR, None, loc["next_btn"], ar["bg"]
        else:
            btn_fill, btn_border, btn_text, btn_tcol = ar["panel"], ar["border"], loc["next_btn"], DIM_TEXT

        act_tex = get_button_texture(act_btn.width, act_btn.height, btn_fill, btn_border, border_w, btn_text, f_small, btn_tcol)
        screen.blit(act_tex, act_btn)

        fps_tracker.draw(screen, show_fps, sw, scale)
        pygame.display.flip()


def run_menu(
    fps_tracker,
    lang,
    show_fps,
    best_score,
    lumens=0,
    player_skin=None,
    arena_skin=None,
    initial_t=0.0,
    stars=None,
    particles=None,
    game_mode="solo",
    perk_idx=0,
    stats=None,
    tasks=None,
    claimed_achievements=None,
):
    dbg("MENU: Entering main menu.")
    set_music_mood("calm", volume=0.45)
    t = initial_t
    ar = _get_arena_skin(arena_skin["id"] if isinstance(arena_skin, dict) else arena_skin)
    menu_stars = stars if isinstance(stars, list) and len(stars) > 0 else make_stars(8)
    menu_particles = particles if isinstance(particles, list) and len(particles) > 0 else [
        Particle(
            random.uniform(0.08, 0.92),
            random.uniform(0.15, 0.95),
            random.uniform(-0.06, 0.06),
            random.uniform(-0.22, -0.10),
            random.choice((PLAYER_COLOR, BONUS_COLOR, GUIDE_COLOR)),
            random.uniform(2.8, 4.0),
            random.uniform(1.6, 2.8),
        )
        for _ in range(4)
    ]

    guide_mode = False
    guide_text = ""
    guide_timer = 0.0
    cur_mode = game_mode if game_mode in ("solo", "coop", "vs") else "solo"
    cur_perk = int(perk_idx) % len(RUN_PERKS)

    st_map = dict(_default_stats())
    if isinstance(stats, dict):
        st_map.update(stats)
    task_list = _sanitize_tasks(tasks, st_map.get("completed_tasks", 0))
    claimed_list = list(claimed_achievements) if isinstance(claimed_achievements, list) else []

    while True:
        dt = fps_tracker.tick()
        t += dt
        if guide_timer > 0.0:
            guide_timer = max(0.0, guide_timer - dt)
            if guide_timer == 0.0:
                guide_text = ""

        loc = LOCALES[lang]
        sw, sh, scale = get_layout()
        play_btn, tasks_btn, ach_btn, chests_btn, shop_btn, tut_btn, set_btn, sup_btn, guide_btn = get_menu_buttons(sw, sh, scale)
        mode_rects, perk_rect = get_mode_perk_rects(sw, sh, scale)

        if ANIMATE_UI:
            for p in menu_particles:
                p.update(dt)
                if not p.alive or p.ny < -0.04:
                    _recycle_particle(p)

        def _show_guide(msg):
            nonlocal guide_text, guide_timer
            play_sound("click")
            guide_text = msg
            guide_timer = 4.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                raise QuitRequested()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if guide_btn.collidepoint(event.pos):
                    play_sound("click")
                    guide_mode = not guide_mode
                    guide_text = loc["guide_banner"] if guide_mode else ""
                    guide_timer = 4.0 if guide_mode else 0.0
                    continue

                if guide_mode:
                    matched_guide = None
                    for m_k, mr in mode_rects:
                        if mr.collidepoint(event.pos):
                            matched_guide = loc["guide_modes"]
                            break
                    if matched_guide is None and perk_rect.collidepoint(event.pos):
                        matched_guide = loc["guide_perk"]
                    elif matched_guide is None and play_btn.collidepoint(event.pos):
                        matched_guide = loc["guide_play"]
                    elif matched_guide is None and tasks_btn.collidepoint(event.pos):
                        matched_guide = loc["guide_tasks"]
                    elif matched_guide is None and ach_btn.collidepoint(event.pos):
                        matched_guide = loc["guide_ach"]
                    elif matched_guide is None and chests_btn.collidepoint(event.pos):
                        matched_guide = loc["guide_chests"]
                    elif matched_guide is None and shop_btn.collidepoint(event.pos):
                        matched_guide = loc["guide_shop"]
                    elif matched_guide is None and tut_btn.collidepoint(event.pos):
                        matched_guide = loc["guide_tut"]
                    elif matched_guide is None and set_btn.collidepoint(event.pos):
                        matched_guide = loc["guide_set"]
                    elif matched_guide is None and sup_btn.collidepoint(event.pos):
                        matched_guide = loc["guide_sup"]
                    _show_guide(matched_guide or loc["guide_banner"])
                    continue

                for m_k, mr in mode_rects:
                    if mr.collidepoint(event.pos):
                        play_sound("click")
                        cur_mode = m_k
                        break
                else:
                    if perk_rect.collidepoint(event.pos):
                        play_sound("click")
                        cur_perk = (cur_perk + 1) % len(RUN_PERKS)
                    elif play_btn.collidepoint(event.pos):
                        play_sound("click")
                        return "play", menu_stars, cur_mode, cur_perk
                    elif tasks_btn.collidepoint(event.pos):
                        play_sound("click")
                        return "tasks", menu_stars, cur_mode, cur_perk
                    elif ach_btn.collidepoint(event.pos):
                        play_sound("click")
                        return "achievements", menu_stars, cur_mode, cur_perk
                    elif chests_btn.collidepoint(event.pos):
                        play_sound("click")
                        return "chests", menu_stars, cur_mode, cur_perk
                    elif shop_btn.collidepoint(event.pos):
                        play_sound("click")
                        return "shop", menu_stars, cur_mode, cur_perk
                    elif tut_btn.collidepoint(event.pos):
                        play_sound("click")
                        return "tutorial", menu_stars, cur_mode, cur_perk
                    elif set_btn.collidepoint(event.pos):
                        play_sound("click")
                        return "settings", menu_stars, cur_mode, cur_perk
                    elif sup_btn.collidepoint(event.pos):
                        play_sound("click")
                        return "support", menu_stars, cur_mode, cur_perk
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                    play_sound("click")
                    return "play", menu_stars, cur_mode, cur_perk
                elif event.key == pygame.K_ESCAPE:
                    raise QuitRequested()

        screen.fill(ar["bg"])
        draw_stars(screen, menu_stars, dt, sw, sh, scale, speed_mult=0.55, streak=False, arena=ar)
        if ANIMATE_UI:
            for p in menu_particles:
                p.draw(screen, sw, sh, scale, fast_rect=True)

        sway = int(round(math.sin(t * 2.1) * 5 * scale)) if ANIMATE_UI else 0
        draw_branded_logo(
            screen,
            sw // 2,
            int(sh * 0.175),
            int(sw * 0.88),
            int(sh * 0.21),
            scale,
            t=t,
            player_skin=player_skin,
            arena_skin=ar,
        )

        cl_tasks = _count_claimable_tasks(task_list, st_map)
        cl_achs = _count_claimable_achievements(st_map, claimed_list)

        draw_menu_buttons_and_best(
            screen,
            sw,
            sh,
            scale,
            loc,
            best_score,
            lumens,
            offset_y=0,
            sway_x=sway,
            game_mode=cur_mode,
            perk_idx=cur_perk,
            claimable_tasks=cl_tasks,
            claimable_achs=cl_achs,
            guide_mode=guide_mode,
        )

        if guide_text:
            f_g = get_font(16, scale)
            g_lines = build_wrapped_lines(guide_text, f_g, max(80, sw - int(56 * scale)))
            gh = len(g_lines) * (f_g.get_linesize() + 2) + int(12 * scale)
            g_rect = pygame.Rect(int(24 * scale), int(sh * 0.015), sw - int(48 * scale), gh)
            screen.blit(get_panel_surface(g_rect.width, g_rect.height, BONUS_COLOR, max(2, int(round(2 * scale))), fill_col=ar["panel"]), g_rect)
            draw_wrapped_cached(screen, g_lines, f_g, BONUS_COLOR, g_rect.left + int(10 * scale), g_rect.top + int(6 * scale), line_spacing=2)

        fps_tracker.draw(screen, show_fps, sw, scale)
        pygame.display.flip()


def run_game(
    fps_tracker,
    best_score,
    lang,
    show_fps,
    lumens=0,
    player_skin=None,
    arena_skin=None,
    trail_skin=None,
    upgrades=None,
    stars=None,
    game_mode="solo",
    perk_idx=0,
    stats=None,
):
    dbg(f"GAME: Starting game loop (mode={game_mode}, perk={perk_idx}).")
    set_music_mood("calm", volume=0.58)
    loc = LOCALES[lang]
    ar = _get_arena_skin(arena_skin["id"] if isinstance(arena_skin, dict) else arena_skin)
    p_skin = _get_player_skin(player_skin["id"] if isinstance(player_skin, dict) else player_skin)
    t_skin = _get_trail_skin(trail_skin["id"] if isinstance(trail_skin, dict) else trail_skin)
    upg = _sanitize_upgrades(upgrades)

    mode_str = game_mode if game_mode in ("solo", "coop", "vs") else "solo"
    perk_obj = RUN_PERKS[int(perk_idx) % len(RUN_PERKS)]
    perk_id = perk_obj["id"]

    run_stats = dict(_default_stats())
    if isinstance(stats, dict):
        run_stats.update(stats)
    run_stats["games"] = int(run_stats.get("games", 0)) + 1
    run_lumens_earned = 0
    run_phase_switches = 0
    run_near_misses = 0
    run_overdrives = 0
    run_bonuses = 0

    dash_cd_max = max(0.75, 1.45 - upg.get("dash_lvl", 0) * 0.22)
    dash_power_mult = 1.0 + upg.get("dash_power_lvl", 0) * 0.22
    magnet_dur_base = 5.5 + upg.get("magnet_lvl", 0) * 1.4
    magnet_rad_base = 0.26 + upg.get("magnet_rad_lvl", 0) * 0.055
    slow_dur_base = 4.5 + upg.get("slow_dur_lvl", 0) * 1.2
    pulse_rad_base = 0.24 + upg.get("pulse_rad_lvl", 0) * 0.05
    lumen_mult = 1 + upg.get("lumen_boost_lvl", 0)
    score_mult = (1.0 + upg.get("score_mult_lvl", 0) * 0.12) * (1.35 if perk_id == "risk_rush" else 1.0)
    combo_window_max = 1.6 + upg.get("combo_win_lvl", 0) * 0.35
    near_zone_mult = 1.0 + upg.get("near_zone_lvl", 0) * 0.28
    second_wind_avail = upg.get("second_wind_lvl", 0) > 0

    player_x = 0.42 if mode_str != "solo" else 0.5
    player_y = 0.84
    prev_player_x = player_x
    target_x = None
    dash_timer = 0.0
    dash_cooldown = 0.0
    dash_dir = 0.0

    p2_x = 0.68
    p2_y = 0.84
    p2_target_x = None
    p2_alive = (mode_str != "solo")
    p2_revive_prog = 0.0
    p2_score = 0

    has_shield = (upg.get("shield_lvl", 0) > 0)
    magnet_timer = 6.0 if upg.get("start_magnet_lvl", 0) > 0 else 0.0
    if perk_id == "magnet_aura":
        magnet_timer = max(magnet_timer, 7.0)
    slow_timer = 0.0
    pulse_timer = 0.0
    od_charge = 0.0
    if perk_id == "overdrive_plus":
        od_charge = 35.0
    phase_cur = "A"
    phase_cd = 0.0

    combo_count = 0
    combo_timer = 0.0

    enemies = []
    bonuses = []
    spawn_timer = 0.0
    bonus_timer = 1.0
    lumen_timer = 5.5
    score_acc = 0.0
    score = 0
    elapsed_run = 0.0
    survival_acc = 0.0
    shake_timer = 0.0
    shake_mag = 0.0
    hit_flash = 0.0
    current_music_mood = "calm"

    trail_pool = [TrailNode() for _ in range(10)]
    trail_idx = 0
    trail_emit_acc = 0.0

    particles = [Particle() for _ in range(18)]
    rings = [PulseRing() for _ in range(6)]
    tags = [FloatingTag() for _ in range(6)]

    wave_names = ("normal", "storm", "corridor", "breather")
    wave_idx = 0
    wave_timer = 0.0
    wave_dur = 12.0

    def _add_tag(nx, ny, txt, col):
        for tg in tags:
            if not tg.alive:
                tg.reset(nx, ny, txt, col, f_tag, life=0.72)
                return

    def _add_ring(nx, ny, col, max_r=42.0):
        for r in rings:
            if not r.alive:
                r.reset(nx, ny, col, max_r=max_r, duration=0.28, active=True)
                return

    def _add_score(pts, tag_x=None, tag_y=None, tag_txt=None, tag_col=BONUS_COLOR):
        nonlocal score, combo_count, combo_timer
        combo_count += 1
        combo_timer = combo_window_max
        mult = 1.0 + min(2.0, (combo_count - 1) * 0.15)
        gain = max(1, int(round(pts * score_mult * mult)))
        score += gain
        if mode_str == "vs" and not p2_alive:
            pass
        if tag_txt and tag_x is not None and tag_y is not None:
            _add_tag(tag_x, tag_y, tag_txt, tag_col)

    def _trigger_overdrive_blast(cx, cy):
        nonlocal od_charge, run_overdrives, shake_timer, shake_mag
        od_charge = 0.0
        run_overdrives += 1
        run_stats["overdrives"] = int(run_stats.get("overdrives", 0)) + 1
        play_sound("powerup")
        if _SHAKE_ENABLED:
            shake_timer = 0.22
            shake_mag = 7.0
        _add_ring(cx, cy, BONUS_COLOR, max_r=115.0)
        _add_tag(cx, cy - 0.05, loc["overdrive_tag"], BONUS_COLOR)
        spawn_burst(particles, cx, cy, BONUS_COLOR, count=10, speed=0.58, max_pool=18)
        kept = []
        for e in enemies:
            if math.hypot(e["x"] - cx, e["y"] - cy) <= 0.34:
                _add_score(25, e["x"], e["y"], "+25", BONUS_COLOR)
                spawn_burst(particles, e["x"], e["y"], e["color"], count=5, speed=0.42, max_pool=18)
            else:
                kept.append(e)
        enemies[:] = kept

    def _trigger_pulse_blast(cx, cy):
        nonlocal shake_timer, shake_mag
        rad = pulse_rad_base
        play_sound("powerup")
        if _SHAKE_ENABLED:
            shake_timer = 0.16
            shake_mag = 5.0
        _add_ring(cx, cy, PULSE_COLOR, max_r=95.0)
        spawn_burst(particles, cx, cy, PULSE_COLOR, count=8, speed=0.50, max_pool=18)
        kept = []
        for e in enemies:
            if math.hypot(e["x"] - cx, e["y"] - cy) <= rad:
                _add_score(20, e["x"], e["y"], "+20", PULSE_COLOR)
            else:
                kept.append(e)
        enemies[:] = kept

    def _switch_phase():
        nonlocal phase_cur, phase_cd, run_phase_switches
        if phase_cd > 0.0:
            return
        phase_cur = "B" if phase_cur == "A" else "A"
        phase_cd = 0.18
        run_phase_switches += 1
        run_stats["phase_switches"] = int(run_stats.get("phase_switches", 0)) + 1
        play_sound("dash")
        p_col = PHASE_A_COL if phase_cur == "A" else PHASE_B_COL
        _add_ring(player_x, player_y, p_col, max_r=44.0)
        _add_tag(player_x, player_y - 0.05, f"{loc['phase_btn']} {phase_cur}", p_col)

    def _try_dash(dir_sign):
        nonlocal dash_timer, dash_cooldown, dash_dir
        if dash_cooldown <= 0.0 and abs(dir_sign) > 0.05:
            dash_timer = 0.16
            dash_cooldown = dash_cd_max
            dash_dir = 1.0 if dir_sign > 0 else -1.0
            play_sound("dash")
            _add_ring(player_x, player_y, p_skin["frame"], max_r=36.0)

    def _finalize_run():
        nonlocal best_score
        final_score = score + (p2_score if mode_str == "vs" else 0)
        run_stats["total_score"] = int(run_stats.get("total_score", 0)) + final_score
        run_stats["survival_sec"] = int(run_stats.get("survival_sec", 0)) + int(round(survival_acc))
        if final_score > best_score:
            best_score = final_score
        run_stats["best_score"] = max(int(run_stats.get("best_score", 0)), best_score)
        return score, best_score, lumens, run_lumens_earned, run_stats


    try:
        while True:
            dt = fps_tracker.tick()
            elapsed_run += dt
            survival_acc += dt

            if combo_timer > 0.0:
                combo_timer = max(0.0, combo_timer - dt)
                if combo_timer == 0.0:
                    combo_count = 0

            if phase_cd > 0.0:
                phase_cd = max(0.0, phase_cd - dt)

            wave_timer += dt
            if wave_timer >= wave_dur:
                wave_timer = 0.0
                wave_idx = (wave_idx + 1) % len(wave_names)
                wave_dur = 7.0 if wave_names[wave_idx] == "breather" else 13.0

            wave_name = wave_names[wave_idx]

            sw, sh, scale = get_layout()
            p_side = max(36, int(round(48 * scale)))
            e_side = max(36, int(round(52 * scale)))
            h_side = max(44, int(round(64 * scale)))
            b_diam = max(26, int(round(36 * scale)))

            f_hud = get_font(20, scale)
            f_big = get_font(40, scale)
            f_tag = get_font(16, scale)
            border_w = max(2, int(round(2 * scale)))

            ph_btn_w = int(96 * scale)
            ph_btn_h = int(46 * scale)
            phase_btn_rect = pygame.Rect(int(16 * scale), sh - ph_btn_h - int(18 * scale), ph_btn_w, ph_btn_h)

            if dash_timer > 0.0:
                dash_timer = max(0.0, dash_timer - dt)
            if dash_cooldown > 0.0:
                dash_cooldown = max(0.0, dash_cooldown - dt)
            if magnet_timer > 0.0:
                magnet_timer = max(0.0, magnet_timer - dt)
            if slow_timer > 0.0:
                slow_timer = max(0.0, slow_timer - dt)
            if pulse_timer > 0.0:
                pulse_timer = max(0.0, pulse_timer - dt)
            if shake_timer > 0.0:
                shake_timer = max(0.0, shake_timer - dt)
            if hit_flash > 0.0:
                hit_flash = max(0.0, hit_flash - dt)

            desired_mood = "slowmo" if slow_timer > 0.0 else ("intense" if (elapsed_run >= 16.0 or wave_name == "storm") else "calm")
            if desired_mood != current_music_mood:
                current_music_mood = desired_mood
                set_music_mood(current_music_mood, volume=0.62 if current_music_mood == "intense" else 0.56)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    _finalize_run()
                    raise QuitRequested()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if phase_btn_rect.collidepoint(event.pos):
                        _switch_phase()
                    else:
                        tx = max(0.08, min(0.92, event.pos[0] / max(1, sw)))
                        if mode_str == "solo":
                            prev_tx = target_x if target_x is not None else player_x
                            target_x = tx
                            if abs(tx - prev_tx) > 0.14:
                                _try_dash(tx - prev_tx)
                        else:
                            if event.pos[1] < sh * 0.58:
                                p2_target_x = tx
                            else:
                                prev_tx = target_x if target_x is not None else player_x
                                target_x = tx
                                if abs(tx - prev_tx) > 0.14:
                                    _try_dash(tx - prev_tx)
                elif event.type == pygame.MOUSEMOTION:
                    if event.buttons[0] and not phase_btn_rect.collidepoint(event.pos):
                        tx = max(0.08, min(0.92, event.pos[0] / max(1, sw)))
                        if mode_str == "solo" or event.pos[1] >= sh * 0.58:
                            target_x = tx
                        else:
                            p2_target_x = tx
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        play_sound("click")
                        return _finalize_run()
                    elif event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
                        _switch_phase()
                    elif event.key == pygame.K_a:
                        p2_target_x = max(0.08, p2_x - 0.12)
                    elif event.key == pygame.K_d:
                        p2_target_x = min(0.92, p2_x + 0.12)

            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                target_x = max(0.08, player_x - 0.65 * dt)
            elif keys[pygame.K_RIGHT]:
                target_x = min(0.92, player_x + 0.65 * dt)

            prev_player_x = player_x
            if dash_timer > 0.0:
                player_x += dash_dir * 1.45 * dash_power_mult * dt
                target_x = None
            elif target_x is not None:
                diff = target_x - player_x
                if abs(diff) > 0.002:
                    player_x += diff * min(1.0, 16.0 * dt)
                else:
                    player_x = target_x
                    target_x = None
            player_x = max(0.08, min(0.92, player_x))
            look_x = max(-1.0, min(1.0, (player_x - prev_player_x) * 40.0))

            if mode_str != "solo" and p2_alive and p2_target_x is not None:
                d2 = p2_target_x - p2_x
                if abs(d2) > 0.002:
                    p2_x += d2 * min(1.0, 15.0 * dt)
                else:
                    p2_x = p2_target_x
                    p2_target_x = None
                p2_x = max(0.08, min(0.92, p2_x))

            trail_emit_acc += dt
            if trail_emit_acc >= 0.028:
                trail_emit_acc = 0.0
                node = trail_pool[trail_idx]
                trail_idx = (trail_idx + 1) % len(trail_pool)
                node.spawn(player_x, player_y, p_side, t_skin["color"], style=t_skin["style"], life=0.22)
            for tn in trail_pool:
                tn.update(dt)

            base_speed = min(0.95, 0.34 + elapsed_run * 0.011)
            if wave_name == "storm":
                base_speed *= 1.20
            elif wave_name == "breather":
                base_speed *= 0.82
            slow_mult = 0.56 if slow_timer > 0.0 else 1.0
            fall_speed = base_speed * slow_mult

            spawn_interval = max(0.32, 0.88 - elapsed_run * 0.012)
            if wave_name == "storm":
                spawn_interval *= 0.72
            elif wave_name == "breather":
                spawn_interval *= 1.35

            spawn_timer += dt
            if spawn_timer >= spawn_interval:
                spawn_timer = 0.0
                roll = random.random()
                if elapsed_run >= 12.0 and roll < 0.14:
                    ekind = "heavy"
                elif elapsed_run >= 7.0 and roll < 0.34:
                    ekind = "zigzag"
                elif elapsed_run >= 3.5 and roll < 0.56:
                    ekind = "dasher"
                else:
                    ekind = "normal"

                eph = "any"
                if elapsed_run >= 6.0 and random.random() < 0.42:
                    eph = "A" if random.random() < 0.5 else "B"

                ex_init = random.uniform(0.12, 0.88)
                if wave_name == "corridor":
                    ex_init = max(0.14, min(0.86, player_x + random.uniform(-0.18, 0.18)))

                enemies.append({
                    "x": ex_init,
                    "base_x": ex_init,
                    "y": -0.08,
                    "kind": ekind,
                    "phase": eph,
                    "speed_mult": 1.18 if ekind == "dasher" else (0.85 if ekind == "heavy" else 1.0),
                    "dashed": False,
                    "near_awarded": False,
                    "color": PHASE_A_COL if eph == "A" else (PHASE_B_COL if eph == "B" else (DASHER_COLOR if ekind == "dasher" else (ZIGZAG_COLOR if ekind == "zigzag" else (HEAVY_COLOR if ekind == "heavy" else ENEMY_COLOR)))),
                })

            bonus_timer += dt
            if bonus_timer >= 1.85:
                bonus_timer = 0.0
                b_roll = random.random()
                if b_roll < 0.52:
                    bkind = "gold"
                elif b_roll < 0.65:
                    bkind = "shield"
                elif b_roll < 0.78:
                    bkind = "magnet"
                elif b_roll < 0.90:
                    bkind = "slow"
                else:
                    bkind = "pulse"
                bonuses.append({
                    "x": random.uniform(0.14, 0.86),
                    "y": -0.06,
                    "kind": bkind,
                })

            lumen_timer += dt
            if lumen_timer >= 7.5:
                lumen_timer = 0.0
                bonuses.append({
                    "x": random.uniform(0.16, 0.84),
                    "y": -0.06,
                    "kind": "lumen",
                })

            p_nw = p_side / max(1, sw)
            p_nh = p_side / max(1, sh)
            b_nw = b_diam / max(1, sw)
            b_nh = b_diam / max(1, sh)

            kept_bonuses = []
            for b in bonuses:
                b["y"] += fall_speed * 0.86 * dt
                if magnet_timer > 0.0 and b["kind"] in ("gold", "lumen"):
                    dist_m = math.hypot(player_x - b["x"], player_y - b["y"])
                    if dist_m <= magnet_rad_base and dist_m > 0.001:
                        pull_spd = min(1.0, (7.5 + (magnet_rad_base - dist_m) * 14.0) * dt)
                        b["x"] += (player_x - b["x"]) * pull_spd
                        b["y"] += (player_y - b["y"]) * pull_spd

                hit_b = abs(b["x"] - player_x) < (p_nw + b_nw) * 0.58 and abs(b["y"] - player_y) < (p_nh + b_nh) * 0.58
                if hit_b:
                    bk = b["kind"]
                    run_bonuses += 1
                    run_stats["bonuses_collected"] = int(run_stats.get("bonuses_collected", 0)) + 1
                    od_charge = min(100.0, od_charge + 16.0)
                    if od_charge >= 100.0:
                        _trigger_overdrive_blast(player_x, player_y)
                    if bk == "gold":
                        play_sound("bonus")
                        _add_score(25, b["x"], b["y"], "+25", BONUS_COLOR)
                        _add_ring(b["x"], b["y"], BONUS_COLOR, max_r=36.0)
                        spawn_burst(particles, b["x"], b["y"], BONUS_COLOR, count=5, speed=0.35, max_pool=18)
                    elif bk == "lumen":
                        play_sound("powerup")
                        amt_l = 2 * lumen_mult
                        lumens += amt_l
                        run_lumens_earned += amt_l
                        run_stats["lumens_collected"] = int(run_stats.get("lumens_collected", 0)) + amt_l
                        _add_tag(b["x"], b["y"], f"+{amt_l} {loc['lumens']}", LUMEN_COLOR)
                        _add_ring(b["x"], b["y"], LUMEN_COLOR, max_r=42.0)
                        spawn_burst(particles, b["x"], b["y"], LUMEN_COLOR, count=6, speed=0.40, max_pool=18)
                    elif bk == "shield":
                        play_sound("powerup")
                        has_shield = True
                        _add_tag(b["x"], b["y"], loc["shield_tag"], SHIELD_COLOR)
                        _add_ring(b["x"], b["y"], SHIELD_COLOR, max_r=40.0)
                    elif bk == "magnet":
                        play_sound("powerup")
                        magnet_timer = magnet_dur_base
                        _add_tag(b["x"], b["y"], loc["magnet_tag"], MAGNET_COLOR)
                        _add_ring(b["x"], b["y"], MAGNET_COLOR, max_r=40.0)
                    elif bk == "slow":
                        play_sound("powerup")
                        slow_timer = slow_dur_base
                        _add_tag(b["x"], b["y"], loc["slow_tag"], SLOW_COLOR)
                        _add_ring(b["x"], b["y"], SLOW_COLOR, max_r=40.0)
                    elif bk == "pulse":
                        pulse_timer = 0.25
                        _trigger_pulse_blast(player_x, player_y)
                elif b["y"] <= 1.08:
                    kept_bonuses.append(b)
            bonuses = kept_bonuses

            if mode_str == "coop" and not p2_alive:
                if abs(player_x - p2_x) < 0.14:
                    p2_revive_prog += dt * 0.65
                    if p2_revive_prog >= 1.0:
                        p2_alive = True
                        p2_revive_prog = 0.0
                        play_sound("powerup")
                        _add_tag(p2_x, p2_y - 0.05, loc["reviving_tag"], LUMEN_COLOR)
                        _add_ring(p2_x, p2_y, LUMEN_COLOR, max_r=54.0)
                else:
                    p2_revive_prog = max(0.0, p2_revive_prog - dt * 0.25)

            kept_enemies = []
            run_ended = False
            for e in enemies:
                ekind = e["kind"]
                cur_spd = fall_speed * e["speed_mult"]
                if ekind == "dasher" and not e["dashed"] and e["y"] >= 0.42:
                    e["dashed"] = True
                    e["speed_mult"] *= 1.65
                    _add_ring(e["x"], e["y"], DASHER_COLOR, max_r=30.0)
                e["y"] += cur_spd * dt
                if ekind == "zigzag":
                    e["x"] = max(0.10, min(0.90, e["base_x"] + math.sin(e["y"] * 13.0) * 0.19))

                eside_px = h_side if ekind == "heavy" else e_side
                e_nw = eside_px / max(1, sw)
                e_nh = eside_px / max(1, sh)

                hit_p1 = abs(e["x"] - player_x) < (p_nw + e_nw) * 0.46 and abs(e["y"] - player_y) < (p_nh + e_nh) * 0.46
                if hit_p1:
                    eph = e["phase"]
                    if eph in ("A", "B") and eph == phase_cur:
                        play_sound("bonus")
                        _add_score(35, e["x"], e["y"], f"+35 {loc['phase_break']}", PHASE_A_COL if eph == "A" else PHASE_B_COL)
                        _add_ring(e["x"], e["y"], PHASE_A_COL if eph == "A" else PHASE_B_COL, max_r=48.0)
                        spawn_burst(particles, e["x"], e["y"], e["color"], count=7, speed=0.45, max_pool=18)
                        od_charge = min(100.0, od_charge + 18.0)
                        if od_charge >= 100.0:
                            _trigger_overdrive_blast(player_x, player_y)
                        continue

                    if has_shield:
                        has_shield = False
                        play_sound("shield_break")
                        if _SHAKE_ENABLED:
                            shake_timer = 0.18
                            shake_mag = 5.5
                        _add_ring(player_x, player_y, SHIELD_COLOR, max_r=48.0)
                        _add_tag(player_x, player_y - 0.05, loc["shield_tag"], SHIELD_COLOR)
                        spawn_burst(particles, e["x"], e["y"], SHIELD_COLOR, count=7, speed=0.42, max_pool=18)
                        continue

                    if second_wind_avail:
                        second_wind_avail = False
                        play_sound("powerup")
                        _add_ring(player_x, player_y, LUMEN_COLOR, max_r=95.0)
                        _add_tag(player_x, player_y - 0.05, loc["second_wind_tag"], LUMEN_COLOR)
                        spawn_burst(particles, player_x, player_y, LUMEN_COLOR, count=9, speed=0.52, max_pool=18)
                        continue

                    play_sound("hit")
                    hit_flash = 0.25
                    if _SHAKE_ENABLED:
                        shake_timer = 0.25
                        shake_mag = 7.5
                    spawn_burst(particles, player_x, player_y, ENEMY_COLOR, count=10, speed=0.50, max_pool=18)
                    run_ended = True
                    break

                if mode_str != "solo" and p2_alive:
                    hit_p2 = abs(e["x"] - p2_x) < (p_nw + e_nw) * 0.45 and abs(e["y"] - p2_y) < (p_nh + e_nh) * 0.45
                    if hit_p2:
                        if mode_str == "coop":
                            p2_alive = False
                            p2_revive_prog = 0.0
                            play_sound("shield_break")
                            _add_tag(p2_x, p2_y - 0.04, loc["reviving_tag"], ENEMY_COLOR)
                            continue
                        else:
                            p2_score = max(0, p2_score - 15)
                            play_sound("hit")
                            continue

                if not e["near_awarded"] and e["y"] >= player_y:
                    e["near_awarded"] = True
                    dx_near = abs(e["x"] - player_x)
                    if (p_nw + e_nw) * 0.46 <= dx_near <= (p_nw + e_nw) * 0.85 * near_zone_mult:
                        run_near_misses += 1
                        run_stats["near_misses"] = int(run_stats.get("near_misses", 0)) + 1
                        _add_score(15, player_x, player_y - 0.06, f"+15 {loc['near_miss']}", GUIDE_COLOR)
                        od_charge = min(100.0, od_charge + 14.0)
                        if od_charge >= 100.0:
                            _trigger_overdrive_blast(player_x, player_y)

                if e["y"] <= 1.08:
                    kept_enemies.append(e)
                else:
                    if mode_str == "vs" and p2_alive:
                        p2_score += max(1, int(round(8 * score_mult)))

            if run_ended:
                return _finalize_run()
            enemies = kept_enemies

            score_acc += dt * (18.0 + elapsed_run * 0.45) * score_mult
            if score_acc >= 1.0:
                add_pts = int(score_acc)
                score_acc -= add_pts
                score += add_pts

            for p in particles:
                p.update(dt)
            for r in rings:
                r.update(dt)
            for tg in tags:
                tg.update(dt)

            shake_ox = 0
            shake_oy = 0
            if shake_timer > 0.0 and _SHAKE_ENABLED:
                shake_ox = int(round(random.uniform(-shake_mag, shake_mag) * scale))
                shake_oy = int(round(random.uniform(-shake_mag, shake_mag) * scale))

            screen.fill(ar["bg"])
            if ANIMATE_UI and stars:
                draw_stars(screen, stars, dt, sw, sh, scale, speed_mult=fall_speed * 2.2, streak=True, arena=ar)

            for tn in trail_pool:
                tn.draw(screen, sw, sh)

            for b in bonuses:
                bx = int(b["x"] * sw) + shake_ox
                by = int(b["y"] * sh) + shake_oy
                if b["kind"] == "lumen":
                    ltex = get_lumen_texture(b_diam, bg_col=ar["bg"])
                    screen.blit(ltex, (bx - ltex.get_width() // 2, by - ltex.get_height() // 2))
                else:
                    btex = get_bonus_texture(b_diam, b["kind"], bg_col=ar["bg"])
                    screen.blit(btex, (bx - btex.get_width() // 2, by - btex.get_height() // 2))

            for e in enemies:
                es_px = h_side if e["kind"] == "heavy" else e_side
                etex = get_enemy_texture(es_px, e["kind"], phase=e["phase"])
                ex = int(e["x"] * sw) + shake_ox
                ey = int(e["y"] * sh) + shake_oy
                screen.blit(etex, (ex - es_px // 2, ey - es_px // 2))

            px_i = int(player_x * sw) + shake_ox
            py_i = int(player_y * sh) + shake_oy
            p_rect = pygame.Rect(px_i - p_side // 2, py_i - p_side // 2, p_side, p_side)
            if p_skin.get("radiant"):
                _draw_radiant_halo(screen, px_i, py_i, p_side // 2, max(4, p_side // 8), elapsed_run, scale)
            body_c = PHASE_A_COL if phase_cur == "A" else (PHASE_B_COL if phase_cur == "B" else p_skin["body"])
            screen.fill(body_c, p_rect)
            draw_game_player_face(
                screen,
                p_rect,
                look_x=look_x,
                has_shield=has_shield,
                dashing=(dash_timer > 0.0),
                skin=p_skin,
                phase=phase_cur,
                t=elapsed_run,
            )

            if mode_str != "solo":
                p2_xi = int(p2_x * sw) + shake_ox
                p2_yi = int(p2_y * sh) + shake_oy
                p2_rect = pygame.Rect(p2_xi - p_side // 2, p2_yi - p_side // 2, p_side, p_side)
                if p2_alive:
                    screen.fill(BONUS_COLOR, p2_rect)
                    draw_game_player_face(screen, p2_rect, look_x=0.0, has_shield=False, dashing=False, skin=p_skin, phase=None, t=elapsed_run)
                else:
                    _fill_rect_border(screen, p2_rect, DIM_TEXT, border_w)
                    if mode_str == "coop":
                        draw_text(screen, f"{int(p2_revive_prog * 100)}%", f_tag, LUMEN_COLOR, p2_xi, p2_yi - int(34 * scale))

            for p in particles:
                p.draw(screen, sw, sh, scale, fast_rect=True)
            for r in rings:
                r.draw(screen, sw, sh, scale)
            for tg in tags:
                tg.draw(screen, sw, sh)

            if hit_flash > 0.0:
                _fill_rect_border(screen, pygame.Rect(0, 0, sw, sh), ENEMY_COLOR, max(4, int(round(8 * scale))))

            hud_x = int(16 * scale)
            hud_y = int(14 * scale)
            score_txt = f"{loc['score']}: {score}" if mode_str == "solo" else f"P1: {score}  |  P2: {p2_score}"
            draw_text(screen, score_txt, f_hud, TEXT_COLOR, hud_x, hud_y, center=False)
            draw_text(screen, f"{lumens} {loc['lumens']}", f_hud, LUMEN_COLOR, hud_x, hud_y + int(24 * scale), center=False)

            od_w = int(124 * scale)
            od_h = int(12 * scale)
            od_rect = pygame.Rect(hud_x, hud_y + int(52 * scale), od_w, od_h)
            screen.fill(ar["panel"], od_rect)
            fill_w = max(0, min(od_w, int(round(od_w * (od_charge / 100.0)))))
            if fill_w > 0:
                screen.fill(BONUS_COLOR, (od_rect.left, od_rect.top, fill_w, od_h))
            _fill_rect_border(screen, od_rect, ar["border"], max(1, int(round(1 * scale))))

            ph_col = PHASE_A_COL if phase_cur == "A" else PHASE_B_COL
            ph_tex = get_button_texture(
                phase_btn_rect.width,
                phase_btn_rect.height,
                ar["panel"],
                ph_col,
                border_w,
                f"{loc['phase_btn']} {phase_cur}",
                f_tag,
                ph_col,
            )
            screen.blit(ph_tex, phase_btn_rect)

            fps_tracker.draw(screen, show_fps, sw, scale)
            pygame.display.flip()
    finally:
        set_music_mood("calm", volume=0.45)


def run_game_over(fps_tracker, score, best_score, lang, show_fps, lumens=0, run_lumens_earned=0, arena_skin=None, stars=None, game_mode="solo", run_stats=None):
    dbg(f"GAME_OVER: Entering game over (score={score}, best={best_score}).")
    set_music_mood("calm", volume=0.45)
    loc = LOCALES[lang]
    ar = _get_arena_skin(arena_skin["id"] if isinstance(arena_skin, dict) else arena_skin)
    go_stars = stars if isinstance(stars, list) and len(stars) > 0 else make_stars(8)
    anim_t = 0.0

    while True:
        dt = fps_tracker.tick()
        anim_t += dt
        sw, sh, scale = get_layout()

        f_title = get_font(42, scale)
        f_score = get_font(28, scale)
        f_best = get_font(22, scale)
        f_btn = get_font(24, scale)
        border_w = max(2, int(round(2 * scale)))

        btn_w = min(sw - int(72 * scale), int(340 * scale))
        btn_h = int(58 * scale)
        retry_btn = pygame.Rect((sw - btn_w) // 2, int(sh * 0.56), btn_w, btn_h)
        menu_btn = pygame.Rect((sw - btn_w) // 2, int(sh * 0.66), btn_w, btn_h)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                raise QuitRequested()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if retry_btn.collidepoint(event.pos):
                    play_sound("click")
                    return "retry"
                elif menu_btn.collidepoint(event.pos):
                    play_sound("click")
                    return "menu"
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                    play_sound("click")
                    return "retry"
                elif event.key == pygame.K_ESCAPE:
                    play_sound("click")
                    return "menu"

        screen.fill(ar["bg"])
        draw_stars(screen, go_stars, dt, sw, sh, scale, speed_mult=0.4, streak=False, arena=ar)

        draw_text(screen, loc["game_over"], f_title, ENEMY_COLOR, sw // 2, int(sh * 0.24))
        draw_text(screen, f"{loc['score']}: {score}", f_score, TEXT_COLOR, sw // 2, int(sh * 0.34))
        draw_text(screen, f"{loc['best']}: {best_score}", f_best, BONUS_COLOR, sw // 2, int(sh * 0.40))
        earned_str = f"{lumens} {loc['lumens']}" + (f" (+{run_lumens_earned})" if run_lumens_earned > 0 else "")
        draw_text(screen, earned_str, f_best, LUMEN_COLOR, sw // 2, int(sh * 0.46))

        screen.blit(get_button_texture(retry_btn.width, retry_btn.height, PLAYER_COLOR, None, 0, loc["play_again"], f_btn, ar["bg"]), retry_btn)
        screen.blit(get_button_texture(menu_btn.width, menu_btn.height, ar["panel"], ar["border"], border_w, loc["menu"], f_btn, TEXT_COLOR), menu_btn)

        fps_tracker.draw(screen, show_fps, sw, scale)
        pygame.display.flip()


def _init_pygame_and_screen():
    global screen, clock
    pygame.init()
    try:
        pygame.font.init()
    except Exception:
        pass
    clock = pygame.time.Clock()
    try:
        screen = pygame.display.set_mode((0, 0))
    except Exception:
        screen = pygame.display.set_mode((540, 960))
    pygame.display.set_caption("NEON DODGE")
    init_audio()




def main():
    run_startup_checks()
    _init_pygame_and_screen()
    fps_tracker = FpsTracker(cap_fps=True, min_fps_floor=60)

    data = load_save_data()
    best_score = data["best_score"]
    lumens = data["lumens"]
    lang = data["lang"]
    show_fps = data["show_fps"]
    set_audio_prefs(
        volume=data.get("volume", 0.75),
        music_enabled=data.get("music_enabled", True),
        shake_enabled=data.get("shake_enabled", True),
    )

    unlocked_player = list(data.get("unlocked_player_skins", ["cyan"]))
    unlocked_arena = list(data.get("unlocked_arena_skins", ["cosmos"]))
    unlocked_trail = list(data.get("unlocked_trail_skins", ["neon"]))
    sel_player = data.get("selected_player_skin", "cyan")
    if sel_player not in unlocked_player:
        sel_player = "cyan"
    sel_arena = data.get("selected_arena_skin", "cosmos")
    if sel_arena not in unlocked_arena:
        sel_arena = "cosmos"
    sel_trail = data.get("selected_trail_skin", "neon")
    if sel_trail not in unlocked_trail:
        sel_trail = "neon"

    upgrades = _sanitize_upgrades(data.get("upgrades", {}))
    stats = dict(_default_stats())
    if isinstance(data.get("stats"), dict):
        stats.update(data["stats"])
    tasks = _sanitize_tasks(data.get("tasks", []), stats.get("completed_tasks", 0))
    claimed_achievements = list(data.get("claimed_achievements", []))

    game_mode = "solo"
    perk_idx = 0

    def _persist_all():
        save_data(
            best_score,
            lang,
            show_fps,
            lumens=lumens,
            sel_player=sel_player,
            sel_arena=sel_arena,
            unlocked_player=unlocked_player,
            unlocked_arena=unlocked_arena,
            sel_trail=sel_trail,
            unlocked_trail=unlocked_trail,
            upgrades=upgrades,
            stats=stats,
            tasks=tasks,
            claimed_achievements=claimed_achievements,
        )

    def _sync_ach_unlocks():
        nonlocal sel_player, sel_arena, sel_trail
        for ach in ACHIEVEMENTS:
            if ach["id"] in claimed_achievements and _is_ach_unlocked(ach, stats):
                rew = ach.get("reward", {})
                rtype = rew.get("type")
                rid = rew.get("id")
                if rtype == "skin" and rid in PLAYER_SKIN_MAP and rid not in unlocked_player:
                    unlocked_player.append(rid)
                elif rtype == "arena" and rid in ARENA_SKIN_MAP and rid not in unlocked_arena:
                    unlocked_arena.append(rid)
                elif rtype == "trail" and rid in TRAIL_SKIN_MAP and rid not in unlocked_trail:
                    unlocked_trail.append(rid)

    try:
        _sync_ach_unlocks()
        start_background_music(volume=0.55)
        splash_t, shared_particles = run_splash(
            fps_tracker,
            lang,
            show_fps,
            best_score,
            lumens=lumens,
            player_skin=_get_player_skin(sel_player),
            arena_skin=_get_arena_skin(sel_arena),
        )
        shared_stars = make_stars(8)
        cur_t = splash_t

        while True:
            action, shared_stars, game_mode, perk_idx = run_menu(
                fps_tracker,
                lang,
                show_fps,
                best_score,
                lumens=lumens,
                player_skin=_get_player_skin(sel_player),
                arena_skin=_get_arena_skin(sel_arena),
                initial_t=cur_t,
                stars=shared_stars,
                particles=shared_particles,
                game_mode=game_mode,
                perk_idx=perk_idx,
                stats=stats,
                tasks=tasks,
                claimed_achievements=claimed_achievements,
            )

            if action == "play":
                while True:
                    score, best_score, lumens, earned_lum, run_st = run_game(
                        fps_tracker,
                        best_score,
                        lang,
                        show_fps,
                        lumens=lumens,
                        player_skin=_get_player_skin(sel_player),
                        arena_skin=_get_arena_skin(sel_arena),
                        trail_skin=_get_trail_skin(sel_trail),
                        upgrades=upgrades,
                        stars=shared_stars,
                        game_mode=game_mode,
                        perk_idx=perk_idx,
                        stats=stats,
                    )
                    stats.update(run_st)
                    tasks = _sanitize_tasks(tasks, stats.get("completed_tasks", 0))
                    _persist_all()

                    go_action = run_game_over(
                        fps_tracker,
                        score,
                        best_score,
                        lang,
                        show_fps,
                        lumens=lumens,
                        run_lumens_earned=earned_lum,
                        arena_skin=_get_arena_skin(sel_arena),
                        stars=shared_stars,
                        game_mode=game_mode,
                        run_stats=stats,
                    )
                    if go_action != "retry":
                        break
            elif action == "tasks":
                lumens, stats, tasks = run_tasks_screen(
                    fps_tracker,
                    lang,
                    show_fps,
                    best_score,
                    lumens,
                    sel_player,
                    sel_arena,
                    unlocked_player,
                    unlocked_arena,
                    sel_trail,
                    unlocked_trail,
                    upgrades,
                    stats,
                    tasks,
                    claimed_achievements,
                    stars=shared_stars,
                )
            elif action == "achievements":
                lumens, sel_player, sel_arena, unlocked_player, unlocked_arena, sel_trail, unlocked_trail, claimed_achievements = run_achievements_screen(
                    fps_tracker,
                    lang,
                    show_fps,
                    best_score,
                    lumens,
                    sel_player,
                    sel_arena,
                    unlocked_player,
                    unlocked_arena,
                    sel_trail,
                    unlocked_trail,
                    upgrades,
                    stats,
                    tasks,
                    claimed_achievements,
                    stars=shared_stars,
                )
            elif action == "chests":
                lumens, sel_player, sel_arena, unlocked_player, unlocked_arena, sel_trail, unlocked_trail, stats = run_chests_screen(
                    fps_tracker,
                    lang,
                    show_fps,
                    best_score,
                    lumens,
                    sel_player,
                    sel_arena,
                    unlocked_player,
                    unlocked_arena,
                    sel_trail,
                    unlocked_trail,
                    upgrades,
                    stats,
                    tasks,
                    claimed_achievements,
                    stars=shared_stars,
                )
            elif action == "shop":
                lumens, sel_player, sel_arena, unlocked_player, unlocked_arena, sel_trail, unlocked_trail, upgrades = run_shop(
                    fps_tracker,
                    lang,
                    show_fps,
                    best_score,
                    lumens,
                    sel_player,
                    sel_arena,
                    unlocked_player,
                    unlocked_arena,
                    sel_trail=sel_trail,
                    unlocked_trail=unlocked_trail,
                    upgrades=upgrades,
                    stars=shared_stars,
                )
            elif action == "tutorial":
                start_now = run_tutorial(
                    fps_tracker,
                    lang,
                    show_fps,
                    player_skin=_get_player_skin(sel_player),
                    arena_skin=_get_arena_skin(sel_arena),
                )
                if start_now:
                    while True:
                        score, best_score, lumens, earned_lum, run_st = run_game(
                            fps_tracker,
                            best_score,
                            lang,
                            show_fps,
                            lumens=lumens,
                            player_skin=_get_player_skin(sel_player),
                            arena_skin=_get_arena_skin(sel_arena),
                            trail_skin=_get_trail_skin(sel_trail),
                            upgrades=upgrades,
                            stars=shared_stars,
                            game_mode=game_mode,
                            perk_idx=perk_idx,
                            stats=stats,
                        )
                        stats.update(run_st)
                        tasks = _sanitize_tasks(tasks, stats.get("completed_tasks", 0))
                        _persist_all()
                        go_action = run_game_over(
                            fps_tracker,
                            score,
                            best_score,
                            lang,
                            show_fps,
                            lumens=lumens,
                            run_lumens_earned=earned_lum,
                            arena_skin=_get_arena_skin(sel_arena),
                            stars=shared_stars,
                            game_mode=game_mode,
                            run_stats=stats,
                        )
                        if go_action != "retry":
                            break
            elif action == "settings":
                lang, show_fps = run_settings(
                    fps_tracker,
                    lang,
                    show_fps,
                    best_score,
                    lumens=lumens,
                    sel_player=sel_player,
                    sel_arena=sel_arena,
                    unlocked_player=unlocked_player,
                    unlocked_arena=unlocked_arena,
                    sel_trail=sel_trail,
                    unlocked_trail=unlocked_trail,
                    upgrades=upgrades,
                    stats=stats,
                    tasks=tasks,
                    claimed_achievements=claimed_achievements,
                )
            elif action == "support":
                run_support(
                    fps_tracker,
                    lang,
                    show_fps,
                    best_score,
                    lumens,
                    sel_player,
                    sel_arena,
                    stars=shared_stars,
                )
    except QuitRequested:
        dbg("MAIN: QuitRequested -> clean exit.")
    except Exception as e:
        dbg(f"MAIN FATAL: {e}\n{traceback.format_exc()}")
        raise
    finally:
        try:
            _persist_all()
        except Exception:
            pass
        try:
            pygame.quit()
        except Exception:
            pass
        dbg("MAIN: pygame.quit() completed.")


if __name__ == "__main__":
    try:
        main()
    except QuitRequested:
        pass
    except Exception as exc:
        err_text = traceback.format_exc()
        dbg(f"FATAL CRASH: {err_text}")
        try:
            if pygame.display.get_surface() is None:
                pygame.init()
                screen = pygame.display.set_mode((0, 0))
            f_err = pygame.font.Font(None, 26)
            lines = err_text.splitlines()[-18:]
            while True:
                for ev in pygame.event.get():
                    if ev.type == pygame.QUIT:
                        raise SystemExit
                screen.fill((20, 10, 15))
                y = 40
                for ln in lines:
                    surf = f_err.render(ln[:55], True, (255, 110, 110))
                    screen.blit(surf, (16, y))
                    y += 28
                pygame.display.flip()
        except Exception:
            pass
    finally:
        try:
            pygame.quit()
        except Exception:
            pass

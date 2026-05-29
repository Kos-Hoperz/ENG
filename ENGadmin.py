import streamlit as st
import json
import random
import os
from datetime import datetime
from pathlib import Path

# ========== ВСЕ СЛОВАРИ (80% ENGLISH + ПРОФЕССИОНАЛЬНЫЕ) ==========

DICTIONARIES = {
    "🔴 Error Messages (логи ошибок)": {
        "words": [
            {"en": "failed to", "ru": "не удалось"},
            {"en": "unable to", "ru": "невозможно"},
            {"en": "permission denied", "ru": "доступ запрещён"},
            {"en": "connection refused", "ru": "соединение отклонено"},
            {"en": "connection timed out", "ru": "таймаут соединения"},
            {"en": "no such file or directory", "ru": "файл или папка не существует"},
            {"en": "command not found", "ru": "команда не найдена"},
            {"en": "invalid syntax", "ru": "неверный синтаксис"},
            {"en": "out of memory", "ru": "не хватает памяти"},
            {"en": "disk full", "ru": "диск заполнен"},
            {"en": "segmentation fault", "ru": "ошибка сегментации"},
            {"en": "authentication failed", "ru": "ошибка аутентификации"},
            {"en": "certificate expired", "ru": "сертификат просрочен"},
            {"en": "host unreachable", "ru": "хост недоступен"},
            {"en": "address already in use", "ru": "порт уже используется"},
            {"en": "broken pipe", "ru": "оборванное соединение"},
            {"en": "input/output error", "ru": "ошибка ввода-вывода"},
            {"en": "operation not permitted", "ru": "операция запрещена"},
            {"en": "read-only file system", "ru": "ФС только для чтения"}
        ]
    },
    "📖 Verbs & Operations (глаголы)": {
        "words": [
            {"en": "to execute", "ru": "выполнить"},
            {"en": "to deploy", "ru": "развернуть"},
            {"en": "to rollback", "ru": "откатить"},
            {"en": "to migrate", "ru": "мигрировать"},
            {"en": "to allocate", "ru": "выделить"},
            {"en": "to release", "ru": "освободить"},
            {"en": "to bind", "ru": "привязать"},
            {"en": "to listen on", "ru": "слушать порт"},
            {"en": "to spawn", "ru": "породить процесс"},
            {"en": "to terminate", "ru": "завершить"},
            {"en": "to crash", "ru": "упасть"},
            {"en": "to recover", "ru": "восстановить"},
            {"en": "to retry", "ru": "повторить"},
            {"en": "to skip", "ru": "пропустить"},
            {"en": "to abort", "ru": "прервать"},
            {"en": "to flush", "ru": "сбросить буфер"},
            {"en": "to validate", "ru": "проверить"},
            {"en": "to inspect", "ru": "исследовать"}
        ]
    },
    "⚡ Status & State (состояния)": {
        "words": [
            {"en": "pending", "ru": "ожидает"},
            {"en": "running", "ru": "выполняется"},
            {"en": "stopped", "ru": "остановлен"},
            {"en": "failed", "ru": "ошибка"},
            {"en": "succeeded", "ru": "успешно"},
            {"en": "crashed", "ru": "упал"},
            {"en": "zombie", "ru": "зомби-процесс"},
            {"en": "idle", "ru": "простаивает"},
            {"en": "busy", "ru": "занят"},
            {"en": "degraded", "ru": "деградировал"},
            {"en": "corrupted", "ru": "повреждён"},
            {"en": "stale", "ru": "устаревший"},
            {"en": "deprecated", "ru": "устарел"},
            {"en": "bricked", "ru": "кирпич"}
        ]
    },
    "🔗 Connectors & Logic (связки)": {
        "words": [
            {"en": "provided that", "ru": "при условии что"},
            {"en": "unless", "ru": "если не"},
            {"en": "whereas", "ru": "тогда как"},
            {"en": "thereby", "ru": "тем самым"},
            {"en": "hence", "ru": "следовательно"},
            {"en": "thus", "ru": "таким образом"},
            {"en": "otherwise", "ru": "иначе"},
            {"en": "aforementioned", "ru": "вышеупомянутый"},
            {"en": "respectively", "ru": "соответственно"},
            {"en": "prior to", "ru": "до"},
            {"en": "due to", "ru": "из-за"},
            {"en": "regardless of", "ru": "независимо от"},
            {"en": "as well as", "ru": "также как и"}
        ]
    },
    "🐧 Linux": {
        "words": [
            {"en": "permission denied", "ru": "доступ запрещён"},
            {"en": "symbolic link", "ru": "символическая ссылка"},
            {"en": "inode", "ru": "индексный дескриптор"},
            {"en": "daemon", "ru": "фоновый процесс"},
            {"en": "cron job", "ru": "задача по расписанию"},
            {"en": "grep", "ru": "поиск по тексту"},
            {"en": "pipe", "ru": "конвейер"},
            {"en": "swap", "ru": "файл подкачки"},
            {"en": "kernel", "ru": "ядро"},
            {"en": "repository", "ru": "репозиторий"},
            {"en": "shebang", "ru": "#!"}
        ]
    },
    "🌐 Network (сеть)": {
        "words": [
            {"en": "packet loss", "ru": "потеря пакетов"},
            {"en": "jitter", "ru": "дрожание задержки"},
            {"en": "throughput", "ru": "пропускная способность"},
            {"en": "latency", "ru": "задержка"},
            {"en": "handshake", "ru": "рукопожатие"},
            {"en": "timeout", "ru": "превышение времени"},
            {"en": "subnet mask", "ru": "маска подсети"},
            {"en": "default gateway", "ru": "шлюз по умолчанию"},
            {"en": "NAT", "ru": "трансляция адресов"},
            {"en": "VLAN", "ru": "виртуальная сеть"},
            {"en": "MTU", "ru": "максимальный блок"}
        ]
    },
    "🐳 Docker & K8s": {
        "words": [
            {"en": "pod", "ru": "группа контейнеров"},
            {"en": "orchestration", "ru": "оркестрация"},
            {"en": "container runtime", "ru": "среда выполнения"},
            {"en": "image", "ru": "образ"},
            {"en": "volume", "ru": "том"},
            {"en": "deployment", "ru": "развёртывание"},
            {"en": "ingress", "ru": "входной контроллер"},
            {"en": "configmap", "ru": "карта конфигурации"},
            {"en": "crashloopbackoff", "ru": "цикл падений"},
            {"en": "liveness probe", "ru": "проверка живости"}
        ]
    },
    "🔄 CI/CD": {
        "words": [
            {"en": "pipeline", "ru": "конвейер"},
            {"en": "artifact", "ru": "артефакт"},
            {"en": "canary deployment", "ru": "канареечное развёртывание"},
            {"en": "blue-green deployment", "ru": "сине-зелёное"},
            {"en": "continuous integration", "ru": "непрерывная интеграция"},
            {"en": "build", "ru": "сборка"},
            {"en": "unit test", "ru": "модульное тестирование"},
            {"en": "hotfix", "ru": "срочный патч"},
            {"en": "staging", "ru": "тестовый стенд"},
            {"en": "feature flag", "ru": "флаг функции"}
        ]
    },
    "🔒 Security (безопасность)": {
        "words": [
            {"en": "zero trust", "ru": "нулевое доверие"},
            {"en": "SBOM", "ru": "спецификация компонентов"},
            {"en": "CVE", "ru": "публичная уязвимость"},
            {"en": "exploit chain", "ru": "цепочка эксплойтов"},
            {"en": "vulnerability", "ru": "уязвимость"},
            {"en": "penetration test", "ru": "тест на проникновение"},
            {"en": "encryption at rest", "ru": "шифрование хранимых"},
            {"en": "encryption in transit", "ru": "шифрование при передаче"},
            {"en": "zero-day", "ru": "неисправленная уязвимость"}
        ]
    },
    "☁️ Cloud (облака)": {
        "words": [
            {"en": "availability zone", "ru": "зона доступности"},
            {"en": "region", "ru": "регион"},
            {"en": "auto-scaling", "ru": "автомасштабирование"},
            {"en": "spot instance", "ru": "прерываемый инстанс"},
            {"en": "on-premise", "ru": "свой ЦОД"},
            {"en": "serverless", "ru": "бессерверная"},
            {"en": "load balancer", "ru": "балансировщик"},
            {"en": "CDN", "ru": "сеть доставки контента"},
            {"en": "infrastructure as code", "ru": "инфраструктура как код"}
        ]
    }
}

# ========== ИНИЦИАЛИЗАЦИЯ СЕССИИ ==========

def init_session():
    if 'progress' not in st.session_state:
        st.session_state.progress = {}  # { "dict_name:word": {"errors": 0, "correct": 0} }
    if 'current_dict' not in st.session_state:
        st.session_state.current_dict = list(DICTIONARIES.keys())[0]
    if 'current_round_words' not in st.session_state:
        st.session_state.current_round_words = []
    if 'current_round_translations' not in st.session_state:
        st.session_state.current_round_translations = []
    if 'selected_word' not in st.session_state:
        st.session_state.selected_word = None
    if 'mode' not in st.session_state:
        st.session_state.mode = "all"

def get_word_key(dict_name, word):
    return f"{dict_name}:{word}"

def update_progress(dict_name, word, is_correct):
    key = get_word_key(dict_name, word)
    if key not in st.session_state.progress:
        st.session_state.progress[key] = {"errors": 0, "correct": 0}
    
    if is_correct:
        st.session_state.progress[key]["correct"] += 1
    else:
        st.session_state.progress[key]["errors"] += 1

def get_words_with_errors(dict_name, limit=8):
    """Возвращает слова из текущего словаря, где больше всего ошибок"""
    words_data = DICTIONARIES[dict_name]["words"]
    error_words = []
    
    for w in words_data:
        key = get_word_key(dict_name, w["en"])
        if key in st.session_state.progress and st.session_state.progress[key]["errors"] > 0:
            error_words.append({
                "en": w["en"],
                "ru": w["ru"],
                "errors": st.session_state.progress[key]["errors"]
            })
    
    error_words.sort(key=lambda x: x["errors"], reverse=True)
    return error_words[:limit]

def start_new_round():
    dict_name = st.session_state.current_dict
    words_data = DICTIONARIES[dict_name]["words"]
    
    if st.session_state.mode == "errors":
        # Режим ошибок — берём слова с ошибками
        error_words = get_words_with_errors(dict_name, 8)
        if not error_words:
            st.warning("Нет слов с ошибками! Переключаюсь в режим 'все подряд'")
            st.session_state.mode = "all"
            start_new_round()
            return
        
        selected = [{"en": w["en"], "ru": w["ru"]} for w in error_words]
    else:
        # Режим "все подряд" — случайные 8 слов
        selected = random.sample(words_data, min(8, len(words_data)))
    
    st.session_state.current_round_words = [w["en"] for w in selected]
    st.session_state.current_round_translations = [w["ru"] for w in selected]
    random.shuffle(st.session_state.current_round_translations)
    st.session_state.selected_word = None

def get_correct_translation(word):
    dict_name = st.session_state.current_dict
    for w in DICTIONARIES[dict_name]["words"]:
        if w["en"] == word:
            return w["ru"]
    return "???"

def match_translation(translation):
    if st.session_state.selected_word is None:
        st.warning("Сначала выбери английское слово, бро!")
        return False
    
    # Проверяем правильность
    correct_translation = get_correct_translation(st.session_state.selected_word)
    is_correct = (translation == correct_translation)
    
    # Обновляем прогресс
    update_progress(st.session_state.current_dict, st.session_state.selected_word, is_correct)
    
    if is_correct:
        # Убираем сопоставленные слова
        idx_word = st.session_state.current_round_words.index(st.session_state.selected_word)
        idx_trans = st.session_state.current_round_translations.index(translation)
        
        st.session_state.current_round_words.pop(idx_word)
        st.session_state.current_round_translations.pop(idx_trans)
        st.session_state.selected_word = None
        
        if not st.session_state.current_round_words:
            st.balloons()
            st.success("🎉 Раунд пройден! Отличная работа!")
            start_new_round()
        return True
    else:
        st.error(f"❌ Неправильно! {st.session_state.selected_word} — это {correct_translation}")
        st.session_state.selected_word = None
        return False

# ========== UI ==========

st.set_page_config(page_title="Tech English Match", page_icon="📚", layout="wide")

st.title("📚 Tech English Match — для своих админов")
st.caption("Учи технический английский. Сохраняй прогресс. Делись с бро.")

init_session()

# Sidebar — настройки и управление прогрессом
with st.sidebar:
    st.header("⚙️ Настройки")
    
    # Выбор словаря
    dict_names = list(DICTIONARIES.keys())
    selected_dict = st.selectbox("📖 Выбери словарь:", dict_names, index=dict_names.index(st.session_state.current_dict))
    if selected_dict != st.session_state.current_dict:
        st.session_state.current_dict = selected_dict
        start_new_round()
        st.rerun()
    
    # Режим игры
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📚 Все подряд", use_container_width=True):
            st.session_state.mode = "all"
            start_new_round()
            st.rerun()
    with col2:
        if st.button("⚠️ Ошибки", use_container_width=True):
            st.session_state.mode = "errors"
            start_new_round()
            st.rerun()
    
    st.divider()
    
    # Управление прогрессом
    st.header("💾 Прогресс")
    
    # Статистика по текущему словарю
    total_attempts = 0
    total_errors = 0
    for key, data in st.session_state.progress.items():
        if key.startswith(st.session_state.current_dict):
            total_attempts += data["correct"] + data["errors"]
            total_errors += data["errors"]
    
    if total_attempts > 0:
        success_rate = ((total_attempts - total_errors) / total_attempts) * 100
        st.metric("📊 Успеваемость", f"{success_rate:.0f}%")
        st.metric("✅ Правильно", total_attempts - total_errors)
        st.metric("❌ Ошибок", total_errors)
    else:
        st.info("Нет данных. Начинай учить!")
    
    st.divider()
    
    # Кнопки для работы с JSON
    st.header("📁 Экспорт/Импорт")
    
    # Экспорт прогресса
    if st.button("📤 Сохранить прогресс (JSON)", use_container_width=True):
        progress_json = json.dumps(st.session_state.progress, ensure_ascii=False, indent=2)
        st.download_button(
            label="⬇️ Скачать progress.json",
            data=progress_json,
            file_name=f"english_progress_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json"
        )
    
    # Импорт прогресса
    uploaded_file = st.file_uploader("📂 Загрузить progress.json", type=["json"])
    if uploaded_file is not None:
        try:
            loaded_progress = json.load(uploaded_file)
            st.session_state.progress = loaded_progress
            st.success("✅ Прогресс восстановлен!")
            start_new_round()
            st.rerun()
        except Exception as e:
            st.error(f"Ошибка загрузки: {e}")
    
    # Сброс прогресса
    if st.button("🗑️ Сбросить весь прогресс", use_container_width=True):
        st.session_state.progress = {}
        start_new_round()
        st.rerun()
        st.success("Прогресс сброшен!")

# Основное игровое поле
if not st.session_state.current_round_words:
    start_new_round()

# Две колонки
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("🇬🇧 Английские термины")
    st.caption("Кликни на слово, чтобы выбрать")
    
    for word in st.session_state.current_round_words:
        is_selected = (st.session_state.selected_word == word)
        btn_type = "primary" if is_selected else "secondary"
        
        if st.button(f"📖 {word}", key=f"en_{word}", use_container_width=True, type=btn_type):
            st.session_state.selected_word = word
            st.rerun()

with col_right:
    st.subheader("🇷🇺 Русские переводы")
    st.caption("Кликни на перевод, чтобы сопоставить")
    
    for trans in st.session_state.current_round_translations:
        if st.button(f"📝 {trans}", key=f"ru_{trans}", use_container_width=True):
            match_translation(trans)
            st.rerun()

# Отображение текущего прогресса по словам
st.divider()
with st.expander("📊 Детальная статистика по словам"):
    dict_name = st.session_state.current_dict
    stats_data = []
    for w in DICTIONARIES[dict_name]["words"]:
        key = get_word_key(dict_name, w["en"])
        if key in st.session_state.progress:
            data = st.session_state.progress[key]
            total = data["correct"] + data["errors"]
            stats_data.append({
                "Слово": w["en"],
                "Перевод": w["ru"],
                "✅": data["correct"],
                "❌": data["errors"],
                "Точность": f"{((data['correct']/total)*100):.0f}%" if total > 0 else "-"
            })
        else:
            stats_data.append({
                "Слово": w["en"],
                "Перевод": w["ru"],
                "✅": 0,
                "❌": 0,
                "Точность": "-"
            })
    
    st.dataframe(stats_data, use_container_width=True)